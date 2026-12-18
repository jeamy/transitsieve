"""The figures and the compact run summary of the Phase 2 Zenodo bundle, from the records alone.

    uv run python scripts/zenodo-phase2.py [--cache cache] [--out docs/zenodo-phase2-0.1.0]

Reads the record store `cache/records` only, never the sealed ledger (`Phase2Result`, `Ranking`, `ArmBCall`, the batches' `JournalStep`s, `BatchRevision`,
`Preregistration`, `Phase2Rate`) and writes aggregates only: no star, pseudonym or signal leaves it. Written:

- `phase2_run_summary.json`: every number the paper's tables and figures use, with the records they come from;
- `phase2_top20_by_batch.png`: reference positives in each arm's top 20, by batch;
- `phase2_paired_differences.png`: the per-batch differences d = b - c of B against A and of C against B;
- `phase2_costs_by_batch.png`: what arms B and C cost, by batch.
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
        "batches": batches,
    }


def style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(TEXT2)
    ax.tick_params(colors=TEXT2, labelsize=8)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig_top20(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.2, 3.2), dpi=200)
    n, w = len(s["batches"]), 0.26
    for i, arm in enumerate("ABC"):
        xs = [j + (i - 1) * (w + 0.02) for j in range(n)]
        ys = [b["top20"][arm] for b in s["batches"]]
        bars = ax.bar(xs, ys, w, color=ARM[arm], label=f"Arm {arm} ({sum(ys)})", edgecolor="white", linewidth=1)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.15, str(y), ha="center", va="bottom", fontsize=6.5, color=TEXT)
    ax.scatter(range(n), [b["positives"] for b in s["batches"]], marker="_", s=260, color=TEXT2, linewidths=1.6,
               label="positives in the batch", zorder=3)
    ax.set_xticks(range(n), [b["batch"] for b in s["batches"]])
    ax.set_ylabel("reference positives", color=TEXT, fontsize=8)
    ax.set_title("Reference positives in each arm's top 20, by batch", color=TEXT, fontsize=9, loc="left")
    style(ax)
    ax.legend(frameon=False, fontsize=7, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.12), labelcolor=TEXT)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def fig_differences(s: dict, out: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), dpi=200, sharey=True)
    for ax, (key, arm, title) in zip(axes, (("B_vs_A", "B", "B against A"), ("C_vs_B", "C", "C against B"))):
        d = s["decisions"][key]
        ys = d["d"]
        ax.bar(range(len(ys)), ys, 0.6, color=ARM[arm], edgecolor="white", linewidth=1)
        for x, y in enumerate(ys):
            ax.text(x, y + (0.12 if y >= 0 else -0.12), f"{y:+d}" if y else "0", ha="center",
                    va="bottom" if y >= 0 else "top", fontsize=7, color=TEXT)
        ax.axhline(0, color=TEXT2, linewidth=0.8)
        ax.set_xticks(range(len(ys)), [b["batch"] for b in s["batches"]], fontsize=7)
        verdict = "passes" if d["passed"] else "does not pass"
        ax.set_title(f"{title}: net {d['net_gain']:+d}, McNemar p={d['p_mcnemar']:.4f},\n"
                     f"permutation p={d['p_permutation']:.4f}; {verdict}", color=TEXT, fontsize=8, loc="left")
        style(ax)
    axes[0].set_ylabel("d = b − c (positives)", color=TEXT, fontsize=8)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def fig_costs(s: dict, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.2, 2.8), dpi=200)
    n, w = len(s["batches"]), 0.36
    for i, (arm, get) in enumerate((("B", lambda b: b["arm_b"].get("usd", 0)), ("C", lambda b: b["arm_c"]["usd"]))):
        xs = [j + (i - 0.5) * (w + 0.02) for j in range(n)]
        ys = [get(b) for b in s["batches"]]
        ax.bar(xs, ys, w, color=ARM[arm], label=f"Arm {arm} ({sum(ys):.2f} USD)", edgecolor="white", linewidth=1)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.04, f"{y:.2f}", ha="center", va="bottom", fontsize=6.5, color=TEXT)
    ax.set_xticks(range(n), [b["batch"] for b in s["batches"]])
    ax.set_ylabel("USD", color=TEXT, fontsize=8)
    ax.set_title("Cost of the model arms, by batch", color=TEXT, fontsize=9, loc="left")
    style(ax)
    ax.legend(frameon=False, fontsize=7, ncol=2, loc="upper left", labelcolor=TEXT)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", type=Path, default=Path("cache"))
    ap.add_argument("--out", type=Path, default=Path("docs/zenodo-phase2-0.1.0"))
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    s = collect(a.cache)
    s["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (a.out / "phase2_run_summary.json").write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    fig_top20(s, a.out / "phase2_top20_by_batch.png")
    fig_differences(s, a.out / "phase2_paired_differences.png")
    fig_costs(s, a.out / "phase2_costs_by_batch.png")
    print(json.dumps({"out": str(a.out), "outcome": s["outcome"], "totals": s["totals"], "costs": s["costs_usd"]}))


if __name__ == "__main__":
    main()
