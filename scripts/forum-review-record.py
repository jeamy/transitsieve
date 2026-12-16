"""Turn the export of a FORUM review room into a human-readable record for the repository.

    uv run python scripts/forum-review-record.py <export.json> <out dir>

The export is the JSON of the room's own API, read in the signed-in browser (the room snapshot, `/talk/<block>` of
tables A and B, `/outcome/<block>`, `/scripts`, `/register`, `/plan/<block>` of both tables with every version, and the
accepted result as Markdown). Nothing is summarized away: every message, vote, decision, objection, ballot, comparison,
script and revision appears with its time, its author and its full text.

Written:
- README.md: what was reviewed, the verdict, the cost, the course of the run, and how the decision came about;
- transcript.md: everything said and done, in order of time, phase by phase;
- decisions.md: each decision of a table with its proposal and every vote on it;
- objections-and-ballots.md: every objection with its fix and state, every ballot criterion by criterion;
- comparison.md: the blind comparison of the two tables, criterion by criterion, and the final round;
- scripts.md: every script a model ran in the room, with its code and its result;
- revisions-table-A.md, revisions-table-B.md: every version of each table's document, the changed sections in full;
- result.md: the accepted document with FORUM's generated appendix;
- export.json: the export itself.

A `notes.md` written by hand in the out dir (what the record does not show by itself) is linked from README.md.
"""

from __future__ import annotations

import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Vienna")
PHASE = {"A": "Table A (taking turns)", "B": "Table B (all write, review each other)", "F": "Final round (both tables' points)"}
KIND = {"understanding": "how I understand the brief", "proposal": "proposal", "vote": "vote", "question": "question",
        "answer": "answer", "note": "note"}


def when(ts: int | str) -> str:
    t = datetime.fromtimestamp(int(ts) / 1000, tz=timezone.utc)
    return f"{t.astimezone(TZ):%Y-%m-%d %H:%M:%S} {t.astimezone(TZ).tzname()}"


def quote(text: str) -> list[str]:
    return [f"> {line}".rstrip() for line in str(text).split("\n")]


class Names:
    def __init__(self, d: dict) -> None:
        run = d["snapshot"].get("run") or {}
        self.alias: dict[str, str] = dict(run.get("aliases") or {})
        for r in d["snapshot"].get("rollcall") or []:
            self.alias.setdefault(r["model"], r["alias"])

    def __call__(self, model: str, author: str = "") -> str:
        if model == "human":
            return f"the owner ({author})" if author and author not in ("human", "person") else "the owner"
        if model == "table":
            return "FORUM (the comparison)" if author == "comparison" else "FORUM"
        a = self.alias.get(model)
        return f"{a} ({model})" if a else model


def phase_of(run_id: str | None) -> str:
    return (run_id or "")[-1:] if run_id and run_id[-2:-1] == "-" else ""


def message_lines(m: dict, name: Names) -> list[str]:
    head = f"**{when(m['ts'])}** · {name(m['model'], m['author'])} · {KIND.get(m['kind'], m['kind'])}"
    if m.get("stance"):
        head += f" · {m['stance']}"
    if m.get("thread") and m["thread"] != m.get("msgId"):
        head += f" · on #{m['thread']}"
    if m.get("to"):
        head += f" · to {m['to']}"
    head += f" · #{m.get('msgId', '?')}"
    if m.get("round") not in (None, ""):
        head += f" · round {m['round']}"
    out = [head, ""] + quote(m["text"])
    if m.get("takeover"):
        t = m["takeover"]
        out += ["", f"(take-over: section \"{t.get('title')}\" of table {t.get('table')} version {t.get('version')} "
                    f"into {t.get('into')})"]
    return out + [""]


def objection_lines(o: dict, name: Names, titles: dict[str, str]) -> list[str]:
    out = [f"**{when(o['ts'])}** · objection #{o['objId']} by {name(o['model'], o['author'])} on section "
           f"\"{titles.get(o['sectionId'], o['sectionId'])}\" · round {o.get('round', '?')} · state: **{o['state']}**"
           + (f" · revised in version {o['revisedIn']}" if o.get("revisedIn") else "")
           + (f" · origin {o['origin']}" if o.get("origin") else ""), ""]
    if o.get("quote"):
        out += ["Quoted from the section:", ""] + quote(o["quote"]) + [""]
    out += ["Defect:", ""] + quote(o["defect"]) + ["", "Fix asked for:", ""] + quote(o.get("fix", "")) + [""]
    return out


def ballot_lines(b: dict, name: Names, criteria: list[str]) -> list[str]:
    out = [f"**{when(b['ts'])}** · ballot by {name(b['model'], b['author'])} · round {b['round']} · version "
           f"{b['version']} · vote **{b['vote']}** · counts: {'yes' if b.get('counts') else 'no'}", "",
           "| # | Criterion | Met | Backed by a source | The model's reason |", "|---|---|---|---|---|"]
    for c in b.get("criteria") or []:
        crit = criteria[c["n"] - 1] if 0 < c["n"] <= len(criteria) else "?"
        out.append(f"| {c['n']} | {cell(crit)} | {'yes' if c.get('met') else 'no'} | "
                   f"{'yes' if c.get('backed') else 'no'} | {cell(c.get('text', ''))} |")
    return out + [""]


def cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def compare_lines(c: dict, name: Names, criteria: list[str]) -> list[str]:
    out = [f"**{when(c['ts'])}** · {name(c['model'], c['author'])} prefers **table {c['prefer']}**", "",
           "| # | Criterion | Prefers | The model's reason (X and Y are the blind labels it saw) |", "|---|---|---|---|"]
    for k in c.get("criteria") or []:
        crit = criteria[k["n"] - 1] if 0 < k["n"] <= len(criteria) else "?"
        out.append(f"| {k['n']} | {cell(crit)} | table {k['prefer']} | {cell(k.get('text', ''))} |")
    if c.get("points"):
        out += ["", "Points it would take over from the other document:", ""]
        out += [f"- {cell(json.dumps(p, ensure_ascii=False) if not isinstance(p, str) else p)}" for p in c["points"]]
    return out + [""]


def main(src: Path, dst: Path) -> None:
    d = json.loads(src.read_text(encoding="utf-8"))
    name = Names(d)
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst / "export.json")
    criteria: list[str] = d["talkB"].get("criteria") or d["talkA"].get("criteria") or []
    # a run at one table only leaves the other without a document (its export holds FORUM's error instead)
    tables = [t for t in ("A", "B") if "doc" in d["plan" + t]]
    titles = {s["sectionId"]: s["title"] for t in tables for s in d["plan" + t]["doc"]["sections"]}
    block = next(b for b in d["snapshot"]["blocks"] if b["blockId"] == d["block"])
    stat, chosen = d["outcome"].get("stat") or {}, d["outcome"].get("chosen") or {}
    msgs = sorted(d["talkA"]["messages"] + d["talkB"]["messages"], key=lambda m: (int(m["ts"]), m.get("msgId", "")))
    seen, uniq = set(), []
    for m in msgs:  # the owner's answer appears under both tables
        k = (m.get("msgId"), m["ts"], m["text"])
        if k not in seen:
            seen.add(k)
            uniq.append(m)
    msgs = uniq
    objs = sorted(d["talkA"]["objections"] + d["talkB"]["objections"], key=lambda o: int(o["ts"]))
    ballots = sorted(d["talkA"]["ballots"] + d["talkB"]["ballots"], key=lambda b: int(b["ts"]))
    decisions = sorted([dict(x, table=x.get("table", t[-1])) for t in ("talkA", "talkB") for x in d[t]["decisions"]],
                       key=lambda x: int(x["ts"]))
    scripts = sorted(d["scripts"].get("runs") or [], key=lambda r: int(r["ts"]))
    compares = sorted(d["outcome"].get("compares") or [], key=lambda c: int(c["ts"]))
    rollcall = sorted(d["snapshot"].get("rollcall") or [], key=lambda r: int(r["ts"]))
    lines = d["snapshot"].get("lines") or []
    accepted = (chosen.get("accept") or {})

    # ---- transcript: everything in order of time, phase by phase
    events: list[tuple[int, str, list[str]]] = []
    for r in rollcall:
        events.append((int(r["ts"]), phase_of(r["runId"]), [f"**{when(r['ts'])}** · {name(r['model'])} · roll call"
                       f" ({r.get('usage', {}).get('total', '?')} tokens)", ""] + quote(r["text"]) + [""]))
    for m in msgs:
        events.append((int(m["ts"]), phase_of(m.get("runId")) or m.get("table", ""), message_lines(m, name)))
    for o in objs:
        events.append((int(o["ts"]), phase_of(o.get("runId")), objection_lines(o, name, titles)))
    for b in ballots:
        events.append((int(b["ts"]), phase_of(b.get("runId")), ballot_lines(b, name, criteria)))
    for x in decisions:
        events.append((int(x["ts"]), x["table"], [f"**{when(x['ts'])}** · decision of table {x['table']} on #{x['thread']}"
                       f" · proposed by {name(x['proposer'])} · agreed: {', '.join(name(a) for a in x['agreed'])}"
                       f" · against: {', '.join(name(a) for a in x['against']) or 'nobody'} · of {x['of']}", ""]
                       + quote(x["text"]) + [""]))
    for c in compares:
        events.append((int(c["ts"]), "C", compare_lines(c, name, criteria)))
    for s in scripts:
        events.append((int(s["ts"]), phase_of(s.get("runId")), [f"**{when(s['ts'])}** · script `{s['scriptId']}` run by "
                       f"{s.get('by', '?')} ({s.get('language')}); code and result in [scripts.md](scripts.md#{s['scriptId']})", ""]))
    for ln in lines:
        events.append((int(ln["ts"]), "*", [f"**{when(ln['ts'])}** · FORUM: {ln['text']}", ""]))
    events.sort(key=lambda e: e[0])
    t = ["# Transcript of the review room", "",
         f"Room `{d['room']}`, task `{d['block']}`. Every entry with its time ({TZ.key}), its author and its full text, "
         "in order of time. The phase is named where it begins: table A and table B worked at the same time, so their "
         "entries interleave. FORUM's own status lines are marked \"FORUM:\".", "",
         "Kinds: *how I understand the brief* (the kickoff), *proposal* (put to the table's vote), *vote* (agree or "
         "disagree, on the proposal's thread #), *question* (to the table or to the owner), *answer*, *note*. A "
         "*decision* is a proposal the table agreed on. An *objection* is a model's finding against a section of the "
         "draft; a *ballot* is a model's vote on a whole version, criterion by criterion.", ""]
    label = {"A": "Table A", "B": "Table B", "F": "Final round", "C": "Blind comparison", "*": "FORUM", "": "Room"}
    for ts, ph, body in events:
        t += [f"<sub>{label.get(ph, ph)}</sub>", ""] + body
    (dst / "transcript.md").write_text("\n".join(t), encoding="utf-8")

    # ---- decisions with their threads
    out = ["# Decisions and how each was reached", "",
           "Each decision a table took: the proposal that started its thread, every vote and reply on that thread in "
           "order, and the outcome.", ""]
    for x in decisions:
        out += [f"## Table {x['table']}, #{x['thread']}", "", f"Decided {when(x['ts'])}: agreed by "
                f"{', '.join(name(a) for a in x['agreed'])}; against: {', '.join(name(a) for a in x['against']) or 'nobody'}"
                f" ({len(x['agreed'])} of {x['of']}).", ""] + quote(x["text"]) + ["", "The thread:", ""]
        for m in msgs:
            if m.get("thread") == x["thread"] and (m.get("table") == x["table"] or m["model"] == "human"):
                out += message_lines(m, name)
    open_threads = [m for m in msgs if m["kind"] in ("proposal", "question") and m.get("thread") == m.get("msgId")
                    and not any(x["thread"] == m["msgId"] for x in decisions)]
    out += ["## Proposals and questions that did not become a decision", ""]
    for m in open_threads:
        out += [f"### #{m['msgId']} ({label.get(phase_of(m.get('runId')), '')})", ""] + message_lines(m, name)
        out += [line for r in msgs if r.get("thread") == m["msgId"] and r is not m for line in message_lines(r, name)]
    (dst / "decisions.md").write_text("\n".join(out), encoding="utf-8")

    # ---- objections and ballots
    out = ["# Objections and ballots", "", "## Criteria every version was held against", ""]
    out += [f"{i}. {c}" for i, c in enumerate(criteria, 1)] + ["", "## Objections", ""]
    out += [line for o in objs for line in objection_lines(o, name, titles)] or ["None.", ""]
    out += ["## Ballots", ""] + ([line for b in ballots for line in ballot_lines(b, name, criteria)] or ["None.", ""])
    (dst / "objections-and-ballots.md").write_text("\n".join(out), encoding="utf-8")

    # ---- comparison and final round
    final = [m for m in msgs if phase_of(m.get("runId")) == "F"]
    out = ["# The blind comparison and the final round", "",
           "After both tables finished, each model compared the two documents without knowing which table wrote which "
           "(labels X and Y). The document most of them preferred became the base; points of the other one were put to "
           "the final round.", "", f"Outcome: base **table {stat.get('base')}**, preferred by "
           f"{(stat.get('prefer') or {}).get(stat.get('base'), '?')} of {sum((stat.get('prefer') or {}).values())}; "
           f"final round: {(stat.get('final') or {}).get('agreed')} of {(stat.get('final') or {}).get('points')} points "
           f"agreed, accepted: {(stat.get('final') or {}).get('accepted')}; result: table "
           f"{(stat.get('result') or {}).get('table')} version {(stat.get('result') or {}).get('version')}.", "",
           "| Table | Rounds | Tokens | Cost | Ended by | Accepted by the table | Approvals |", "|---|---|---|---|---|---|---|"]
    for k, v in (stat.get("tables") or {}).items():
        out.append(f"| {k} | {v['rounds']} | {v['tokens']:,} | ${v['costUsd']:.4f} | {v.get('ended', '')} | "
                   f"{'yes' if v.get('accepted') else 'no'} | {v.get('approvals')} |")
    out += ["", "## Each model's comparison", ""] + [line for c in compares for line in compare_lines(c, name, criteria)]
    out += ["## The final round", ""] + [line for m in final for line in message_lines(m, name)]
    (dst / "comparison.md").write_text("\n".join(out), encoding="utf-8")

    # ---- scripts
    out = ["# Scripts the models ran", "", "Each script ran in FORUM's sandbox against the repository at the pinned commit.",
           ""]
    for s in scripts:
        res = s.get("result")
        out += [f"<a id=\"{s['scriptId']}\"></a>", f"## `{s['scriptId']}`", "",
                f"{when(s['ts'])} · run by {s.get('by', '?')} · {label.get(phase_of(s.get('runId')), '')}", "",
                f"```{s.get('language', '')}", s["code"].rstrip(), "```", "", "Result:", "", "```",
                (json.dumps(res, ensure_ascii=False, indent=1) if not isinstance(res, str) else res), "```", ""]
    (dst / "scripts.md").write_text("\n".join(out), encoding="utf-8")

    # ---- revisions
    for tab in tables:
        vers = d["versions"][tab]
        items = sorted(vers.items(), key=lambda kv: int(kv[0])) if isinstance(vers, dict) else list(enumerate(vers, 1))
        out = [f"# Every version of table {tab}'s document", "",
               "Each version with its author and the sections it changed, those sections in full as they stood in it.", ""]
        for _, v in items:
            doc = v["doc"]
            out += [f"## Version {doc['version']}", "", f"{when(next(x['ts'] for x in d['plan' + tab]['versions'] if x['version'] == doc['version']))}"
                    f" · {name(doc['model'], doc['author'])} · changed: "
                    f"{', '.join(titles.get(c, c) for c in doc['changed'])}", ""]
            for s in doc["sections"]:
                if s["sectionId"] in doc["changed"]:
                    out += [f"### {s['title']} (rev. {s['rev']}, {name(s['model'], s['author'])})", "", s["text"].rstrip(), ""]
        (dst / f"revisions-table-{tab}.md").write_text("\n".join(out), encoding="utf-8")

    (dst / "result.md").write_text(d["resultMarkdown"], encoding="utf-8")

    # ---- README: the course and how the decision came about
    first = min(e[0] for e in events)
    last = max(e[0] for e in events)
    verdict = "REQUIRED CHANGES" if "REQUIRED CHANGES" in d["resultMarkdown"].split("## Verdict")[-1][:3000] else "see result.md"
    out = [f"# Review room `{d['room']}`", "",
           f"Exported {d['exported']} from FORUM. From {when(first)} to {when(last)}.", "",
           "## The task", ""] + quote(block["brief"]) + ["", "Criteria:", ""] + [f"{i}. {c}" for i, c in enumerate(criteria, 1)]
    out += ["", "## The models", ""] + [f"- {a}: {m}" for m, a in sorted(name.alias.items(), key=lambda kv: kv[1])]
    out += ["", "## Verdict", "", f"**{verdict}**: version {chosen.get('version')} of table {chosen.get('table')}, "
            f"accepted by {accepted.get('who', '?')} at {when(accepted['ts']) if accepted.get('ts') else '?'}. "
            "The text is in [result.md](result.md), section \"Verdict\".", "",
            "## How the decision came about", "", "FORUM's own account of the run, line by line:", ""]
    out += [f"- {when(ln['ts'])}: {ln['text']}" for ln in lines]
    out += ["", f"- Messages: {len(msgs)}; decisions: {len(decisions)}; objections: {len(objs)}; ballots: {len(ballots)}; "
            f"comparisons: {len(compares)}; scripts: {len(scripts)}.", "",
            "## The files", "",
            *(["- [notes.md](notes.md): written by hand, not generated: what the record does not show by itself."]
              if (dst / "notes.md").exists() else []),
            "- [transcript.md](transcript.md): everything said and done, in order of time.",
            "- [decisions.md](decisions.md): each decision with its proposal and every vote.",
            "- [objections-and-ballots.md](objections-and-ballots.md): every objection and every ballot.",
            "- [comparison.md](comparison.md): the blind comparison and the final round.",
            "- [scripts.md](scripts.md): the scripts the models ran, with code and result.",
            "- " + ", ".join(f"[revisions-table-{t}.md](revisions-table-{t}.md)" for t in tables) + ": every version.",
            "- [result.md](result.md): the accepted document with FORUM's appendix.",
            "- [export.json](export.json): the export these files are generated from "
            "(`scripts/forum-review-record.py`).", ""]
    (dst / "README.md").write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
