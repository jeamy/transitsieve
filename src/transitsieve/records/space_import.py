"""The two Spaces of a cache and the import of its JSON Lines records into them (implementation plan T11).

- `cache/spaces/learning/`: the method and the measurements (`LEARNING`).
- `cache/spaces/evaluator/`, mode 700: everything of the sealed ledger, each type under the prefix `Sealed` (the public
  `SplitAssignment` and the sealed one are different records of one name), and the public records of the comparison
  (`EVALUATOR`).

Each directory holds the store file (`store.sqlite`), the content-addressed archive of its large fields (`archive/`)
and, while it is served, the socket (`space.sock`). A public type that is in neither list stops the import: a new
type is assigned to a Space by a decision, not by default.

The servers run on the cores `limits.cores()` gives, at nice 10, and under `limits.Throttle` together with the bridge.
This module imports the sealed ledger only inside the functions that read it (`tests/test_import_graph.py`).
"""

from __future__ import annotations

import json
import os
import subprocess
from collections.abc import Iterator
from dataclasses import dataclass, replace
from pathlib import Path

from .. import limits
from .spaces import Archive, Bridge, SpaceRecords, phi_spaces_dir, provision
from .store import RecordStore

LEARNING = ["MethodVersion", "MethodCost", "Environment", "ReviewAssent", "Evaluation", "StarAnalysis", "QualityCut",
            "Signal", "ControlItem", "Dossier", "PoolScore", "Sample", "FetchPlan"]
EVALUATOR = ["ManifestItem", "Ranking", "ArmBPlan", "ArmBGroup", "ArmBCall", "ArmBMerge", "ArmBUnusable", "JournalStep",
             "Preregistration", "SplitAssignment", "Phase2Draw"]
SEALED_PREFIX = "Sealed"
ROLES = ("learning", "evaluator")
ACTIVE = "ActiveMethod"


@dataclass(frozen=True)
class Layout:
    role: str
    root: Path

    @property
    def store(self) -> Path:
        return self.root / "store.sqlite"

    @property
    def socket(self) -> Path:
        return self.root / "space.sock"

    @property
    def archive(self) -> Path:
        return self.root / "archive"

    @property
    def private(self) -> bool:
        return self.role == "evaluator"


def spaces_root(cache: Path) -> Path:
    """Where the store files live: `TRANSITSIEVE_SPACES`, else `cache/spaces`. Every Space call is a durable SQLite
    commit with an fsync; on this machine's disk RAID (/dev/md0) that is about 7 calls a second, on its NVMe a few
    hundred, so the stores here live under ~/phi-soak/transitsieve-spaces (2026-12-17). The JSON Lines records stay
    the source; a store can be imported again."""
    env = os.environ.get("TRANSITSIEVE_SPACES")
    return Path(env).expanduser() if env else cache / "spaces"


def layout(cache: Path, role: str, root: Path | None = None) -> Layout:
    if role not in ROLES:
        raise ValueError(f"a Space is one of {ROLES}, not {role!r}")
    base = (root.expanduser() if root else spaces_root(cache)).resolve()  # absolute: the bridge runs in bridge/
    base.mkdir(parents=True, exist_ok=True)
    root = base / role
    root.mkdir(exist_ok=True, mode=0o700 if role == "evaluator" else 0o755)
    if role == "evaluator":
        os.chmod(root, 0o700)
    return Layout(role, root)


def _types_on_disk(root: Path) -> set[str]:
    return {p.stem for p in root.glob("*.jsonl")}


def check_assignment(cache: Path) -> None:
    """Every public type on disk belongs to one Space."""
    unassigned = _types_on_disk(cache / "records") - set(LEARNING) - set(EVALUATOR)
    if unassigned:
        raise ValueError(f"public record types assigned to no Space: {sorted(unassigned)} (records/space_import.py)")


@dataclass(frozen=True)
class Source:
    store: RecordStore
    type: str  # in the JSON Lines store
    as_type: str  # in the Space

    def records(self):
        for rec in self.store.records(self.type):
            yield rec if rec.type == self.as_type else replace(rec, type=self.as_type)


def sources(cache: Path, role: str) -> list[Source]:
    check_assignment(cache)
    public = RecordStore(cache / "records")
    on_disk = _types_on_disk(cache / "records")
    if role == "learning":
        return [Source(public, t, t) for t in LEARNING if t in on_disk]
    from .sealed import SealedLedger  # only here: the evaluator's import is the one reader of the sealed ledger

    sealed = SealedLedger(cache / "sealed")
    out = [Source(sealed, t, SEALED_PREFIX + t) for t in sorted(_types_on_disk(cache / "sealed"))]
    return out + [Source(public, t, t) for t in EVALUATOR if t in on_disk]


class Server:
    """The phi-spaces standalone service on a layout's store and socket, pinned and at nice 10."""

    def __init__(self, lay: Layout, *, node: str = "node"):
        self.lay, self.node, self.proc = lay, node, None

    def start(self) -> "Server":
        self.lay.socket.unlink(missing_ok=True)
        standalone = phi_spaces_dir() / "spaces" / "src" / "standalone.ts"
        cores = limits.cores()

        def child() -> None:
            os.sched_setaffinity(0, cores)
            os.nice(limits.NICE)

        self.proc = subprocess.Popen([self.node, "--experimental-strip-types", "--no-warnings", str(standalone),
                                      "--store", str(self.lay.store), "--listen", f"unix:{self.lay.socket}"],
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, preexec_fn=child)
        assert self.proc.stdout
        line = self.proc.stdout.readline()
        if "ready" not in line:
            rest = self.proc.stdout.read() if self.proc.poll() is not None else ""
            self.stop()
            raise RuntimeError(f"the {self.lay.role} Space did not start: {(line + rest).strip()[-500:]}")
        return self

    def stop(self) -> None:
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()
        self.lay.socket.unlink(missing_ok=True)


class Open:
    """A served Space for one command: provisioned when its store is new, started, its bridge and records opened,
    all throttled; stopped again on leaving."""

    def __init__(self, lay: Layout, *, max_space_mib: int = 512, max_doc_mib: int = 640):
        self.lay, self.limits = lay, (max_space_mib, max_doc_mib)

    def __enter__(self) -> SpaceRecords:
        if not self.lay.store.exists():
            provision(self.lay.store, max_space_mib=self.limits[0], max_doc_mib=self.limits[1])
            if self.lay.private:
                os.chmod(self.lay.store, 0o600)
        self.server = Server(self.lay).start()
        self.bridge = Bridge(f"unix:{self.lay.socket}")
        self.throttle = limits.Throttle(lambda: [p for p in (self.server.proc.pid, self.bridge.proc.pid)]).__enter__()
        return SpaceRecords(self.bridge, Archive(self.lay.archive, private=self.lay.private))

    def __exit__(self, *exc) -> None:
        self.throttle.__exit__(None, None, None)
        self.bridge.close()
        self.server.stop()


def import_all(cache: Path, role: str, recs: SpaceRecords, *, log=print) -> dict[str, dict[str, int]]:
    """A role's records into its Space; repeatable. The learning Space also gets the `ActiveMethod` pointer, the
    newest method a review assented to (the method of Phase 2)."""
    out: dict[str, dict[str, int]] = {}
    for src in sources(cache, role):
        n = {"written": 0, "exists": 0}
        for outcome in recs.put_records(src.records()):
            n[outcome] += 1
            if (n["written"] + n["exists"]) % 5000 == 0:
                log(json.dumps({"space": role, "type": src.as_type, **n}))
        out[src.as_type] = n
        log(json.dumps({"space": role, "type": src.as_type, **n, "done": True}))
    if role == "learning":
        method = active_method(cache)
        if recs.pointer(ACTIVE) != method:
            recs.set_pointer(ACTIVE, method)
        log(json.dumps({"space": role, "pointer": ACTIVE, "value": method}))
    return out


def active_method(cache: Path) -> str:
    """The method a review assented to last: a `ReviewAssent` is keyed by the method's name (kepler-5 since
    2026-12-15), and that name must be a `MethodVersion`."""
    store = RecordStore(cache / "records")
    assents = sorted(store.records("ReviewAssent"), key=lambda r: r.written)
    if not assents:
        raise ValueError("no ReviewAssent: no method is active")
    name = assents[-1].key
    if store.get("MethodVersion", name) is None:
        raise ValueError(f"the last ReviewAssent names {name!r}, which is no MethodVersion")
    return name


def verify_all(cache: Path, role: str, recs: SpaceRecords) -> dict[str, int]:
    """Each type in the Space holds exactly its source's keys and digests, every record put together and checked."""
    out = {}
    for src in sources(cache, role):
        want = {r.key: r.sha256 for r in src.records()}
        got = {r.key: r.sha256 for r in recs.records(src.as_type)}
        if want != got:
            missing, extra = set(want) - set(got), set(got) - set(want)
            changed = sum(1 for k in set(want) & set(got) if want[k] != got[k])
            raise ValueError(f"{src.as_type}: {len(missing)} missing, {len(extra)} extra, {changed} changed")
        out[src.as_type] = len(got)
    return out


def recover(recs: SpaceRecords) -> dict:
    """What a fresh worker with an empty cache takes from the learning Space alone: the active method's version and
    its cases (the signals of that method), each record checked against its digest."""
    method = recs.pointer(ACTIVE)
    if not method:
        raise ValueError(f"the learning Space has no {ACTIVE} pointer")
    version = recs.get("MethodVersion", method)
    if version is None:
        raise ValueError(f"{ACTIVE} names {method!r}, which the Space does not hold")
    cases = 0
    stars: set[str] = set()
    for rec in recs.records("Signal"):
        if rec.key.startswith(method + "/"):
            cases += 1
            stars.add(rec.key.split("/")[1])
    return {"method": method, "method_sha256": version.payload.get("sha256"), "cases": cases, "stars": len(stars)}


def iter_roles(role: str) -> Iterator[str]:
    yield from (ROLES if role == "both" else (role,))
