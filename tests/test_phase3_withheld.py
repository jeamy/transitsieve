from transitsieve.phase3 import withheld as w


def test_an_event_counts_when_half_its_cadences_are_there():
    d, cad = 2 / 24, 2 / 1440  # a 2 h transit, 60 two-minute cadences
    assert w.covered_events([{"cadences": 30}, {"cadences": 29}, {"cadences": 60}], d, cad) == 2


def test_the_four_outcomes():
    assert w.outcome(0, 1000, 900, 50, None) == "insufficient coverage"
    assert w.outcome(2, 100, 90, 50, None) == "insufficient coverage"  # one sector cannot show 100 ppm at 3 sigma
    assert w.outcome(2, 1000, 900, 50, 1.0) == "reproduced on target"
    assert w.outcome(2, 1000, 900, 50, 5.0) == "plausible neighbouring source"
    assert w.outcome(2, 1000, 60, 50, None) == "covered but missing dip"
    assert w.outcome(2, 1000, -200, 50, None) == "covered but missing dip"


def test_the_shortlist_is_the_union_of_both_arms_first_twenty():
    a = [f"A{i}" for i in range(30)]
    b = [f"A{i}" for i in range(10)] + [f"B{i}" for i in range(20)]
    s = w.shortlist({"A": a, "B": b})
    assert len(s) == 30 and s["A0"] == {"A", "B"} and s["A15"] == {"A"} and s["B0"] == {"B"}


def test_the_whole_run_on_synthetic_stars(tmp_path, monkeypatch):
    """Opening, fetch, the injection put into the withheld file, the measurement, sealed rows and public counts: an
    injected star with a deep transit comes back on target, a flat one is covered without a dip, and a star whose
    withheld sector is not to be had has insufficient coverage."""
    import contextlib
    import json
    from pathlib import Path
    from types import SimpleNamespace

    import numpy as np

    from test_tess import _sector_fits
    from transitsieve.archive import fetch, tess
    from transitsieve.controls.inject import Injection
    from transitsieve.records import RecordStore
    from transitsieve.records.sealed import SealedLedger

    cache = tmp_path / "cache"
    (cache / "catalogs").mkdir(parents=True)
    (cache / "catalogs" / "tic-x.json").write_text(json.dumps({"data": [{"ID": t, "rad": 1.0, "mass": 1.0}
                                                                         for t in (11, 12, 13)]}))
    store, sealed = RecordStore(cache / "records"), SealedLedger(cache / "sealed")
    store.put("Sample", "tess/x", {"rules": {"sectors": [14, 16]},
                                   "stars": [{"tic": t, "sectors": [14, 15], "withheld": [16]} for t in (11, 12, 13)]})
    inj = Injection(period=3.0, t0=1740.0, ror=0.1, b=0.0, a_rs=9.0, cadence_days=2 / 1440)
    sealed.put("Injection", "tess/x/11/inj", {"record": inj.as_record()})
    order = []
    for tic, variant in ((11, "inj"), (12, "tess"), (13, "tess")):
        sealed.put("Pseudonym", f"b1/P{tic}", {"kic": tic, "variant": variant})
        store.put("Signal", f"tess/tess-0/{tic}/{variant}/1", {
            "period": 3.0, "t0": 1740.0, "duration_hours": inj.duration_days() * 24, "sde": 20.0, "pass": 1,
            "depth_ppm": 10000.0})
        order.append(f"P{tic}-1")
    for arm in ("A", "B"):
        store.put("Ranking", f"{arm}/tess-0/b1/t", {"order": order})

    def get(self, key, url, rel, **kw):
        p = cache / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        tic = int(key.split("/")[2])
        p.write_bytes(_sector_fits(tic, 16, 1765.0, np.random.default_rng(tic)))  # the same bytes on a repeat
        return SimpleNamespace(state="fetched", path=p)

    monkeypatch.setattr(fetch, "client", lambda: contextlib.nullcontext())
    monkeypatch.setattr(fetch.Fetcher, "fetch", get)
    monkeypatch.setattr(tess, "fetch_scripts", lambda f, sectors: [])
    monkeypatch.setattr(tess, "plan", lambda scripts, tics: [tess.Item(f"tess/lc/{t}/f", "u", f"lc/{t}/f.fits", t, 16)
                                                             for t in (11, 12)])
    out = w.run(cache, Path("config/method-tess-0.toml"), "tess/x", ["b1"], "t")
    assert out["counts"] == {f"{arm}/{v}": 1 for arm in "AB" for v in (
        "inj/reproduced on target", "tess/covered but missing dip", "tess/insufficient coverage")}
    row = sealed.get("WithheldRow", "tess/x/tess-0/b1/P11-1").payload
    assert row["covered"] >= 7 and 7000 < row["depth_ppm"] < 13000
    assert "11" not in json.dumps(out["counts"]) and sealed.get("WithheldOpening", "tess/x/tess-0") is not None
    assert w.run(cache, Path("config/method-tess-0.toml"), "tess/x", ["b1"], "t") == out  # a repeat writes the same
