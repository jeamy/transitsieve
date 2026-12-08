"""The Phase 1 sample and its split by star (`archive/phase1.py`): sizes, INJ1 cells, the physical cut, one curve a
star, the split inside each cell, and what the public record leaves out."""

import json

import pytest

from transitsieve.analysis.run import tasks_of
from transitsieve.archive import phase1
from transitsieve.records import RecordStore

FULL = "0" + "1" * 17

CFG = {"master_seed": 11, "stars": 400, "name": "phase1-test",
       "fractions": {"inj1": 0.25, "confirmed": 0.05, "inj2": 0.05, "inj3": 0.10, "field": 0.30, "inv": 0.075,
                     "scr": 0.075, "reserve": 0.10},
       "split": {"development": 0.6, "threshold": 0.2, "sealed": 0.2},
       "inj1": {"mes_bins": [0.0, 7.1, 10.0, 20.0], "mes_weights": [0.15, 0.15, 0.5, 0.2],
                "period_bins": [0.5, 10.0, 30.0, 100.0]}}


def tables(short_cell: int = 3):
    stellar, koi, inj1, inj2, inj3, eb = [], [], [], [], [], []
    for k in range(10_000, 14_000):
        stellar.append({"kepid": k, "st_quarters": FULL})
    k = 10_000
    for mes in (3.0, 8.0, 15.0, 30.0):
        for period in (5.0, 20.0, 60.0):
            n = short_cell if (mes, period) == (30.0, 5.0) else 60
            for _ in range(n):
                inj1.append({"KIC_ID": k, "i_period": period, "N_Transit": 10.0, "EB_injection": 0,
                             "Offset_from_source": 0, "Expected_MES": mes, "i_dur": 6.0, "i_dor": 20.0, "i_ror": 0.02})
                k += 1
    unphysical = list(range(k, k + 40))  # inside their star, or too long: never drawn
    for j, kk in enumerate(unphysical):
        inj1.append({"KIC_ID": kk, "i_period": 20.0, "N_Transit": 10.0, "EB_injection": 0, "Offset_from_source": 0,
                     "Expected_MES": 15.0, "i_dur": 6.0 if j % 2 else 40.0, "i_dor": 0.7 if j % 2 else 20.0,
                     "i_ror": 0.02})
    k += 40
    for _ in range(60):
        inj2.append({"KIC_ID": k, "i_period": 7.0, "N_Transit": 4.0, "EB_injection": 0, "Offset_from_source": 1,
                     "i_dur": 5.0, "i_dor": 10.0, "i_ror": 0.03})
        k += 1
    for _ in range(80):
        for e in (1.0, 2.0):  # INJ3: two rows a star
            inj3.append({"KIC_ID": k, "i_period": 3.0, "i_epoch": e, "N_Transit": 9.0, "EB_injection": 1,
                         "Offset_from_source": 0, "i_dur": 4.0, "i_dor": 8.0, "i_ror": 0.05})
        k += 1
    for _ in range(60):
        koi.append({"kepid": k, "koi_disposition": "CONFIRMED", "koi_period": 9.0, "koi_model_snr": 25.0})
        k += 1
    for _ in range(20):
        eb.append({"KIC": k, "period": 2.0})
        k += 1
    return dict(koi=koi, stellar=stellar, inj1=inj1, inj2=inj2, inj3=inj3, eb=eb), set(unphysical)


def draw(cfg=CFG, exclude=frozenset(), **kw):
    rows, bad = tables(**kw)
    return phase1.draw(cfg, exclude=set(exclude), scramble_order=lambda kic: f"scr{kic % 3 + 1}", **rows), rows, bad


def test_cell_targets_give_a_short_cells_shortfall_evenly_to_the_others():
    assert phase1.cell_targets(90, [100, 100, 100]) == [30, 30, 30]
    assert phase1.cell_targets(90, [10, 100, 100]) == [10, 40, 40]
    assert phase1.cell_targets(91, [10, 100, 100]) == [10, 41, 40]
    with pytest.raises(ValueError):
        phase1.cell_targets(50, [10, 10, 10])


def test_the_sample_has_its_sizes_and_is_drawn_by_its_seed():
    a, rows, bad = draw()
    b, _, _ = draw()
    assert [(s.kic, s.stratum, s.split, s.task) for s in a] == [(s.kic, s.stratum, s.split, s.task) for s in b]
    c, _, _ = draw(CFG | {"master_seed": 12})
    assert [s.kic for s in c] != [s.kic for s in a]
    assert len(a) == len({s.kic for s in a}) == 400
    sizes = {}
    for s in a:
        sizes[s.stratum] = sizes.get(s.stratum, 0) + 1
    assert sizes == phase1.stratum_sizes(400, CFG["fractions"])
    assert sizes == {"inj1": 111, "confirmed": 22, "inj2": 22, "inj3": 45, "field": 134, "inv": 33, "scr": 33}
    assert not {s.kic for s in a if s.stratum == "inj1"} & bad  # the physical cut holds at the draw
    koi_or_eb = {r["kepid"] for r in rows["koi"]} | {r["KIC"] for r in rows["eb"]}
    assert all(s.kic not in koi_or_eb for s in a if s.stratum in ("field", "inv", "scr"))


def test_inj1_follows_the_mes_weights_and_fills_a_short_period_cell_from_its_neighbours():
    a, _, _ = draw()
    cells = {}
    for s in a:
        if s.stratum == "inj1":
            cells[s.cell] = cells.get(s.cell, 0) + 1
    per_mes = {}
    for cell, n in cells.items():
        per_mes[cell.split(" p ")[0]] = per_mes.get(cell.split(" p ")[0], 0) + n
    assert per_mes == dict(zip(["mes 0-7.1", "mes 7.1-10", "mes 10-20", "mes 20-inf"],
                               phase1.largest_remainder(111, CFG["inj1"]["mes_weights"])))
    assert cells["mes 20-inf p 0.5-10"] == 3  # all it has; its shortfall went to the other two
    assert cells["mes 20-inf p 10-30"] + cells["mes 20-inf p 30-100"] == per_mes["mes 20-inf"] - 3
    assert abs(cells["mes 20-inf p 10-30"] - cells["mes 20-inf p 30-100"]) <= 1


def test_one_curve_a_star_and_the_split_inside_each_cell():
    a, _, _ = draw()
    for s in a:
        if s.stratum.startswith("inj"):
            assert s.products == [s.stratum] and s.task == s.stratum  # no DR25 curve of an injection host
        else:
            assert s.products == ["dr25-llc"]
            assert s.task == {"inv": "inv", "scr": f"scr{s.kic % 3 + 1}"}.get(s.stratum, "dr25")
    by_cell = {}
    for s in a:
        by_cell.setdefault((s.stratum, s.cell), []).append(s.split)
    for members in by_cell.values():
        n = len(members)
        res = round(n * 0.1)
        assert members.count("reserve") == res
        want = phase1.largest_remainder(n - res, [0.6, 0.2, 0.2])
        assert [members.count(x) for x in phase1.SPLITS] == want


def test_excluded_stars_are_never_drawn():
    a, _, _ = draw()
    some = {s.kic for s in a[:50]}
    b, _, _ = draw(exclude=some)
    assert not some & {s.kic for s in b}


def test_the_public_record_names_no_stratum_and_no_split_and_analysis_runs_each_stars_one_task(tmp_path):
    a, _, _ = draw()
    record = phase1.sample_record(CFG, "c" * 64, a, "phase1-test")
    text = json.dumps(record["stars"])
    assert set(record["stars"][0]) == {"kic", "products", "tasks"}
    for word in ("confirmed", "field", "reserve", "sealed", "threshold", "development", "stratum", "mes"):
        assert word not in text
    store = RecordStore(tmp_path / "records")
    store.put("Sample", "phase1-test", record)
    tasks = tasks_of(store, None, False, "phase1-test")
    assert sorted(tasks) == sorted((s.kic, s.task) for s in a)
    controls = tasks_of(store, None, True, "phase1-test")
    assert sorted(controls) == sorted((s.kic, s.task) for s in a if s.stratum in ("inv", "scr"))
