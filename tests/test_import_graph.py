"""The sealed ledger stays out of what reviewers and FORUM see (implementation plan T4): no module of the dossier
writer or the orchestrator's FORUM path reaches `transitsieve.records.sealed`, directly or through other modules."""

import ast
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
SEALED = "transitsieve.records.sealed"
# the search and the arms are blind too (T6): neither reaches the sealed ledger nor the evaluator that reads it
GUARDED = ("transitsieve.dossier", "transitsieve.forum", "transitsieve.batch", "transitsieve.analysis",
           "transitsieve.arms")
EVALUATOR = "transitsieve.evaluate"


def module_path(name: str) -> Path | None:
    base = SRC / Path(*name.split("."))
    for p in (base.with_suffix(".py"), base / "__init__.py"):
        if p.exists():
            return p
    return None


def imports_of(name: str) -> set[str]:
    path = module_path(name)
    if path is None:
        return set()
    package = name if path.name == "__init__.py" else name.rsplit(".", 1)[0]
    found: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            found |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base = package.rsplit(".", node.level - 1)[0] if node.level > 1 else package
                mod = f"{base}.{node.module}" if node.module else base
            else:
                mod = node.module or ""
            found.add(mod)
            found |= {f"{mod}.{a.name}" for a in node.names}  # `from x import y` may name a module y
    # importing a.b.c runs a/__init__ and a/b/__init__ too
    closed = set()
    for m in found:
        parts = m.split(".")
        closed |= {".".join(parts[:i]) for i in range(1, len(parts) + 1)}
    return {m for m in closed if m.startswith("transitsieve") and module_path(m)}


def reach(start: str) -> set[str]:
    seen, todo = set(), [start]
    while todo:
        m = todo.pop()
        if m in seen:
            continue
        seen.add(m)
        todo.extend(imports_of(m))
    return seen


def guarded_modules() -> list[str]:
    out = []
    for pkg in GUARDED:
        d = SRC / Path(*pkg.split("."))
        out += [pkg + ("" if p.name == "__init__.py" else "." + p.stem) for p in sorted(d.glob("*.py"))]
    return out


def test_no_guarded_module_reaches_the_sealed_ledger():
    assert guarded_modules()
    for m in guarded_modules():
        assert SEALED not in reach(m), f"{m} reaches {SEALED}"
        assert not any(r.startswith(EVALUATOR) for r in reach(m)), f"{m} reaches the evaluator"


def test_the_walk_sees_through_packages():
    # the check would be empty if the walker missed the records package's own imports
    assert "transitsieve.records.store" in reach("transitsieve.records")
    assert SEALED not in reach("transitsieve.records")
