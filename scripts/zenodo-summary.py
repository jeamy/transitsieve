"""The figures and the summary file of the paper on the whole pilot (Phases 1 to 4), from the published aggregates alone.

    uv run python scripts/zenodo-summary.py [--out docs/zenodo-summary-0.1.0]

Reads the run summaries of the Phase 2 and Phase 3 papers and `phase4/result/2026-12-24.json` (sums only, no star), so
anyone with the repository can run it. Written: `summary_run_summary.json` and two figures:

- `summary_review_places.png`: the share of review places that reference positives fill, by arm, on Kepler and TESS;
- `summary_gaia_outcomes.png`: what Gaia DR4 says about the candidates and about the null cases.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ARM = {"A": "#257de0", "B": "#f47230", "C": "#1a9e80"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"
CLASSES = (("supporting dimming", "supporting dimming", "#0072b2", "white"), ("tension", "tension", "#d55e00", "white"),
           ("ambiguous source", "ambiguous source", "#e69f00", TEXT), ("ambiguous", "ambiguous", "#f0e442", TEXT),
           ("no usable coverage", "no usable coverage", "#d0d0d0", TEXT), ("unresolved", "unresolved", "#8c8c8c", "white"))


def collect(root: Path) -> dict:
    """The numbers of the paper's tables, each from the file that published it."""
    p2 = json.loads((root / "docs/zenodo-phase2-0.1.0/phase2_run_summary.json").read_text())
    p3 = json.loads((root / "docs/zenodo-phase3-0.1.0/phase3_run_summary.json").read_text())
    p4 = json.loads((root / "phase4/result/2026-12-24.json").read_text())
    rank = {"kepler-5": {"places": 160, "signals": p2["totals"]["signals"], "positives": p2["totals"]["positives"],
                         "chance": sum(b["positives"] / b["signals"] for b in p2["batches"]) / len(p2["batches"]),
                         "top20": {a: sum(b["top20"][a] for b in p2["batches"]) for a in "ABC"}}}
    for m in ("tess-0", "tess-4"):
        rows = p3[f"decide-{m}"]["per_batch"].values()
        rank[m] = {"places": 20 * len(rows), "signals": sum(r["signals"] for r in rows),
                   "positives": sum(r["positives"] for r in rows),
                   "chance": sum(r["positives"] / r["signals"] for r in rows) / len(rows),  # 20 random places in each batch
                   "top20": {a: sum(r["top20"][a]["positives"] for r in rows) for a in "AB"}}
    gaia = {}
    for m, r in p4.items():
        gaia[m] = {}
        for who, hit in (("candidates", lambda n: n.startswith("candidate, ")), ("nulls", lambda n: n == "null")):
            gs = [g for n, g in r["groups"].items() if hit(n)]
            gaia[m][who] = {"cases": sum(g["cases"] for g in gs), "judged": sum(g["judged"] for g in gs),
                            "outcomes": {k: sum(g["outcomes"].get(k, 0) for g in gs) for k, *_ in CLASSES}}
        gaia[m]["comparison"] = r["comparison"]
    return {"ranking": rank, "gaia_dr4": gaia}


def style(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=TEXT2, length=0)


def save(fig, path: Path) -> None:
    fig.savefig(path, dpi=300, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def fig_places(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(3.5, 2.7))
    names = (("kepler-5", "Kepler"), ("tess-0", "TESS, tess-0"), ("tess-4", "TESS, tess-4"))
    for i, (m, _) in enumerate(names):
        r = s["ranking"][m]
        arms = list(r["top20"])
        for j, a in enumerate(arms):
            x, v = i + (j - (len(arms) - 1) / 2) * 0.27, 100 * r["top20"][a] / r["places"]
            ax.bar(x, v, 0.24, color=ARM[a], label=f"arm {a}" if i == 0 else None)
            ax.text(x, v + 1.5, str(r["top20"][a]), ha="center", fontsize=7.5, color=TEXT)
        base = 100 * r["chance"]
        ax.plot([i - 0.45, i + 0.45], [base, base], color=TEXT, linewidth=1, linestyle=(0, (3, 2)),
                label="random order" if i == 0 else None)
    ax.set_xticks(range(3), [f"{n}\n{s['ranking'][m]['places']} places" for m, n in names], fontsize=8)
    ax.set_ylim(0, 105)
    ax.set_ylabel("places with a reference positive (%)", fontsize=8, color=TEXT)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    style(ax)
    ax.tick_params(axis="y", labelsize=8)
    ax.legend(frameon=False, fontsize=7.5, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0), columnspacing=1.2)
    save(fig, out)


def fig_gaia(s: dict, out: Path) -> None:
    rows = [(f"{m}, {w}", s["gaia_dr4"][m][w]) for m in ("tess-0", "tess-4") for w in ("candidates", "nulls")]
    fig, ax = plt.subplots(figsize=(7.2, 1.9))
    for y, (_, r) in enumerate(rows):
        left = 0.0
        for k, name, color, ink in CLASSES:
            v = r["outcomes"][k]
            w = 100 * v / r["cases"]
            ax.barh(y, w, 0.64, left=left, color=color, edgecolor="white", linewidth=1, label=name if y == 0 else None)
            if v and w >= 1.9:
                ax.text(left + w / 2, y, str(v), ha="center", va="center", fontsize=8, color=ink)
            left += w
    ax.set_yticks(range(4), [f"{n} ({r['cases']})" for n, r in rows])
    ax.set_ylim(3.5, -0.5)
    ax.set_xlim(0, 100)
    ax.set_xlabel("share of the cases (%); the numbers are counts", color=TEXT2)
    style(ax)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", colors=TEXT)
    ax.legend(frameon=False, ncol=6, fontsize=8, loc="lower center", bbox_to_anchor=(0.42, 1.0), handlelength=1.0, columnspacing=1.1)
    save(fig, out)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=root / "docs/zenodo-summary-0.1.0")
    out = ap.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    s = collect(root)
    (out / "summary_run_summary.json").write_text(json.dumps(s, indent=1) + "\n")
    fig_places(s, out / "summary_review_places.png")
    fig_gaia(s, out / "summary_gaia_outcomes.png")


if __name__ == "__main__":
    main()
