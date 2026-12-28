"""`transitsieve <command>`: one command per stage of the pipeline.

So far `env`, `fetch` (T1), `analyse` (T2), `controls` (T3), `dossiers` (T5), `evaluate` (T6), `report` (the operator's
page), `rank-a` and `rank-b` (T7), `forum sign-in` and `batch run|status|replay` (T8), `phase2 rate|budget|evaluate` (T9); `replay` comes with its milestone
(implementation plan T1 to T8).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .env import environment


def _env(_: argparse.Namespace) -> int:
    json.dump(environment(), sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


def _fetch(a: argparse.Namespace) -> int:
    from .archive import run  # astropy and httpx load only for the archive commands

    a.cache.mkdir(parents=True, exist_ok=True)
    if a.stage == "catalogs":
        return run.cmd_catalogs(a.cache, a.scripts)
    if a.stage == "sample":
        return run.cmd_sample(a.cache, a.config)
    if a.stage == "lc":
        return run.cmd_lc(a.cache, a.max_gb, a.max_files, a.sample)
    if a.stage == "tess-smoke":  # Phase 3, P3.2: its own cache root, every key under tess/ (archive/tess.py)
        from .archive import tess
        return tess.cmd_smoke(a.cache, a.config)
    if a.stage == "tess-inject-fixture":  # Phase 3, P3.4: TOI-free hosts for the injection fixture
        from .archive import tess
        return tess.cmd_inject_fixture(a.cache, a.config)
    if a.stage == "tess-field":  # Phase 3, P3.7: a field sample drawn by strata, then its capped sectors fetched
        from .archive import tess_field
        return tess_field.cmd_field(a.cache, a.config, a.max_gb, a.draw_only, a.preregistration)
    if a.stage == "tess-natural":  # Phase 5: a random draw without enrichment, then its searched sectors fetched
        from .archive import tess_natural
        return tess_natural.cmd_natural(a.cache, a.config, a.max_gb, a.draw_only, a.preregistration)
    if a.stage == "tess-catalogs":  # Phase 3, P3.2: ExoMiner++ v1.0.0 and the TESS EB catalogue (decision 5)
        from .archive import tess
        return tess.cmd_catalogs(a.cache, a.config)
    return run.cmd_verify(a.cache)


def _split_members(cache: Path, sample_key: str, split: str) -> set[int]:
    """The stars of one split, read here in the CLI: the analysis may not import the sealed ledger (T4, T6), so it
    gets only the star numbers, and nothing public records which split they came from."""
    from .records.sealed import SealedLedger

    out = {int(r.key.rsplit("/", 1)[1]) for r in SealedLedger(cache / "sealed").records("SplitAssignment")
           if r.key.startswith(sample_key + "/") and r.payload["split"] == split}
    if not out:
        raise SystemExit(f"no star of {sample_key} in the split {split}")
    return out


def _analyse(a: argparse.Namespace) -> int:
    from .analysis import run

    only = {int(k) for k in a.stars.split(",")} if a.stars else None
    if a.split:
        members = _split_members(a.cache, a.sample, a.split)
        only = members if only is None else only & members
    return run.cmd_analyse(a.cache, a.method, a.workers, only, replay=a.replay, controls=a.controls,
                           sample_key=a.sample, backend=a.backend, traces=a.traces)


def _inject(a: argparse.Namespace) -> int:
    from .controls import tess_inject

    if a.check:
        return tess_inject.cmd_inject_check(a.cache, a.check, a.sample)
    only = _split_members(a.cache, a.sample, a.split) if a.split else None
    return tess_inject.cmd_inject(a.cache, a.config, a.sample, only)


def _controls(a: argparse.Namespace) -> int:
    from .controls import run

    only = _split_members(a.cache, a.sample, a.split) if a.split else None
    return run.cmd_controls(a.cache, a.config, sample_key=a.sample, only=only)


def _has_splits(cache: Path, sample_key: str) -> bool:
    from .records.sealed import SealedLedger

    return any(r.key.startswith(sample_key + "/") for r in SealedLedger(cache / "sealed").records("SplitAssignment"))


def _dossiers(a: argparse.Namespace) -> int:
    from .blinding import run

    only = {int(k) for k in a.stars.split(",")} if a.stars else None
    if a.phase2:  # a drawn Phase 2 batch: its stars from the sealed ledger, its pseudonyms keyed by its name
        from .phase2.draw import batch_stars
        if a.stars or a.split:
            raise SystemExit("--phase2 takes the batch's own stars: no --stars, no --split")
        return run.cmd_dossiers(a.cache, a.method, a.config, a.workers, batch_stars(a.cache, a.phase2),
                                batch=a.phase2, sample_key=a.sample)
    if a.split:
        members = _split_members(a.cache, a.sample, a.split)
        only = members if only is None else only & members
    elif _has_splits(a.cache, a.sample):
        # dossiers carry SDE and SNR under the pseudonyms (PoolScore): a split sample is rendered one split at a time
        raise SystemExit(f"{a.sample} is split: name the split (--split development or threshold)")
    return run.cmd_dossiers(a.cache, a.method, a.config, a.workers, only, batch=a.batch, sample_key=a.sample)


def _evaluate(a: argparse.Namespace) -> int:
    from .phase5.run import SAMPLE as PHASE5

    if a.sample == PHASE5:  # its labels open only on frozen rankings (phase5/run.py open_and_decide)
        print(f"{PHASE5} is evaluated by `phase5 decide` alone", file=sys.stderr)
        return 2
    from .analysis.run import load_method
    from .evaluate import run

    if load_method(a.method)[0].get("mission") == "TESS":  # the TESS evaluator; the Kepler one stays as preregistered
        from .evaluate_tess import run as tess_run

        return tess_run.cmd_evaluate(a.cache, a.method, a.workers, sample_key=a.sample, split=a.split,
                                     open_=a.open, preregistration=a.preregistration)
    return run.cmd_evaluate(a.cache, a.method, a.workers, sample_key=a.sample, open_=a.open,
                            preregistration=a.preregistration, split=a.split)


def _report(a: argparse.Namespace) -> int:
    from .report import page

    return page.cmd_report(a.cache, a.method, a.workers, sample_key=a.sample,
                           splits=tuple(a.split or page.OPEN_SPLITS), out=a.out,
                           pictures=not a.no_pictures)


def _rank_a(a: argparse.Namespace) -> int:
    from .arms import a as arm_a

    return arm_a.cmd_rank_a(a.cache, a.method, a.batch, a.template)


def _rank_a_plus(a: argparse.Namespace) -> int:
    from .arms import a_plus

    return a_plus.cmd_rank_a_plus(a.cache, a.method, a.batch, a.template, a.config)


def _rank_b(a: argparse.Namespace) -> int:
    from .arms import b as arm_b

    return arm_b.cmd_rank_b(a.cache, a.config, a.secrets, estimate_only=a.estimate, batch=a.batch)


def _phase3(a: argparse.Namespace) -> int:
    """P3.8: draw the development batches once, or render one batch's dossiers; prints counts only, no star."""
    from .phase3 import dev_batches

    if a.action == "dev-draw":
        print(json.dumps(dev_batches.run(a.cache)))
        return 0
    if a.action == "dev-dossiers":
        if not a.batch:
            print("phase3 dev-dossiers needs --batch", file=sys.stderr)
            return 2
        return dev_batches.dossiers(a.cache, a.batch, a.workers)
    from .phase3 import eval_batches, withheld

    if a.method is None:
        print(f"phase3 {a.action} needs --method", file=sys.stderr)
        return 2
    if a.action in ("eval-draw", "eval-replace"):
        if a.preregistration is None:
            print(f"phase3 {a.action} needs --preregistration", file=sys.stderr)
            return 2
        f = eval_batches.run if a.action == "eval-draw" else eval_batches.run_replacement
        print(json.dumps(f(a.cache, a.method, a.preregistration)))
        return 0
    if a.action == "eval-dossiers":
        if not a.batch:
            print("phase3 eval-dossiers needs --batch", file=sys.stderr)
            return 2
        return eval_batches.dossiers(a.cache, a.method, a.batch, a.workers)
    from .analysis.run import load_method

    name = load_method(a.method)[0]["name"]
    if a.action == "decide":
        from .phase3 import decide

        if not a.evaluator:
            print("phase3 decide needs --evaluator (the digest the preregistration fixes)", file=sys.stderr)
            return 2
        print(json.dumps(decide.run(a.cache, name, a.evaluator, a.template, a.replaced)))
        return 0
    batches = a.batches.split(",") if a.batches else eval_batches.names(name)
    if a.action == "gaia":
        from .phase3 import gaia

        print(json.dumps(gaia.run(a.cache, a.method, eval_batches.SAMPLE, batches, a.template)))
        return 0
    print(json.dumps(withheld.run(a.cache, a.method, eval_batches.SAMPLE, batches, a.template)))
    return 0


def _phase5(a: argparse.Namespace) -> int:
    """Phase 5: the rehearsal on open stars (phase5/dev.py) and the evaluation (phase5/run.py); counts only, no star."""
    from .phase5 import dev, run, withheld

    if a.action in ("draw", "decide") and a.preregistration is None:
        print(f"phase5 {a.action} needs --preregistration", file=sys.stderr)
        return 2
    if a.action == "draw":
        print(json.dumps(run.draw_batches(a.cache, a.preregistration)))
        return 0
    if a.action == "dossiers":
        if not a.batch:
            print("phase5 dossiers needs --batch", file=sys.stderr)
            return 2
        return run.dossiers(a.cache, a.batch, a.workers)
    if a.action == "decide":
        print(json.dumps(run.open_and_decide(a.cache, a.preregistration, a.workers), indent=1))
        return 0
    if a.action == "withheld":
        from .records import RecordStore

        print(json.dumps(withheld.run(a.cache, run.METHOD_FILE, run.SAMPLE, run.names(RecordStore(a.cache / "records")),
                                      run.TEMPLATE)))
        return 0

    if a.action == "dev-dossiers":
        if a.batch not in dev.SOURCES:
            print(f"phase5 dev-dossiers needs --batch, one of {', '.join(dev.SOURCES)}", file=sys.stderr)
            return 2
        return dev.dossiers(a.cache, a.batch, a.workers)
    print(json.dumps(dev.draw(a.cache) if a.action == "dev-draw" else dev.report(a.cache), indent=1))
    return 0


def _phase4(a: argparse.Namespace) -> int:
    """P4.4: the sealed shortlist against Gaia DR4 (phase4/run.py); prints counts only, no star."""
    from .phase4 import run as p4

    print(json.dumps(p4.run(a.cache, a.method, a.preregistration, a.evaluator)))
    return 0


def _phase2(a: argparse.Namespace) -> int:
    """T9: the comparison's cap over arms B and C (phase2/budget.py); prints sums by batch, no star."""
    from .phase2 import budget
    from .records import RecordStore

    if a.action == "evaluate":  # the eight batches against the sealed labels (phase2/evaluate.py); aggregates only
        from .phase2.evaluate import cmd_evaluate
        return cmd_evaluate(a.cache)
    store = RecordStore(a.cache / "records")
    if a.action == "rate":
        if a.usd_per_eur is None or not a.date:
            print("phase2 rate needs --usd-per-eur and --date", file=sys.stderr)
            return 2
        print(json.dumps({"rate": budget.set_rate(store, a.usd_per_eur, a.date)}))
        return 0
    s = budget.spent(store)
    try:
        cap = budget.cap_usd(store)
    except budget.BudgetStop:
        cap = None
    print(json.dumps({"cap_eur": budget.CAP_EUR, "cap_usd": cap, "spent_usd": round(s.total, 4),
                      "arm_b": {k: round(v, 4) for k, v in s.arm_b.items()},
                      "arm_c": {k: round(v, 4) for k, v in s.arm_c.items()}}))
    return 0


SCOPES = {"forum": ["forum:read", "forum:write", "forum:run"], "files": ["files:read", "files:write"]}


def _sign_in(a: argparse.Namespace) -> int:
    from .forum import oauth

    oauth.sign_in(a.label, a.endpoint, a.scopes.split() if a.scopes else SCOPES[a.label], secrets_path=a.secrets)
    print(json.dumps({"signed_in": a.label, "secrets": str(a.secrets)}))
    return 0


def _batch(a: argparse.Namespace) -> int:
    from .batch.run import Batch, BatchConfig, BatchStop
    from .forum.mcp import McpClient
    from .forum.oauth import OAuthTokens

    cfg = BatchConfig.load(a.config)
    if a.action == "replay":  # from the cache alone, no connection
        from .batch.run import replay
        print(json.dumps(replay(a.cache, cfg.batch)))
        return 0
    forum_t, files_t = (OAuthTokens(x, secrets_path=a.secrets) for x in ("forum", "files"))
    b = Batch(cfg, a.cache, McpClient(forum_t.endpoint, forum_t), McpClient(files_t.endpoint, files_t))
    if a.action == "status":
        print(json.dumps(b.status()))
        return 0
    if a.action == "revise":  # Phase 2 deviation 2: a batch closed on the earlier rule, checked again
        try:
            print(json.dumps(b.revise(a.rule)))
        except BatchStop as e:
            print(json.dumps({"batch": cfg.batch, "stopped": str(e)}))
            return 2
        return 0

    try:
        print(json.dumps(b.run()))
    except BatchStop as e:
        print(json.dumps({"batch": cfg.batch, "stopped": str(e), **b.status()}))
        return 2
    return 0


def _spaces(args) -> int:
    """T11: the learning and the evaluator Space of a cache (records/space_import.py)."""
    from . import limits
    import signal

    from .records import space_import as si

    # a TERM ends the command through its `with` blocks: the throttle resumes the server and the bridge it may have
    # stopped, and both are stopped; killed otherwise, a server left stopped by SIGSTOP would hold its store's lock
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    limits.pin()
    out: dict = {}
    for role in si.iter_roles(args.space):
        lay = si.layout(args.cache, role, args.root)
        if args.action == "provision":
            from .records.spaces import provision
            out[role] = provision(lay.store, max_space_mib=args.max_space_mib, max_doc_mib=args.max_doc_mib)
            continue
        if args.action == "recover" and role != "learning":
            continue
        with si.Open(lay, max_space_mib=args.max_space_mib, max_doc_mib=args.max_doc_mib) as recs:
            if args.action == "import":
                done = si.import_all(args.cache, role, recs, log=lambda m: print(m, file=sys.stderr, flush=True))
                out[role] = {"imported": done}
            elif args.action == "verify":
                out[role] = {"verified": si.verify_all(args.cache, role, recs)}
            else:
                out[role] = si.recover(recs)
    print(json.dumps(out))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="transitsieve", description="A calibrated exoplanet transit search.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("env", help="print the pinned environment as JSON (it goes into every manifest)").set_defaults(run=_env)
    fetch = commands.add_parser("fetch", help="the archive worker: catalogues, the 40-star sample, light curves")
    stages = fetch.add_subparsers(dest="stage", required=True)
    for name, text in (("catalogs", "the target lists (and with --scripts the INJ wget scripts, 763 MB)"),
                       ("sample", "draw the 40-star sample from the cached catalogues"),
                       ("lc", "the sample's light curves, at most 4 at a time"),
                       ("verify", "every cached file against its manifest record"),
                       ("tess-smoke", "Phase 3: catalogues, sector scripts and light curves of the TESS smoke systems"),
                       ("tess-inject-fixture", "Phase 3: TOI-free hosts and their light curves for the injection fixture"),
                       ("tess-catalogs", "Phase 3: ExoMiner++ v1.0.0 and the TESS EB catalogue, pinned"),
                       ("tess-field", "Phase 3: draw a field sample by strata and fetch its capped sectors"),
                       ("tess-natural", "Phase 5: draw stars without enrichment and fetch their searched sectors")):
        p = stages.add_parser(name, help=text)
        p.add_argument("--cache", type=Path, default=Path("cache-tess" if name.startswith("tess-") else "cache"),
                       help="the persistent cache (default ./cache, ./cache-tess for the tess stages)")
        if name.startswith("tess-"):
            p.add_argument("--config", type=Path, default=Path(f"config/{name}.toml"))
        if name in ("tess-field", "tess-natural"):
            p.add_argument("--max-gb", type=float, default=None, help="stop admitting files past this many GB")
            p.add_argument("--draw-only", action="store_true", help="draw and record the sample, fetch no light curve")
            p.add_argument("--preregistration", type=Path, default=None,
                           help="the recorded preregistration of Phase 3 or 5 (needed for an evaluation field)")
        if name == "catalogs":
            p.add_argument("--scripts", action="store_true")
        if name == "sample":
            p.add_argument("--config", type=Path, default=Path("config/sample-40.toml"))
        if name == "lc":
            p.add_argument("--sample", default="sample-40", help="the sample key (default sample-40)")
            p.add_argument("--max-gb", type=float)
            p.add_argument("--max-files", type=int)
    fetch.set_defaults(run=_fetch)
    an = commands.add_parser("analyse", help="the analysis worker: cuts, detrending, the BLS sieve, measurements")
    an.add_argument("--cache", type=Path, default=Path("cache"))
    an.add_argument("--method", type=Path, default=Path("config/method-kepler-1.toml"))
    an.add_argument("--backend", choices=("cpu", "cuda"), default="cpu", help="BLS backend (CUDA uses one worker)")
    an.add_argument("--workers", type=int, help="default and ceiling: half the cores (limits.py)")
    an.add_argument("--replay", action="store_true", help="analyse finished tasks again (the replay check)")
    an.add_argument("--traces", action="store_true", help="save or replay compact sieve traces across thresholds")
    an.add_argument("--controls", action="store_true", help="the T3 controls (inverted, scrambled) instead of the stars")
    an.add_argument("--stars", help="comma-separated KIC numbers (default: the whole sample)")
    an.add_argument("--sample", default="sample-40", help="the sample key (default sample-40)")
    an.add_argument("--split", choices=("development", "threshold", "sealed", "reserve"),
                    help="only the stars of one split of the sample (Phase 1)")
    an.set_defaults(run=_analyse)
    co = commands.add_parser("controls", help="list the inverted and scrambled controls of the sample's stars")
    co.add_argument("--cache", type=Path, default=Path("cache"))
    co.add_argument("--config", type=Path, default=Path("config/sample-40.toml"))
    co.add_argument("--sample", default="sample-40", help="the sample key (default sample-40)")
    co.add_argument("--split", choices=("development", "threshold", "sealed", "reserve"),
                    help="only the stars of one split of the sample (Phase 1)")
    co.set_defaults(run=_controls)
    ij = commands.add_parser("inject", help="Phase 3: blind flux-level injections into a TESS sample's hosts")
    ij.add_argument("--cache", type=Path, default=Path("cache-tess"))
    ij.add_argument("--config", type=Path, default=Path("config/tess-inject.toml"))
    ij.add_argument("--sample", required=True, help="the sample key, e.g. tess/inject-fixture")
    ij.add_argument("--split", choices=("development", "threshold", "sealed"),
                    help="only the hosts of this split (a field's reserve is not fetched)")
    ij.add_argument("--check", type=Path, metavar="METHOD",
                    help="no injection: the fixture's recovery by this method file, counts and categories only")
    ij.set_defaults(run=_inject)
    do = commands.add_parser("dossiers", help="a pseudonymous dossier and plot sheet for every signal of a method")
    do.add_argument("--cache", type=Path, default=Path("cache"))
    do.add_argument("--method", type=Path, required=True)
    do.add_argument("--config", type=Path, default=Path("config/sample-40.toml"), help="the file with the master seed")
    do.add_argument("--workers", type=int, help="default and ceiling: half the cores (limits.py)")
    do.add_argument("--stars", help="comma-separated KIC numbers (default: the whole sample)")
    do.add_argument("--batch", default="sample-40", help="the batch the pseudonyms belong to (default sample-40)")
    do.add_argument("--sample", default="sample-40", help="the sample key (default sample-40)")
    do.add_argument("--split", choices=("development", "threshold"),
                    help="only the stars of one split (a split sample needs it; the sealed split only by --phase2)")
    do.add_argument("--phase2", help="the stars of a drawn Phase 2 batch (p2-1 to p2-8, p2-r1), the batch's name as "
                                     "--batch; with --sample phase1 --config config/sample-phase1.toml")
    do.set_defaults(run=_dossiers)

    ev = commands.add_parser("evaluate", help="strict recovery, eligibility and losses by stage of a method version")
    ev.add_argument("--cache", type=Path, default=Path("cache"))
    ev.add_argument("--method", type=Path, required=True)
    ev.add_argument("--workers", type=int, help="default and ceiling: half the cores (limits.py)")
    ev.add_argument("--sample", default="sample-40", help="the sample key (default sample-40)")
    ev.add_argument("--split", choices=("development", "threshold", "sealed", "reserve"),
                    help="only the stars of one split (Phase 1); threshold needs no review assent, sealed and reserve do")
    ev.add_argument("--open", action="store_true", help="evaluate stars of the sealed group (needs review assent)")
    ev.add_argument("--preregistration", type=Path, help="the preregistration file whose SHA-256 is recorded")
    ev.set_defaults(run=_evaluate)
    rp = commands.add_parser("report", help="the operator's HTML page of a method's signals on real light curves, "
                                            "with a WebP plot sheet each (development and threshold only)")
    rp.add_argument("--cache", type=Path, default=Path("cache"))
    rp.add_argument("--method", type=Path, required=True)
    rp.add_argument("--workers", type=int, help="default and ceiling: half the cores (limits.py)")
    rp.add_argument("--sample", default="phase1", help="the sample key (default phase1)")
    rp.add_argument("--split", choices=("development", "threshold"), action="append",
                    help="a split to show; repeat for both (default: development and threshold)")
    rp.add_argument("--out", type=Path, help="default <cache>/report/<method>/<sample>")
    rp.add_argument("--no-pictures", action="store_true", help="the page without the plot sheets")
    rp.set_defaults(run=_report)
    ra = commands.add_parser("rank-a", help="arm A: rank a dossier set by SDE, then SNR, then pseudonym (T7)")
    ra.add_argument("--cache", type=Path, default=Path("cache"))
    ra.add_argument("--method", required=True, help="the method's name, e.g. kepler-5")
    ra.add_argument("--batch", required=True, help="the batch the pseudonyms belong to")
    ra.add_argument("--template", required=True, help="the dossier template, its first 12 hex digits")
    ra.set_defaults(run=_rank_a)
    rp = commands.add_parser("rank-a-plus", help="arm A+: arm A's order with diagnostically suspicious signals last")
    rp.add_argument("--cache", type=Path, default=Path("cache"))
    rp.add_argument("--method", required=True, help="the method's name, e.g. tess-4")
    rp.add_argument("--batch", required=True, help="the batch the pseudonyms belong to")
    rp.add_argument("--template", required=True, help="the dossier template, its first 12 hex digits")
    rp.add_argument("--config", type=Path, required=True, help="the rule file of arm A+")
    rp.set_defaults(run=_rank_a_plus)
    rb = commands.add_parser("rank-b", help="arm B: one model ranks a dossier set in seeded groups with two anchors, "
                                            "then merges the top, through FORUM's model process (T7; paid calls)")
    rb.add_argument("--cache", type=Path, default=Path("cache"))
    rb.add_argument("--config", type=Path, required=True, help="the run file of arm B (config/arm-b-*.toml)")
    rb.add_argument("--secrets", type=Path, default=Path("config/secrets.toml"),
                    help="the secret file of `forum sign-in` (arm B calls its model through FORUM)")
    rb.add_argument("--batch", help="the batch of a run file that serves every batch (config/arm-b-p2.toml), e.g. p2-1")
    rb.add_argument("--estimate", action="store_true", help="only the worst case of the run's cost, no call")
    rb.set_defaults(run=_rank_b)
    fo = commands.add_parser("forum", help="the MCP connection to FORUM and FILES (T8)")
    fo_cmd = fo.add_subparsers(dest="action", required=True)
    si = fo_cmd.add_parser("sign-in", help="sign in once in the browser; the refresh token goes to the secret file")
    si.add_argument("label", choices=("forum", "files"))
    si.add_argument("--endpoint", required=True, help="the MCP endpoint, e.g. https://codeforum.eibrain.org/api/mcp")
    si.add_argument("--scopes", help="space-separated (default: read, write and, for FORUM, run)")
    si.add_argument("--secrets", type=Path, default=Path("config/secrets.toml"))
    si.set_defaults(run=_sign_in)
    ba = commands.add_parser("batch", help="one batch of arm C in its FORUM room (T8)")
    ba.add_argument("action", choices=("run", "status", "replay", "revise"),
                    help="run (or resume) the batch, show its open step, rebuild its ranking from what it froze, or "
                         "check a batch closed before Phase 2's deviation 2 again on its newest version")
    ba.add_argument("--config", type=Path, required=True, help="the batch file (BatchConfig as TOML)")
    ba.add_argument("--rule", choices=("dev2", "dev4"), default="dev2",
                    help="for revise: the Phase 2 deviation to check the batch again under (default dev2)")
    ba.add_argument("--cache", type=Path, default=Path("cache"))
    ba.add_argument("--secrets", type=Path, default=Path("config/secrets.toml"))
    ba.set_defaults(run=_batch)
    p2 = commands.add_parser("phase2", help="the comparison's cap over arms B and C, and its evaluation (T9)")
    p2.add_argument("action", choices=("rate", "budget", "evaluate"),
                    help="freeze the EUR-USD rate once (the ECB reference rate of the day batch 1 starts), show "
                         "what the comparison has spent and committed, or evaluate the eight frozen batches against "
                         "the sealed labels (once; aggregates only)")
    p2.add_argument("--usd-per-eur", type=float, help="the ECB reference rate, USD per EUR")
    p2.add_argument("--date", help="the rate's date, YYYY-MM-DD")
    p2.add_argument("--cache", type=Path, default=Path("cache"))
    p2.set_defaults(run=_phase2)
    p3 = commands.add_parser("phase3", help="the TESS development batches of the arms (P3.8)")
    p3.add_argument("action", choices=("dev-draw", "dev-dossiers", "eval-draw", "eval-replace", "eval-dossiers",
                                       "withheld", "decide", "gaia"),
                    help="draw the eight development batches once, or render one's dossiers with tess-0; after the "
                         "preregistration: draw a frozen method's evaluation batches (or its one replacement "
                         "from the reserve), render one's dossiers, run the withheld-sector test on the frozen "
                         "rankings (sealed rows, public counts), decide B against A on them (aggregates only), or run the Gaia gate on their shortlist")
    p3.add_argument("--batch", help="for dev-dossiers (t3dev-1 to t3dev-8) and eval-dossiers (<method>-e1 on, -r1)")
    p3.add_argument("--method", type=Path, help="the frozen method file (evaluation steps)")
    p3.add_argument("--preregistration", type=Path, help="the Phase 3 preregistration file (eval-draw, eval-replace)")
    p3.add_argument("--batches", help="withheld, gaia: the evaluation batches, comma-separated (default all of the method's)")
    p3.add_argument("--template", default="b4421eecc379", help="withheld, decide: the dossier template of the rankings")
    p3.add_argument("--evaluator", help="decide: the evaluator digest the preregistration fixes")
    p3.add_argument("--replaced", help="decide: the evaluation batch replaced by <method>-r1, if any")
    p3.add_argument("--workers", type=int, help="default and ceiling: half the cores (limits.py)")
    p3.add_argument("--cache", type=Path, default=Path("cache-tess"))
    p3.set_defaults(run=_phase3)
    p4 = commands.add_parser("phase4", help="the frozen shortlist of the evaluation field against Gaia DR4 (P4.4); "
                                            "sealed rows, public counts; refused before the signed preregistration")
    p4.add_argument("--method", type=Path, required=True, help="the frozen method file")
    p4.add_argument("--preregistration", type=Path, required=True, help="the recorded Phase 4 preregistration file")
    p4.add_argument("--evaluator", default="55129b31bbb6", help="the evaluator digest of the labels joined at the end")
    p4.add_argument("--cache", type=Path, default=Path("cache-tess"))
    p4.set_defaults(run=_phase4)
    p5 = commands.add_parser("phase5", help="arm B against arm A+ on new TESS stars: rehearsal and evaluation")
    p5.add_argument("action", choices=("dev-draw", "dev-dossiers", "dev-report", "draw", "dossiers", "decide", "withheld"),
                    help="dev-*: the rehearsal on open stars; draw the batches; render one's dossiers; open the labels "
                         "on the frozen rankings and decide; the withheld sectors of the shortlists")
    p5.add_argument("--preregistration", type=Path, help="the recorded Phase 5 preregistration (draw, decide)")
    p5.add_argument("--batch", help="for dev-dossiers (p5dev-1, p5dev-2) and dossiers (p5-<n>)")
    p5.add_argument("--workers", type=int)
    p5.add_argument("--cache", type=Path, default=Path("cache-tess"))
    p5.set_defaults(run=_phase5)
    sp = commands.add_parser("spaces", help="the learning and the evaluator Space: import, verify, recover (T11)")
    sp.add_argument("action", choices=("provision", "import", "verify", "recover"),
                    help="raise a new store's limits (server stopped); import the JSON Lines records (repeatable); "
                         "check every key and digest after a fresh start; read the active method and its cases "
                         "from the learning Space alone")
    sp.add_argument("--space", choices=("learning", "evaluator", "both"), default="both")
    sp.add_argument("--cache", type=Path, default=Path("cache"))
    sp.add_argument("--root", type=Path, help="the stores' directory (default TRANSITSIEVE_SPACES, else cache/spaces)")
    sp.add_argument("--max-space-mib", type=int, default=512)
    sp.add_argument("--max-doc-mib", type=int, default=640)
    sp.set_defaults(run=_spaces)
    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    raise SystemExit(main())
