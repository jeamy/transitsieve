"""The figures and the run summary of the Phase 3 paper, from the published aggregates alone.

    uv run python scripts/zenodo-phase3.py [--results reviews/2026-12-22-phase3-results] [--out docs/zenodo-phase3-0.1.0]

Reads the JSON files of the results directory (sums only, no star, pseudonym or signal), so anyone with the repository can
run it. Written: `phase3_run_summary.json` (those files in one, by name) and four figures:

- `phase3_top20_by_batch.png`: reference positives in each arm's first 20, by batch and method;
- `phase3_top20_composition.png`: what fills the first 20 of each arm;
- `phase3_recovery_by_sectors.png`: strict recovery of eligible injections by the number of searched sectors;
- `phase3_withheld.png`: the withheld-sector test's outcomes for the first 20 of each arm.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ARM = {"A": "#257de0", "B": "#f47230"}  # as in the Phase 2 paper
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"
METHODS = (("tess-0", "tess-0 (SDE 9.5)"), ("tess-4", "tess-4 (SDE 11)"))
# Okabe-Ito colours, told apart under colour-vision deficiency; the numbers stand in the segments and in the tables
CLASSES = (("injected", "injected planet", "#0072b2", "white"), ("confirmed", "confirmed planet's system", "#56b4e9", TEXT),
           ("candidate", "planet candidate's star", "#009e73", "white"), ("binary", "eclipsing binary", "#d55e00", "white"),
           ("field", "field star", "#e69f00", TEXT), ("other", "other", "#d0d0d0", TEXT))
OUTCOMES = (("reproduced on target", "reproduced on target", "#0072b2", "white"),
            ("plausible neighbouring source", "centroid shift: neighbouring source", "#d55e00", "white"),
            ("covered but missing dip", "no dip", "#e69f00", TEXT),
            ("insufficient coverage", "insufficient coverage", "#d0d0d0", TEXT))


def style(ax, grid: str | None = "y") -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)
    ax.tick_params(colors=TEXT2, length=0)
    if grid:
        ax.grid(axis=grid, color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)


def save(fig, path: Path) -> None:
    fig.savefig(path, dpi=300, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def fig_top20(s: dict, out: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.5), sharey=True, gridspec_kw={"width_ratios": [7, 6]})
    for ax, (m, title) in zip(axes, METHODS):
        rows = s[f"decide-{m}"]["per_batch"]
        for i, r in enumerate(rows.values()):
            for arm, dx in (("A", -0.2), ("B", 0.2)):
                v = r["top20"][arm]["positives"]
                ax.bar(i + dx, v, 0.36, color=ARM[arm], label=f"arm {arm}" if i == 0 else None)
                ax.text(i + dx, v - 0.5, str(v), ha="center", va="top", fontsize=8, color="white", weight="bold")
        ax.axhline(20, color=TEXT2, linewidth=0.7, linestyle=(0, (4, 3)))
        ax.set_xticks(range(len(rows)), [f"{b.rsplit('-', 1)[1]}\n{r['positives']}" for b, r in rows.items()])
        ax.set_title(title, loc="left", fontsize=9.5, color=TEXT)
        ax.set_ylim(0, 23)
        ax.set_yticks(range(0, 21, 5))
        style(ax)
        ax.set_xlabel("batch, and its reference positives in all", color=TEXT2)
    axes[0].set_ylabel("reference positives in the first 20", color=TEXT)
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, ncol=2, loc="upper right", bbox_to_anchor=(0.99, 1.04))
    fig.tight_layout(w_pad=1.2)
    save(fig, out)


def stacked(ax, rows: list[tuple[str, dict[str, int]]], classes, label: bool = True) -> None:
    for y, (_, n) in enumerate(rows):
        total, left = sum(n.values()), 0.0
        for key, name, color, ink in classes:
            v = n.get(key, 0)
            w = 100 * v / total
            ax.barh(y, w, 0.62, left=left, color=color, edgecolor="white", linewidth=1.2, label=name if y == 0 else None)
            if v and w >= 2.4:
                ax.text(left + w / 2, y, str(v), ha="center", va="center", fontsize=8, color=ink)
            left += w
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_xlim(0, 100)
    ax.set_xlabel("share of the places (%); the numbers are counts", color=TEXT2)
    style(ax, None)
    ax.tick_params(axis="y", colors=TEXT)
    ax.spines["left"].set_visible(False)


def fig_composition(s: dict, out: Path) -> None:
    c = s["composition"]["methods"]
    rows = [(f"{m}, arm {a}", c[m]["composition"][a]) for m, _ in METHODS for a in "AB"]
    fig, ax = plt.subplots(figsize=(7.2, 2.1))
    stacked(ax, rows, CLASSES)
    ax.legend(frameon=False, ncol=3, loc="lower left", bbox_to_anchor=(-0.02, 1.0), handlelength=1.1, columnspacing=1.5)
    save(fig, out)


def withheld_rows(s: dict, variant: str) -> list[tuple[str, dict[str, int]]]:
    rows = []
    for m, _ in METHODS:
        for a in "AB":
            n = {k.split("/", 2)[2]: v for k, v in s[f"withheld-{m}"]["counts"].items() if k.startswith(f"{a}/{variant}/")}
            rows.append((f"{m}, arm {a}", n))
    return rows


def fig_withheld(s: dict, out: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.1), sharey=True)
    for ax, variant, title in zip(axes, ("tess", "inj"), ("stars' own curves", "injected curves (control)")):
        rows = withheld_rows(s, variant)
        stacked(ax, rows, OUTCOMES)
        ax.set_title(title, loc="left", fontsize=9.5, color=TEXT)
    axes[1].tick_params(axis="y", labelleft=False)
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 0.98),
               handlelength=1.1, columnspacing=1.3)
    fig.tight_layout(w_pad=1.5)
    save(fig, out)


def fig_recovery(s: dict, out: Path) -> None:
    r = s["recovery-by-sectors"]
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    for (m, _), dx, color, mark in zip(METHODS, (-0.12, 0.12), (TEXT, "#0072b2"), ("o", "s")):
        for i, (k, v) in enumerate(r[m].items()):
            p, (lo, hi) = 100 * v["strict"] / v["eligible"], (100 * x for x in v["wilson"])
            ax.plot([i + dx] * 2, [lo, hi], color=color, linewidth=1.2)
            ax.plot(i + dx, p, mark, ms=5, color=color, label=m if i == 0 else None)
    ax.set_xticks(range(len(r["tess-0"])), [f"{k}\nn = {v['eligible']}" for k, v in r["tess-0"].items()])
    ax.set_ylim(60, 100)
    ax.set_xlabel("searched sectors, eligible injections", color=TEXT2)
    ax.set_ylabel("recovered strictly (%)", color=TEXT)
    style(ax)
    ax.legend(frameon=False, loc="lower right")
    save(fig, out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", type=Path, default=Path("reviews/2026-12-22-phase3-results"))
    ap.add_argument("--out", type=Path, default=Path("docs/zenodo-phase3-0.1.0"))
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    s = {p.stem: json.loads(p.read_text()) for p in sorted(a.results.glob("*.json"))}
    s["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (a.out / "phase3_run_summary.json").write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "legend.fontsize": 8.5, "text.color": TEXT})
    fig_top20(s, a.out / "phase3_top20_by_batch.png")
    fig_composition(s, a.out / "phase3_top20_composition.png")
    fig_recovery(s, a.out / "phase3_recovery_by_sectors.png")
    fig_withheld(s, a.out / "phase3_withheld.png")


if __name__ == "__main__":
    main()
