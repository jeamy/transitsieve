"""One batch of arm C, step by step (implementation plan T8; pilot plan, "One batch, step by step").

A batch reranks the band of a base ranking (ranks 11 to 30) in its own FORUM room, with the band's dossiers in the
room's linked FILES read folder and their plot sheets as the task's pictures in `view` mode. The base is arm B's
ranking; until arm B exists, arm A's ranking stands in for it (`base = "A"` in the batch file), which tests the steps
but is no arm C of the comparison.

Each step is a journal step (`records/journal.py`): its intent before the external call, its outcome after. A restart
resumes at the first step without an outcome; a step with an intent and no outcome is uncertain and is reconciled
against FORUM or FILES before anything is done again:

- `freeze`: the base ranking, the band, the dossiers' and sheets' digests, the input folder written to
  `<cache>/batches/<batch>/input/` (kept for replay); no external call.
- `files`: the input files written to the FILES read folder, each read back and its digest checked; the project
  folder must be empty. Idempotent: a file already there with the same digest is taken.
- `task`: `forum_task_create` (`kind: document`, `workspace: true`, `pictures: view`, `describe: none`, the criteria and
  the outline). Its name carries the batch key, so an uncertain create is reconciled through `forum_room` by that name:
  one match is adopted, none is created again.
- `copy`: `forum_task_sources` against the manifest (path `reference/<file>`, size, the copied text's SHA-256, no
  `project/` entry); any difference stops the batch.
- `pictures`: `forum_image_add` with content-derived IDs, then `forum_task_images`: every picture there with its size
  and SHA-256; a missing one is added again with the same ID and bytes, once.
- `run`: `forum_run_start` with the batch's budget, models, `way` and `rounds`. An uncertain start is reconciled through
  `forum_room`: a run on this task that started after the intent was written is claimed (an orphan run is never
  started twice); no such run, and it is started again.
- `report`: `forum_wait` until the run ends, every page of `forum_result` for one pinned table and version, every page
  of the views, the check of `verify.py`. The version is the one the table accepted, else the run's result, else
  (the table reached no majority) its newest version (Phase 2, deviation 2 of 2026-12-18: a table's failure to agree
  is no failure of arm C when its newest version passes the check).
- `accept`: `forum_accept` of the pinned table and version when the report passed; a newest version the table did not
  agree on is accepted in the owner's name, which closes the room's run (the owner's decision of 2026-12-18); nothing
  otherwise.
- `export`: the verified report, or the fallback record, written to the project folder (`expectedVersion` 0).
- `close`: arm C's ranking (the base's ranks 1 to 10, the band in the report's order or the base's on a fallback, the
  rest as the base), the `Ranking` record `C/<batch>`.
"""

from __future__ import annotations

import hashlib
import json
import time
import tomllib
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from ..dossier import band as band_file
from ..forum import pictures as forum_pictures
from ..forum.mcp import LostReply, McpClient, ToolError
from ..forum.pictures import image_id
from ..phase2 import budget as phase2
from ..records import RecordStore
from ..records.journal import Journal
from . import verify

STEPS = ["freeze", "files", "task", "copy", "pictures", "run", "report", "accept", "export", "close"]
OUTLINE = ["Ranking", "Evidence", "Next observations"]
REPORT_FILE = "transit-ranking-report.md"
FALLBACK_FILE = "transit-ranking-fallback.json"


class BatchStop(Exception):
    """A check failed or the state cannot be reconciled: the batch waits for the operator."""


@dataclass(frozen=True)
class BatchConfig:
    batch: str  # the unique batch key, in the task's name and brief
    method: str  # the method's name, e.g. kepler-5
    dossier_batch: str  # the batch the pseudonyms belong to
    template: str  # the dossier template, 12 hex digits
    base: str  # "B", or "A" standing in for B until arm B exists
    room: str
    workspace: str  # the FILES workspace of the two folders
    read_folder: str  # linked as the room's read folder
    project_folder: str  # linked as the room's project folder
    models: list[str]
    budget_usd: float
    rounds: int = 1
    way: str = "parallel"
    band_first: int = 11
    band_last: int = 30
    lang: str = "en"
    wait_hours: float = 6.0
    extra: dict[str, Any] = field(default_factory=dict)

    @staticmethod
    def load(path: Path) -> "BatchConfig":
        d = tomllib.loads(path.read_text())
        return BatchConfig(**d)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def task_name(cfg: BatchConfig) -> str:
    return f"transit ranking {cfg.batch}"[:60]


def brief(cfg: BatchConfig, band: list[str]) -> str:
    first, last = cfg.band_first, cfg.band_last
    return "\n\n".join([
        f"Batch `{cfg.batch}`. Rank the {len(band)} transit signals of this batch from the most to the least likely to "
        "be a real transit of a planet across its star, as the order in which they deserve follow-up.",
        "The signals of the band, in the first screen's order: " + ", ".join(band) + ".",
        f"The source: `reference/band.md` holds every signal's dossier, in the order a first screen ranked them (ranks "
        f"{first} to {last}); `reference/<signal>.md` holds each alone, and `reference/index.md` lists them. Each signal "
        "has a plot sheet as a picture of this task, named `<signal>.jpg`: ask for the sheets you inspect.",
        "Judge from the dossiers and the sheets only. For each signal weigh the transit evidence (shape, depth, "
        "duration, odd and even transits, a secondary eclipse, single transits), the competing explanations (an "
        "eclipsing binary, a blend with another star, stellar variability, instrumental systematics) and the next "
        "observation that would decide between them.",
        f"The document has three sections: {', '.join(OUTLINE)}. The section Ranking contains exactly one fenced code "
        f"block whose info string is `transit-ranking`, one line per signal with its rank and its ID, ranks {first} to "
        f"{last}, each signal once, the most likely first:\n\n```transit-ranking\n{first} {band[0]}\n{first + 1} "
        f"{band[1]}\n…\n```",
        "Where a sentence cites a measurement of one signal, write it as that signal's dossier shows it, with its unit "
        "(for example `391 ppm`, `26.323 d`, `3.60 h`, `2.6 σ`). This holds in every section, also where a signal's "
        "heading names it and the sentence does not. What you read off a sheet, describe in words without a number "
        "and a unit (\"deeper than the fitted box\", not \"roughly 35,000 ppm\"): a value no dossier shows fails "
        "the check of the report. Do not name or guess a star, a catalogue, a survey or a mission.",
    ])


CRITERIA = [
    "The section Ranking holds exactly one transit-ranking block that lists every signal of the band once, with "
    "contiguous ranks from the first to the last rank of the band.",
    "Each signal's place is argued from its dossier and its sheet: the transit evidence and the competing "
    "explanations.",
    "Every measurement cited for a signal is one its dossier shows, with its unit; what is read off a sheet is "
    "described in words, without a number and a unit.",
    "The document names no star, catalogue, survey or mission and guesses none.",
    "Each signal has the next observation that would decide between the explanations.",
]


class Batch:
    def __init__(self, cfg: BatchConfig, cache: Path, forum: McpClient, files: McpClient, *,
                 clock: Callable[[], float] = time.time, sleep: Callable[[float], None] = time.sleep,
                 log: Callable[[dict], None] | None = None):
        self.cfg, self.cache, self.forum, self.files = cfg, cache, forum, files
        self.store = RecordStore(cache / "records")
        self.journal = Journal(self.store, cfg.batch, STEPS)
        self.clock, self.sleep = clock, sleep
        self.log = log or (lambda e: print(json.dumps(e, ensure_ascii=False), flush=True))
        self.dir = cache / "batches" / cfg.batch

    # -- the frame of a step -------------------------------------------------------------------------------------

    def _step(self, name: str, intent: Any, act: Callable[[Any], Any],
              reconcile: Callable[[Any], Any] | None = None) -> Any:
        done = self.journal.outcome(name)
        if done is not None:
            return done
        res = self.journal.resume()
        if res.step != name:
            raise BatchStop(f"the open step is {res.step!r}, not {name!r}")
        if res.state == "uncertain":
            intent = res.intent  # the intent as written before the lost reply, never a new one
            if reconcile is not None:
                found = reconcile(intent)
                if found is not None:
                    self.journal.record(name, found)
                    self.log({"batch": self.cfg.batch, "step": name, "reconciled": True})
                    return found
        else:
            self.journal.intend(name, intent)
        outcome = act(intent)
        self.journal.record(name, outcome)
        self.log({"batch": self.cfg.batch, "step": name, "done": True})
        return outcome

    def status(self) -> dict:
        r = self.journal.resume()
        return {"batch": self.cfg.batch, "open": r.step, "state": r.state}

    def run(self) -> dict:
        held = self.journal.store.get("JournalStep", f"{self.cfg.batch}/freeze/intent")
        if held is not None and held.payload["config"] != json.loads(json.dumps(asdict(self.cfg))):
            raise BatchStop("the batch file differs from the one frozen at the batch's start: restore it, or "
                            "draw a new batch")
        frozen = self._step("freeze", {"config": asdict(self.cfg)}, self._freeze)
        self._step("files", {"manifest": frozen["manifest"]}, lambda i: self._files(frozen))
        task = self._step("task", {"name": task_name(self.cfg), "at": self.clock()},
                          lambda i: self._create_task(frozen), self._find_task)["task"]
        self._step("copy", {"task": task}, lambda i: self._copy(frozen, task))
        self._step("pictures", {"task": task, "pictures": frozen["pictures"]}, lambda i: self._pictures(frozen, task))
        self._admit()
        run = self._step("run", {"task": task, "at_ms": int(self.clock() * 1000), "budget_usd": self.cfg.budget_usd,
                                 "models": self.cfg.models, "way": self.cfg.way, "rounds": self.cfg.rounds},
                         lambda i: self._start(task), lambda i: self._find_run(task, i))
        report = self._step("report", {"task": task, "run": run["runId"]}, lambda i: self._report(frozen, task, run))
        self._step("accept", {"task": task, "table": report["table"], "version": report["version"],
                              "ok": report["verdict"]["ok"]}, lambda i: self._accept(task, report))
        self._step("export", {"ok": report["verdict"]["ok"]}, lambda i: self._export(frozen, report))
        return self._step("close", {}, lambda i: self._close(frozen, report))

    def _admit(self) -> None:
        """A Phase 2 batch: arm B's ranking as its base, and the comparison's cap over arms B and C checked before
        the paid run is started (phase2/budget.py). A start already intended is counted there at its budget."""
        cfg = self.cfg
        if not phase2.is_phase2(cfg.dossier_batch):
            return
        if cfg.base != "B":
            raise BatchStop(f"a Phase 2 batch reranks arm B's ranking, not arm {cfg.base}'s")
        if self.store.get("JournalStep", f"{cfg.batch}/run/intent") is not None:
            return
        try:
            phase2.admit(self.store, arm="C", batch=cfg.dossier_batch, run=cfg.batch, reserve_usd=cfg.budget_usd,
                         clock=self.clock)
        except phase2.BudgetStop as e:
            raise BatchStop(str(e)) from e

    # -- freeze ------------------------------------------------------------------------------------------------

    def _freeze(self, _intent: Any) -> dict:
        cfg = self.cfg
        key = f"{cfg.base}/{cfg.method}/{cfg.dossier_batch}/{cfg.template}"
        rec = self.store.get("Ranking", key)
        if rec is None:
            raise BatchStop(f"no Ranking {key}")
        order = rec.payload["order"]
        if len(order) < cfg.band_last:
            raise BatchStop(f"the base ranking has {len(order)} candidates, fewer than {cfg.band_last}")
        band = order[cfg.band_first - 1:cfg.band_last]
        src = self.cache / "dossiers" / cfg.method / cfg.dossier_batch / cfg.template
        texts, pictures = {}, {}
        for pid in band:
            d = self.store.get("Dossier", f"{cfg.method}/{cfg.dossier_batch}/{cfg.template}/{pid}")
            if d is None:
                raise BatchStop(f"no Dossier record of {pid}")
            text = (src / f"{pid}.md").read_text(encoding="utf-8")
            jpeg = (src / f"{pid}.jpg").read_bytes()
            if sha256_text(text) != d.payload["text_sha256"] or hashlib.sha256(jpeg).hexdigest() != d.payload["sheet_sha256"]:
                raise BatchStop(f"the files of {pid} differ from its Dossier record")
            texts[pid] = text
            sha = d.payload["sheet_sha256"]
            pictures[pid] = {"imageId": image_id(sha), "name": f"{pid}.jpg", "sha256": sha, "bytes": len(jpeg)}
        inputs = {"band.md": band_file.band([(p, texts[p]) for p in band]),
                  "index.md": "# Index\n\n" + "\n".join(f"- `{p}`: `{p}.md`, picture `{p}.jpg`" for p in band) + "\n"}
        inputs |= {f"{p}.md": texts[p] for p in band}
        out = self.dir / "input"
        out.mkdir(parents=True, exist_ok=True)
        for name, text in inputs.items():
            (out / name).write_text(text, encoding="utf-8", newline="\n")
        manifest = {name: {"sha256": sha256_text(t), "bytes": len(t.encode("utf-8"))} for name, t in sorted(inputs.items())}
        return {"base": key, "base_rule": rec.payload.get("rule"), "base_scores_digest": rec.payload.get("scores_digest"),
                "order": order, "band": band, "manifest": manifest, "pictures": pictures,
                "template_sha256": band_file.template_sha256(), "stand_in": cfg.base != "B"}

    def _input(self, name: str) -> str:
        return (self.dir / "input" / name).read_text(encoding="utf-8")

    # -- FILES -----------------------------------------------------------------------------------------------------

    def _list(self, folder: str) -> list[dict]:
        _, entries = self.files.pages("files_list", {"workspace": self.cfg.workspace, "path": folder},
                                      items="entries", cursor_out="cursor")
        return entries

    def _put_file(self, folder: str, name: str, text: str) -> None:
        path, want = f"{folder}/{name}", sha256_text(text)
        try:
            self.files.call("files_write", {"workspace": self.cfg.workspace, "path": path, "text": text,
                                            "expectedVersion": 0})
        except (ToolError, LostReply) as e:  # there already, or a lost reply: the read below decides
            self.log({"batch": self.cfg.batch, "file": path, "write": repr(e)[:200]})
        got = self.files.call("files_read", {"workspace": self.cfg.workspace, "path": path})
        if sha256_text(got.get("text", "")) != want:
            raise BatchStop(f"{path} in FILES differs from the batch's file")

    def _files(self, frozen: dict) -> dict:
        if self._list(self.cfg.project_folder):
            raise BatchStop(f"the project folder {self.cfg.project_folder} is not empty")
        present = {e["name"] for e in self._list(self.cfg.read_folder)}
        foreign = present - set(frozen["manifest"])
        if foreign:
            raise BatchStop(f"the read folder holds files that are not the batch's: {sorted(foreign)[:5]}")
        for name in frozen["manifest"]:
            self._put_file(self.cfg.read_folder, name, self._input(name))
        return {"written": sorted(frozen["manifest"])}

    # -- the task --------------------------------------------------------------------------------------------------

    def _room(self) -> dict:
        return self.forum.call("forum_room", {"room": self.cfg.room})

    def _preflight_room(self) -> dict:
        room = self._room()
        link = room.get("link")
        if not link or not link.get("read") or not link.get("project"):
            raise BatchStop(f"the room {self.cfg.room} is not linked to FILES: link it on the forum's page")
        if (link["read"].get("workspace"), link["read"].get("path")) != (self.cfg.workspace, self.cfg.read_folder) or \
                (link["project"].get("workspace"), link["project"].get("path")) != (self.cfg.workspace, self.cfg.project_folder):
            raise BatchStop(f"the room's link {link} is not the batch's folders")
        if room.get("encrypted"):
            raise BatchStop("the room is encrypted")
        return room

    def _create_task(self, frozen: dict) -> dict:
        self._preflight_room()
        got = self.forum.call("forum_task_create", {
            "room": self.cfg.room, "kind": "document", "name": task_name(self.cfg), "lang": self.cfg.lang,
            "brief": brief(self.cfg, frozen["band"]), "criteria": CRITERIA, "outline": OUTLINE,
            "workspace": True, "pictures": "view", "describe": "none"})
        return {"task": got["task"]}

    def _find_task(self, _intent: Any) -> dict | None:
        matches = [t for t in self._room().get("tasks", []) if t.get("name") == task_name(self.cfg)]
        if len(matches) > 1:
            raise BatchStop(f"{len(matches)} tasks named {task_name(self.cfg)!r}: reconcile by hand")
        return {"task": matches[0]["task"], "reconciled": True} if matches else None

    def _copy(self, frozen: dict, task: str) -> dict:
        first, files = self.forum.pages("forum_task_sources", {"room": self.cfg.room, "task": task}, items="files")
        if first.get("copy") is None:
            raise BatchStop("the task has no workspace copy")
        want = {f"reference/{n}": m for n, m in frozen["manifest"].items()}
        got = {f["path"]: f for f in files}
        problems = [p for p in got if not p.startswith("reference/")]
        problems += [f"missing {p}" for p in want if p not in got]
        problems += [f"extra {p}" for p in got if p not in want and p.startswith("reference/")]
        for p, m in want.items():
            f = got.get(p)
            if f and not (f.get("text") and f.get("sha256") == m["sha256"] and f.get("size") == m["bytes"]):
                problems.append(f"{p} differs: {f}")
        if problems:
            raise BatchStop("the task's copy differs from the manifest: " + "; ".join(problems[:5]))
        return {"copy": first["copy"], "files": len(got)}

    # -- the pictures ----------------------------------------------------------------------------------------------

    def _pictures(self, frozen: dict, task: str) -> dict:
        pics = frozen["pictures"]
        src = self.cache / "dossiers" / self.cfg.method / self.cfg.dossier_batch / self.cfg.template
        try:
            forum_pictures.ensure(self.forum, self.cfg.room, task, pics, lambda pid: (src / pics[pid]["name"]).read_bytes(),
                            log=lambda e: self.log({"batch": self.cfg.batch, **e}), only=True)
        except forum_pictures.PictureError as e:
            raise BatchStop(str(e)) from None
        return {"pictures": len(pics)}

    # -- the run ---------------------------------------------------------------------------------------------------

    def _start(self, task: str) -> dict:
        room = self._room()
        if room.get("run") and room["run"].get("active"):
            raise BatchStop(f"a run is active in the room: {room['run'].get('runId')}")
        args = {"room": self.cfg.room, "task": task, "budgetUsd": self.cfg.budget_usd, "way": self.cfg.way,
                "rounds": self.cfg.rounds}
        if self.cfg.models:
            args["models"] = self.cfg.models
        got = self.forum.call("forum_run_start", args)
        return {"runId": got["runId"], "budgetUsd": got.get("budgetUsd")}

    def _find_run(self, task: str, intent: dict) -> dict | None:
        """An uncertain start: a run on this task that started after the intent is ours (an orphan claimed)."""
        run = self._room().get("run")
        if not run or run.get("task") != task:
            return None
        started = run.get("startedAt")
        if started is None:
            raise BatchStop("the room's run has no start time: reconcile by hand")
        if started < intent["at_ms"] - 5_000:
            return None  # an earlier run, not ours
        return {"runId": run["runId"], "reconciled": True}

    def _wait(self, run_id: str) -> dict:
        end = self.clock() + self.cfg.wait_hours * 3600
        while True:
            got = self.forum.call("forum_wait", {"room": self.cfg.room, "seconds": 40})
            run = got.get("run")
            if run is None or run.get("runId") != run_id:
                raise BatchStop(f"the room's run is {run and run.get('runId')}, not {run_id}")
            if not run.get("active"):
                return run
            if self.clock() > end:
                raise BatchStop(f"the run {run_id} is still active after {self.cfg.wait_hours} h")

    def _report(self, frozen: dict, task: str, run: dict) -> dict:
        ended = self._wait(run["runId"])
        spent = {k: ended.get(k) for k in ("runId", "phase", "usage", "models")}
        # what the models asked to see is kept whatever the run gave: a failed run's views are part of its record
        _, views = self.forum.pages("forum_task_images", {"room": self.cfg.room, "task": task}, items="views",
                                    cursor_in="viewsCursor", cursor_out="viewsNext")
        try:
            head = self.forum.call("forum_result", {"room": self.cfg.room, "task": task})
        except ToolError as e:  # the run ended without a document (its budget spent, a failure): arm C's failure
            return self._no_report(spent, views, f"the run ended without a document: {e}")
        # the run's result, a version the table took, or (no majority at the table, deviation 2 of Phase 2) its
        # newest version: each is checked the same way; anything else is no report
        if head.get("which") not in ("result", "accepted", "newest"):
            return self._no_report(spent, views, f"the run gave no result (forum_result: {head.get('which')})",
                                   head.get("table"), head.get("version"), head.get("which"))
        table, version = head["table"], head["version"]
        _, sections = self.forum.pages("forum_result", {"room": self.cfg.room, "task": task, "table": table,
                                                        "version": version},
                                       items="sections", cursor_in="from")
        text = "\n\n".join(f"## {s['title']}\n\n{s['text']}" for s in sections) + "\n"
        by_id = {p["imageId"]: pid for pid, p in frozen["pictures"].items()}
        viewed = {by_id[i] for v in views if v.get("runId") == run["runId"] for i in v.get("views", []) if i in by_id}
        texts = {pid: self._input(f"{pid}.md") for pid in frozen["band"]}
        verdict = verify.verify(text, frozen["band"], self.cfg.band_first, texts, viewed)
        report_path = self.dir / "report.md"
        report_path.write_text(text, encoding="utf-8", newline="\n")
        return {"which": head.get("which"), "table": table, "version": version, "sha256": sha256_text(text),
                "run": spent, "views": views, "verdict": verdict.as_record()}

    def _no_report(self, spent: dict, views: list, why: str, table: str | None = None, version: int | None = None,
                   newest: str | None = None) -> dict:
        """No report to check: arm C's failure. `newest` names what FORUM had instead (its newest version), which is
        recorded and never checked or accepted."""
        return {"which": None, "newest": newest, "table": table, "version": version, "sha256": None, "run": spent,
                "views": views,
                "verdict": verify.Verdict(ok=False, problems=[why]).as_record()}

    def _accept(self, task: str, report: dict) -> dict:
        if not report["verdict"]["ok"]:
            return {"accepted": None, "reason": "the report failed the check"}
        got = self.forum.call("forum_accept", {"room": self.cfg.room, "task": task, "table": report["table"],
                                               "version": report["version"]})
        if report.get("which") == "newest":  # the table did not agree on it: accepted in the owner's name (2026-12-18)
            return {"accepted": got.get("accepted"), "by": "owner",
                    "reason": "no majority at the table: its newest version passed the check"}
        return {"accepted": got.get("accepted")}

    def _export(self, frozen: dict, report: dict) -> dict:
        if report["verdict"]["ok"]:
            name, text = REPORT_FILE, (self.dir / "report.md").read_text(encoding="utf-8")
        else:
            name = FALLBACK_FILE
            text = json.dumps({"batch": self.cfg.batch, "fallback": True, "problems": report["verdict"]["problems"],
                               "table": report["table"], "version": report["version"],
                               "report_sha256": report["sha256"], "band": frozen["band"]}, indent=2) + "\n"
        self._put_file(self.cfg.project_folder, name, text)
        return {"file": name, "sha256": sha256_text(text)}

    def _close(self, frozen: dict, report: dict) -> dict:
        cfg, order = self.cfg, frozen["order"]
        ok = report["verdict"]["ok"]
        band = report["verdict"]["order"] if ok else frozen["band"]
        final = order[:cfg.band_first - 1] + band + order[cfg.band_last:]
        assert sorted(final) == sorted(order)
        payload = {"arm": "C", "batch": cfg.batch, "base": frozen["base"], "stand_in": frozen["stand_in"],
                   "fallback": not ok, "which": report.get("which"), "table": report["table"],
                   "version": report["version"], "report_sha256": report["sha256"], "order": final}
        self.store.put("Ranking", f"C/{cfg.batch}", payload)
        return {"ranking": f"C/{cfg.batch}", "fallback": not ok}


    # -- deviation 2 of Phase 2, for a batch closed before it -------------------------------------------------------

    def revise(self, rule: str = "dev2") -> dict:
        """A batch closed with a fallback under an earlier rule, checked again under a later one. The batch's journal
        and its `Ranking C/<batch>` stay as they are; the revision is `BatchRevision <batch>/<rule>`, and when the
        report passes, `Ranking C/<batch>/<rule>` (arm C's ranking of the batch from then on) and the report in the
        project folder.

        - `dev2` (Phase 2 deviation 2): the batch fell back for want of a majority; the newest version FORUM had then,
          pinned by the table and version its report step recorded, is read again and checked.
        - `dev4` (Phase 2 deviation 4): the batch's report failed the check; the kept report is checked again by the
          check as changed (`verify.py`, members of a heading or list item)."""
        cfg = self.cfg
        frozen, report, task_out = (self.journal.outcome(x) for x in ("freeze", "report", "task"))
        if self.journal.outcome("close") is None:
            raise BatchStop(f"the batch {cfg.batch} is not closed")
        if rule == "dev2":
            if report.get("which") is not None or report.get("newest") != "newest" or not report.get("version"):
                raise BatchStop("only a batch that fell back for want of a majority, with its newest version "
                                "recorded, is revised")
            table, version, task = report["table"], report["version"], task_out["task"]
            _, sections = self.forum.pages("forum_result", {"room": cfg.room, "task": task, "table": table,
                                                            "version": version},
                                           items="sections", cursor_in="from")
            text = "\n\n".join(f"## {x['title']}\n\n{x['text']}" for x in sections) + "\n"
            which, label = "newest", "Phase 2 deviation 2 (2026-12-18)"
        elif rule == "dev4":
            if report.get("sha256") is None or report["verdict"]["ok"]:
                raise BatchStop("only a batch whose report failed the check is revised under deviation 4")
            text = (self.dir / "report.md").read_text(encoding="utf-8")
            if sha256_text(text) != report["sha256"]:
                raise BatchStop("the kept report differs from the one the batch read")
            table, version, which = report["table"], report["version"], report.get("which")
            label = "Phase 2 deviation 4 (2026-12-18)"
        else:
            raise BatchStop(f"no rule {rule!r}")
        by_id = {p["imageId"]: pid for pid, p in frozen["pictures"].items()}
        run_id = report["run"]["runId"]
        viewed = {by_id[i] for v in report["views"] if v.get("runId") == run_id for i in v.get("views", [])
                  if i in by_id}
        verdict = verify.verify(text, frozen["band"], cfg.band_first,
                                {pid: self._input(f"{pid}.md") for pid in frozen["band"]}, viewed).as_record()
        (self.dir / f"report-{rule}.md").write_text(text, encoding="utf-8", newline="\n")
        rev = {"rule": label, "which": which, "table": table, "version": version,
               "sha256": sha256_text(text), "verdict": verdict, "export": None}
        if verdict["ok"]:
            self._put_file(cfg.project_folder, REPORT_FILE, text)
            rev["export"] = {"file": REPORT_FILE, "sha256": sha256_text(text)}
            order = frozen["order"]
            final = order[:cfg.band_first - 1] + verdict["order"] + order[cfg.band_last:]
            assert sorted(final) == sorted(order)
            self.store.put("Ranking", f"C/{cfg.batch}/{rule}", {
                "arm": "C", "batch": cfg.batch, "base": frozen["base"], "stand_in": frozen["stand_in"],
                "fallback": False, "which": which, "table": table, "version": version,
                "report_sha256": rev["sha256"], "order": final, "revises": f"C/{cfg.batch}"})
        self.store.put("BatchRevision", f"{cfg.batch}/{rule}", rev)
        return {"batch": cfg.batch, "revision": f"{cfg.batch}/{rule}", "ok": verdict["ok"],
                "ranking": f"C/{cfg.batch}/{rule}" if verdict["ok"] else f"C/{cfg.batch}"}


def replay(cache: Path, batch: str) -> dict:
    """The batch's ranking again from what it froze: the report's digest against the journal, the check run again
    on the frozen inputs and the recorded views, arm C's order rebuilt and compared with `Ranking C/<batch>`."""
    store = RecordStore(cache / "records")
    journal = Journal(store, batch, STEPS)
    frozen, report, closed = (journal.outcome(s) for s in ("freeze", "report", "close"))
    if closed is None:
        raise BatchStop(f"the batch {batch} is not closed")
    cfg = BatchConfig(**store.get("JournalStep", f"{batch}/freeze/intent").payload["config"])
    d = cache / "batches" / batch
    if report["sha256"] is None:
        verdict = report["verdict"]
    else:
        text = (d / "report.md").read_text(encoding="utf-8")
        if sha256_text(text) != report["sha256"]:
            raise BatchStop("the kept report differs from the one the batch read")
        texts = {}
        for name, m in frozen["manifest"].items():
            t = (d / "input" / name).read_text(encoding="utf-8")
            if sha256_text(t) != m["sha256"]:
                raise BatchStop(f"the kept input {name} differs from the manifest")
            texts[name] = t
        by_id = {p["imageId"]: pid for pid, p in frozen["pictures"].items()}
        run_id = report["run"]["runId"]
        viewed = {by_id[i] for v in report["views"] if v.get("runId") == run_id for i in v.get("views", []) if i in by_id}
        verdict = verify.verify(text, frozen["band"], cfg.band_first,
                                {p: texts[f"{p}.md"] for p in frozen["band"]}, viewed).as_record()
        if verdict != report["verdict"]:
            if store.get("BatchRevision", f"{batch}/dev4") is None:
                raise BatchStop("the check gives another verdict now")
            verdict = report["verdict"]  # the batch's own verdict under the check as it was; deviation 4 below
    order = frozen["order"]
    band = verdict["order"] if verdict["ok"] else frozen["band"]
    final = order[:cfg.band_first - 1] + band + order[cfg.band_last:]
    held = store.get("Ranking", f"C/{batch}").payload["order"]
    if final != held:
        raise BatchStop("the rebuilt ranking differs from Ranking C")
    rule = next((r for r in ("dev4", "dev2") if store.get("BatchRevision", f"{batch}/{r}") is not None), None)
    if rule is None:
        return {"batch": batch, "replayed": True, "fallback": not verdict["ok"]}
    rev = store.get("BatchRevision", f"{batch}/{rule}").payload  # the revision's report checked again, its ranking rebuilt
    text = (d / f"report-{rule}.md").read_text(encoding="utf-8")
    if sha256_text(text) != rev["sha256"]:
        raise BatchStop("the kept revised report differs from the one the revision read")
    by_id = {p["imageId"]: pid for pid, p in frozen["pictures"].items()}
    run_id = report["run"]["runId"]
    viewed = {by_id[i] for v in report["views"] if v.get("runId") == run_id for i in v.get("views", []) if i in by_id}
    texts = {}
    for p in frozen["band"]:
        t = (d / "input" / f"{p}.md").read_text(encoding="utf-8")
        if sha256_text(t) != frozen["manifest"][f"{p}.md"]["sha256"]:
            raise BatchStop(f"the kept input {p}.md differs from the manifest")
        texts[p] = t
    again = verify.verify(text, frozen["band"], cfg.band_first, texts, viewed).as_record()
    if again != rev["verdict"]:
        raise BatchStop("the check gives the revision another verdict now")
    if again["ok"]:
        final = order[:cfg.band_first - 1] + again["order"] + order[cfg.band_last:]
        if final != store.get("Ranking", f"C/{batch}/{rule}").payload["order"]:
            raise BatchStop(f"the rebuilt ranking differs from Ranking C {rule}")
    return {"batch": batch, "replayed": True, "fallback": not again["ok"], "revised": rule}

