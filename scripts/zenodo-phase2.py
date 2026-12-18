"""The figures and the compact run summary of the Phase 2 Zenodo bundle, from the records alone.

    uv run python scripts/zenodo-phase2.py [--cache cache] [--out docs/zenodo-phase2-0.1.0]

Reads the record store `cache/records` only, never the sealed ledger (`Phase2Result`, `Ranking`, `ArmBCall`, the batches' `JournalStep`s, `BatchRevision`,
`Preregistration`, `Phase2Rate`) and writes aggregates only: no star, pseudonym or signal leaves it. Written:

- `phase2_run_summary.json`: every number the paper's tables and figures use, with the records they come from;
- `phase2_top20_by_batch.png`: reference positives in each arm's top 20, by batch;
- `phase2_paired_differences.png`: per batch, the discordant positives b and c and d = b - c, of B against A and
  of C against B;
- `phase2_costs_by_batch.png`: what arms B and C cost, by batch;
- `phase2_top20_composition.png`: what fills each arm's eight top-20 lists;
- `phase2_net_gain_sensitivity.png`: each comparison's net gain under the three ways of counting;
- `phase2_power_analysis.png`: the preregistered power analysis (from `cache/logs/power-phase2-2000.json`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from transitsieve.phase2.draw import BATCHES  # noqa: E402
from transitsieve.phase2.evaluate import ranking_keys  # noqa: E402
from transitsieve.records import RecordStore  # noqa: E402

# the dataviz reference palette, categorical slots 1-3 in fixed order (validated: CVD and normal-vision pass; contrast
# below 3:1 for slots 2 and 3 on white, so every bar carries its value as a label and the paper has the table)
ARM = {"A": "#257de0", "B": "#f47230", "C": "#00b894"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"
DEVIATIONS = [
    {"n": 1, "what": "FORUM ballots: words quoted over several lines read whole; a slip of form no longer voids an "
                     "approval", "from": "p2-2", "code": "phi-spaces 0090d48", "utc": "2026-12-18 06:37"},
    {"n": 2, "what": "a table without a majority: its newest version is checked and used when it passes",
     "from": "p2-1 (revised)", "code": "transitsieve d7477d1", "utc": "2026-12-18 06:47"},
    {"n": 3, "what": "FORUM's rule against approval by authors alone per section in every round",
     "from": "p2-5", "code": "phi-spaces 7af53a7", "utc": "2026-12-18 08:24"},
    {"n": 4, "what": "the check holds a sentence to the members of its heading or list item",
     "from": "p2-5 (revised)", "code": "transitsieve fcaa1d8", "utc": "2026-12-18 09:09"},
]


def journal(store: RecordStore, batch: str, step: str) -> dict:
    rec = store.get("JournalStep", f"{batch}/{step}/outcome")
    return rec.payload if rec else {}


def collect(cache: Path) -> dict:
    store = RecordStore(cache / "records")
    results = sorted(store.records("Phase2Result"), key=lambda r: r.written)
    res = results[0]
    p = res.payload
    arm_b = {}
    for r in store.records("ArmBCall"):
        run = r.payload.get("run", "")
        if run.startswith("B/b-p2-"):
            b = run[4:]
            x = arm_b.setdefault(b, {"calls": 0, "usd": 0.0, "tokens_in": 0, "tokens_out": 0})
            x["calls"] += 1
            x["usd"] += r.payload.get("usd") or 0
            x["tokens_in"] += r.payload.get("tokens_in") or 0
            x["tokens_out"] += r.payload.get("tokens_out") or 0
    batches = []
    for j, b in enumerate(BATCHES):
        rep, acc = journal(store, b, "report"), journal(store, b, "accept")
        keys = ranking_keys(store, b)
        rev = store.get("BatchRevision", f"{b}/{keys['C'].rsplit('/', 1)[-1]}") if keys["C"] != f"C/{b}" else None
        usage = (rep.get("run") or {}).get("usage") or {}
        per = p["batches"][j]
        dec = {k: p["decisions"][k]["batches"][j] for k in ("B_vs_A", "C_vs_B", "C_vs_A")}
        batches.append({
            "batch": b, "signals": per["signals"], "positives": per["positives"], "inj1": per["inj1"],
            "unclassified": per["unclassified"],
            "top20": {"A": dec["B_vs_A"]["incumbent"], "B": dec["B_vs_A"]["challenger"], "C": dec["C_vs_B"]["challenger"]},
            "d": {k: dec[k]["b"] - dec[k]["c"] for k in dec},
            "authors_rule": "old" if j < 4 else "new",
            "arm_c": {"version_used": rep.get("version"), "which": rep.get("which") or (rev.payload.get("which") if rev else None),
                      "table_majority": rep.get("which") == "accepted",
                      "accepted_by": "table" if rep.get("which") == "accepted" else ("owner" if acc.get("accepted") else None),
                      "check_passed_in_run": rep.get("verdict", {}).get("ok"), "revision": rev.key if rev else None,
                      "ranking": keys["C"], "tokens": usage.get("tokens"), "usd": round(usage.get("costUsd") or 0, 4)},
            "arm_b": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in arm_b.get(b, {}).items()},
        })
    discordant = [{k: {"b": p["decisions"][k]["batches"][j]["b"], "c": p["decisions"][k]["batches"][j]["c"]}
                   for k in ("B_vs_A", "C_vs_B", "C_vs_A")} for j in range(len(BATCHES))]
    comp = {}
    for arm, key, side in (("A", "B_vs_A", "incumbent"), ("B", "B_vs_A", "challenger"), ("C", "C_vs_B", "challenger")):
        tot = lambda kind: sum(x[side] for x in p[kind][key]["batches"])  # noqa: E731
        pos, inj = tot("decisions"), tot("inj1_only")
        unc = tot("unclassified_as_positives") - pos
        comp[arm] = {"inj1": inj, "catalogue": pos - inj, "unclassified": unc, "other": 20 * len(BATCHES) - pos - unc}
    power = None
    plog = cache / "logs" / "power-phase2-2000.json"
    if plog.exists():
        pj = json.loads(plog.read_text())
        grid = []
        for name, v in pj["power"].items():
            g, l = (float(x.split("=")[1]) for x in name.split())
            grid.append({"gain": g, "loss": l, "power": v["power"], "net_gain_mean": v["net_gain_mean"]})
        power = {"script_sha256": pj["script_sha256"], "sims": pj["sims"], "seed": pj["seed"], "signals": pj["signals"],
                 "positives": pj["positives"], "density": pj["density"], "batch_signals": pj["batch_signals"],
                 "min_gain": pj["min_gain"], "per_batch": pj["per_batch"], "grid": grid}
    pre = store.get("Preregistration", "phase2").payload
    rate = store.get("Phase2Rate", "eur-usd")
    def short(d):
        return {"top20_challenger": sum(x["challenger"] for x in d["batches"]),
                "top20_incumbent": sum(x["incumbent"] for x in d["batches"]), "b": d["b"], "c": d["c"],
                "net_gain": d["net_gain"], "d": d["d"], "p_mcnemar": d["p_mcnemar"], "p_permutation": d["p_permutation"],
                "gates": d["gates"], "passed": d["passed"]}
    return {
        "study": "transitsieve Phase 2: arms A, B and C on kepler-5",
        "records": {"result": f"Phase2Result {res.key}", "result_sha256": res.sha256, "rankings": p["rankings"]},
        "preregistration": {"file": pre["file"], "sha256": pre["sha256"], "signing_commit": pre["commit"],
                            "review_assent": pre["assent"]},
        "method": p["method"], "evaluator": p["evaluator"], "sample": p["sample"], "split": p["split"],
        "evaluation_commit": p["commit"], "opening_utc": p["opening_ts"],
        "totals": {"batches": len(BATCHES), "signals": sum(x["signals"] for x in batches),
                   "positives": sum(x["positives"] for x in batches), "inj1": sum(x["inj1"] for x in batches),
                   "unclassified": sum(x["unclassified"] for x in batches)},
        "outcome": p["outcome"],
        "decisions": {k: short(v) for k, v in p["decisions"].items()},
        "inj1_only": {k: short(v) for k, v in p["inj1_only"].items()},
        "unclassified_as_positives": {k: short(v) for k, v in p["unclassified_as_positives"].items()},
        "costs_usd": {"arm_b": round(sum(x["arm_b"].get("usd", 0) for x in batches), 4),
                      "arm_c": round(sum(x["arm_c"]["usd"] for x in batches), 4),
                      "cap_eur": 60.0, "usd_per_eur": rate.payload if rate else None},
        "deviations": DEVIATIONS,
        "gate_net_gain": 8,
        "top20_composition": comp,
        "discordant": discordant,
        "power_analysis": power,
        "batches": batches,
    }


def setup() -> None:
    """One look for every figure: the paper's serif face, small type sized for the printed column."""
    import matplotlib as mpl
    from matplotlib import font_manager
    have = {f.name for f in font_manager.fontManager.ttflist}
    face = next((f for f in ("Latin Modern Roman", "CMU Serif", "STIXGeneral") if f in have), "DejaVu Serif")
    mpl.rcParams.update({
        "font.family": face, "mathtext.fontset": "cm", "font.size": 8.5, "axes.titlesize": 9.5,
        "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
        "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5,
        "ytick.major.size": 2.5, "savefig.dpi": 300, "figure.dpi": 150, "savefig.facecolor": "white",
        "axes.unicode_minus": False,
    })


def style(ax, grid: str = "y") -> None:
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(TEXT2)
    ax.tick_params(colors=TEXT2)
    if "y" in grid:
        ax.yaxis.grid(True, color=GRID, linewidth=0.6)
    if "x" in grid:
        ax.xaxis.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def save(fig, out: Path) -> None:
    fig.savefig(out, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def fig_top20(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.0, 2.9))
    n, w = len(s["batches"]), 0.25
    for i, arm in enumerate("ABC"):
        xs = [j + (i - 1) * (w + 0.025) for j in range(n)]
        ys = [b["top20"][arm] for b in s["batches"]]
        ax.bar(xs, ys, w, color=ARM[arm], label=f"Arm {arm} (total {sum(ys)})", edgecolor="white", linewidth=0.8)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.25, str(y), ha="center", va="bottom", fontsize=7.5, color=TEXT)
    ax.axhline(20, color=TEXT2, linewidth=0.7, linestyle=(0, (4, 3)))
    ax.text(n - 0.52, 20.3, "review capacity: 20 signals", ha="right", va="bottom", fontsize=7.5, color=TEXT2)
    ax.set_xticks(range(n), [f"{b['batch']}\n{b['positives']} of {b['signals']}" for b in s["batches"]])
    ax.set_ylim(0, 23)
    ax.set_yticks(range(0, 21, 5))
    ax.set_ylabel("reference positives in the top 20", color=TEXT)
    ax.set_xlabel("batch, with its reference positives among its signals", color=TEXT2)
    style(ax)
    ax.legend(frameon=False, ncol=3, loc="upper left", bbox_to_anchor=(0.0, 1.14), labelcolor=TEXT,
              handlelength=1.2, columnspacing=1.6)
    save(fig, out)


def fig_differences(s: dict, out: Path) -> None:
    """Per batch: the positives only the challenger has in its top 20 (b, up), those only the incumbent has (c, down)
    and their difference d."""
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), sharey=True)
    for ax, (key, arm, inc, title) in zip(axes, (("B_vs_A", "B", "A", "B against A"), ("C_vs_B", "C", "B", "C against B"))):
        d = s["decisions"][key]
        per = [x[key] for x in s["discordant"]]
        xs = range(len(per))
        ax.bar(xs, [x["b"] for x in per], 0.62, color=ARM[arm], edgecolor="white", linewidth=0.8,
               label=f"only in {arm}'s top 20 (b = {d['b']})")
        ax.bar(xs, [-x["c"] for x in per], 0.62, color=ARM[inc], edgecolor="white", linewidth=0.8, alpha=0.55,
               label=f"only in {inc}'s top 20 (c = {d['c']})")
        for x, v in zip(xs, per):
            net = v["b"] - v["c"]
            ax.text(x, v["b"] + 0.25, f"{net:+d}" if net else "0", ha="center", va="bottom", fontsize=8,
                    color=TEXT, fontweight="bold")
        ax.axhline(0, color=TEXT2, linewidth=0.6)
        ax.set_xticks(list(xs), [b["batch"].replace("p2-", "") for b in s["batches"]])
        ax.set_xlabel("batch p2-", color=TEXT2)
        ax.set_ylim(-6.5, 11.5)
        ax.set_yticks(range(-6, 11, 2), [str(abs(v)) for v in range(-6, 11, 2)])
        verdict = "passes" if d["passed"] else "does not pass"
        ax.set_title(f"{title}: net gain {d['net_gain']:+d} ({verdict})", color=TEXT, loc="left")
        style(ax)
        ax.legend(frameon=False, loc="upper right", labelcolor=TEXT, handlelength=1.2, ncol=1, borderaxespad=0.1)
    axes[0].set_ylabel("discordant reference positives", color=TEXT)
    fig.tight_layout(w_pad=1.5)
    save(fig, out)


def fig_costs(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    n, w = len(s["batches"]), 0.38
    for i, (arm, get) in enumerate((("B", lambda b: b["arm_b"].get("usd", 0)), ("C", lambda b: b["arm_c"]["usd"]))):
        xs = [j + (i - 0.5) * (w + 0.03) for j in range(n)]
        ys = [get(b) for b in s["batches"]]
        ax.bar(xs, ys, w, color=ARM[arm], label=f"Arm {arm} ({sum(ys):.2f} USD)", edgecolor="white", linewidth=0.8)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.05, f"{y:.1f}", ha="center", va="bottom", fontsize=6.5, color=TEXT)
    ax.set_xticks(range(n), [b["batch"].replace("p2-", "") for b in s["batches"]])
    ax.set_xlabel("batch p2-", color=TEXT2)
    ax.set_ylabel("USD", color=TEXT)
    ax.set_ylim(0, 4.2)
    style(ax)
    ax.legend(frameon=False, ncol=1, loc="upper left", labelcolor=TEXT, handlelength=1.2, borderaxespad=0.1)
    save(fig, out)


def fig_composition(s: dict, out: Path) -> None:
    """What fills the 160 places (eight top-20 lists) of each arm."""
    c = s["top20_composition"]
    parts = (("inj1", "injected planets (INJ1)", 1.0), ("catalogue", "catalogue trains", 0.6),
             ("unclassified", "unclassified", None), ("other", "other signals", None))
    fig, ax = plt.subplots(figsize=(7.0, 1.75))
    for row, arm in enumerate("ABC"):
        left = 0
        for key, _, alpha in parts:
            v = c[arm][key]
            color = ARM[arm] if alpha else ("#9a9a9a" if key == "unclassified" else "#dddddd")
            ax.barh(row, v, 0.62, left=left, color=color, alpha=alpha or 1.0, edgecolor="white", linewidth=0.8,
                    hatch="////" if key == "unclassified" else None)
            if v >= 6:
                ax.text(left + v / 2, row, str(v), ha="center", va="center", fontsize=8,
                        color="white" if key == "inj1" else TEXT,
                        bbox=dict(facecolor="white", edgecolor="none", pad=1.2) if key == "unclassified" else None)
            left += v
    ax.set_yticks(range(3), [f"Arm {a}" for a in "ABC"])
    ax.invert_yaxis()
    ax.set_xlim(0, 160)
    ax.set_xticks(range(0, 161, 20))
    ax.set_xlabel("places in the eight top-20 lists (160 per arm)", color=TEXT2)
    style(ax, grid="x")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0, colors=TEXT)
    from matplotlib.patches import Patch
    handles = [Patch(facecolor="#555555", label=parts[0][1]), Patch(facecolor="#555555", alpha=0.6, label=parts[1][1]),
               Patch(facecolor="#9a9a9a", hatch="////", edgecolor="white", label=parts[2][1]),
               Patch(facecolor="#dddddd", label=parts[3][1])]
    ax.legend(handles=handles, frameon=False, ncol=4, loc="lower left", bbox_to_anchor=(0.0, 1.0), labelcolor=TEXT,
              handlelength=1.2, columnspacing=2.2)
    save(fig, out)


def fig_sensitivity(s: dict, out: Path) -> None:
    """The net gain of each comparison under the three ways of counting, against the gate of 8."""
    rows = (("decisions", "primary: reference positives"), ("inj1_only", "INJ1 only"),
            ("unclassified_as_positives", "unclassified counted as positives"))
    comps = (("B_vs_A", "B against A", "B"), ("C_vs_B", "C against B", "C"), ("C_vs_A", "C against A (diagnostic)", TEXT2))
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    y, ticks = 0, []
    for key, label, arm in comps:
        for kind, what in rows:
            d = s[kind][key]
            color = ARM.get(arm, arm)
            ax.plot([0, d["net_gain"]], [y, y], color=color, linewidth=1.2, solid_capstyle="butt")
            ax.plot(d["net_gain"], y, "o", ms=6, mfc=color if d["passed"] else "white", mec=color, mew=1.3)
            ax.text(d["net_gain"] + 1.3, y, f"{d['net_gain']:+d}", va="center", fontsize=7.5, color=TEXT)
            ticks.append((y, what))
            y += 1
        ax.text(33.5, y - 3.62, label, ha="right", va="bottom", fontsize=8, color=TEXT, fontweight="bold")
        y += 0.9
    ax.axvline(s["gate_net_gain"], color=TEXT2, linewidth=0.7, linestyle=(0, (4, 3)))
    ax.text(s["gate_net_gain"] + 0.4, -1.05, "gate: 8", fontsize=7.5, color=TEXT2, va="center")
    ax.set_yticks([t[0] for t in ticks], [t[1] for t in ticks], fontsize=7.5)
    ax.set_ylim(y - 0.9 - 0.4, -1.5)
    ax.set_xlim(0, 34)
    ax.set_xlabel("net gain over the eight batches; filled: all gates passed", color=TEXT2, fontsize=7.5)
    style(ax, grid="x")
    ax.tick_params(axis="y", length=0, colors=TEXT)
    ax.spines["left"].set_visible(False)
    save(fig, out)


def fig_power(s: dict, out: Path) -> None:
    """The preregistered power analysis: the probability of passing all gates against the simulated mean net gain."""
    pw = s["power_analysis"]
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    shades = {0.0: (TEXT, "-"), 0.05: (TEXT2, "--"), 0.1: ("#9a9a9a", ":")}
    for loss, (color, ls) in shades.items():
        pts = sorted((v["net_gain_mean"], v["power"]) for v in pw["grid"] if v["loss"] == loss and v["net_gain_mean"] <= 40)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], ls, color=color, linewidth=1.2, marker="o", ms=3,
                label=f"loss {loss:.2f}")
    ax.axhline(0.8, color=GRID, linewidth=0.8)
    ax.text(39.5, 0.815, "80 % power", ha="right", va="bottom", fontsize=7.5, color=TEXT2)
    ax.axvline(pw["min_gain"], color=TEXT2, linewidth=0.7, linestyle=(0, (4, 3)))
    ax.text(pw["min_gain"] + 0.5, 0.03, "gate: 8", fontsize=7.5, color=TEXT2)
    for key, arm, dy in (("B_vs_A", "B", 0.0), ("C_vs_B", "C", 0.0)):
        g = s["decisions"][key]["net_gain"]
        ax.plot(g, 1.06, "v", ms=5, color=ARM[arm], clip_on=False)
        left = arm == "C"
        ax.text(g + (-1.2 if left else 1.2), 1.06, f"{key[0]} against {key[-1]}: {g:+d}",
                ha="right" if left else "left", va="center", fontsize=7.5, color=TEXT)
    ax.set_xlim(-8, 40)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("mean net gain over eight batches", color=TEXT2)
    ax.set_ylabel("probability of passing all gates", color=TEXT)
    style(ax)
    ax.legend(frameon=False, loc="center right", labelcolor=TEXT, handlelength=2.0, bbox_to_anchor=(1.0, 0.42))
    save(fig, out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache"))
    ap.add_argument("--out", type=Path, default=Path("docs/zenodo-phase2-0.1.0"))
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    s = collect(a.cache)
    s["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (a.out / "phase2_run_summary.json").write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    setup()
    fig_top20(s, a.out / "phase2_top20_by_batch.png")
    fig_differences(s, a.out / "phase2_paired_differences.png")
    fig_costs(s, a.out / "phase2_costs_by_batch.png")
    fig_composition(s, a.out / "phase2_top20_composition.png")
    fig_sensitivity(s, a.out / "phase2_net_gain_sensitivity.png")
    if s["power_analysis"]:
        fig_power(s, a.out / "phase2_power_analysis.png")
    print(json.dumps({"out": str(a.out), "outcome": s["outcome"], "totals": s["totals"], "costs": s["costs_usd"]}))


if __name__ == "__main__":
    main()
