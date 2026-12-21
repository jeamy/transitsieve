"""The TESS field sample (archive/tess_field.py): the CVZ cap, the strata pools, the draw and the public record."""

import json

import pytest

from transitsieve.archive import tess_field as tf

CFG = {"name": "t", "master_seed": 12345, "stars": 40, "sectors": [1, 13], "min_sectors": 3, "max_sectors": 6,
       "fractions": {"inj": 0.3, "confirmed": 0.05, "eb": 0.1, "field": 0.3, "toi": 0.05, "inv": 0.05, "scr": 0.05,
                     "reserve": 0.1},
       "split": {"development": 1.0}}
FULL = {"Teff": 5600.0, "logg": 4.4, "rad": 1.0, "mass": 1.0}


def test_the_cap_keeps_the_first_sectors_of_stars_with_enough():
    got = tf.capped_sectors({1: {13, 1, 5, 2, 9, 3, 7, 4}, 2: {4, 6}, 3: {8, 2, 11}}, 3, 6)
    assert got == {1: (1, 2, 3, 4, 5, 7), 3: (2, 8, 11)}


def test_a_host_needs_its_tic_values_inside_claret_grid():
    assert tf.host_ok(FULL)
    assert not tf.host_ok(None)
    assert not tf.host_ok(FULL | {"mass": None})
    assert not tf.host_ok(FULL | {"logg": 2.0})  # a giant below the grid
    assert not tf.host_ok(FULL | {"Teff": 13000.0})


def _pools(n_free=80):
    sectors = {t: tuple(range(1, 4 + t % 3)) for t in range(1, 200)}  # 3 to 5 sectors
    sectors = {t: s for t, s in sectors.items() if len(s) >= 3}
    toi = ([{"tid": str(t), "tfopwg_disp": "CP"} for t in (3, 4)] + [{"tid": "4", "tfopwg_disp": "PC"}]
           + [{"tid": str(t), "tfopwg_disp": "PC"} for t in (5, 6, 7)] + [{"tid": "8", "tfopwg_disp": "FP"}])
    eb = {9, 10, 11, 12, 3}
    known = {3, 4, 5, 6, 7, 8}
    excluded = known | eb | {13}
    tic_rows = {t: FULL for t in sectors if t % 2}  # every even star lacks TIC values
    return tf.pools(sectors, toi, eb, known, excluded, tic_rows)


def test_the_pools_follow_the_catalogues():
    p = _pools()
    assert p.members["confirmed"] == [3, 4]
    assert p.members["toi"] == [5, 6, 7]  # 4 has a CP as well, 8 is a false positive
    assert p.members["eb"] == [9, 10, 11, 12]  # 3 is a confirmed host
    assert not set(p.members["field"]) & {3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
    assert all(t % 2 for t in p.members["inj"])
    assert all(len(p.sectors[t]) >= 4 for t in p.members["scr"])


def test_a_short_pool_stops_the_draw_unless_it_may_take_all():
    p = _pools()
    with pytest.raises(ValueError, match="confirmed"):
        tf.draw(CFG | {"stars": 100}, p)
    cfg = CFG | {"stars": 100, "take_all_if_short": ["confirmed", "toi", "eb"]}
    drawn, short = tf.draw(cfg, p)
    assert short == {"confirmed": 4, "toi": 3, "eb": 7}
    assert len({s.tic for s in drawn}) == len(drawn)  # no star twice


def test_the_draw_is_fixed_by_the_seed_and_the_record_holds_no_label():
    cfg = CFG | {"take_all_if_short": ["confirmed", "toi", "eb"]}
    a, _ = tf.draw(cfg, _pools())
    b, _ = tf.draw(cfg, _pools())
    assert a == b
    c, _ = tf.draw(cfg | {"master_seed": 999}, _pools())
    assert {s.tic for s in c} != {s.tic for s in a}
    assert {s.task for s in a if s.stratum == "inj"} == {"inj"}  # one curve per star: the injected copy only
    assert {s.split for s in a} <= {"development", "reserve"}
    rec = tf.sample_record(cfg, "sha", a, {})
    assert "stratum" not in json.dumps(rec["stars"])
    assert all(set(s) == {"tic", "sectors", "tasks"} for s in rec["stars"])  # the rules are public, labels are not
    assert {t for s in rec["stars"] for t in s["tasks"]} <= {"tess", "inj", "inv", "scr"}


def test_inj_max_radius_limits_only_the_injection_hosts():
    from transitsieve.archive.tess_field import host_ok, pools

    small = {"Teff": 3500, "logg": 4.9, "rad": 0.4, "mass": 0.4}
    sun = {"Teff": 5800, "logg": 4.4, "rad": 1.0, "mass": 1.0}
    assert host_ok(sun) and host_ok(small)
    assert host_ok(small, 0.7) and not host_ok(sun, 0.7)
    sectors = {1: (1, 2, 3), 2: (1, 2, 3)}
    p = pools(sectors, [], set(), set(), set(), {1: small, 2: sun}, inj_max_radius=0.7)
    assert p.members["inj"] == [1] and p.members["field"] == [1, 2]


def test_the_evaluation_field_names_its_last_sector_withheld_and_does_not_search_it():
    s = tf.Star(7, "field", (14, 15, 17, 20))
    assert tf.searched(s, False) == {"tic": 7, "sectors": [14, 15, 17, 20]}
    assert tf.searched(s, True) == {"tic": 7, "sectors": [14, 15, 17], "withheld": [20]}
    sectors = {1: (14, 15, 16, 17), 2: (14, 15, 16, 17, 18)}
    assert tf.pools(sectors, [], set(), set(), set(), {}).members["scr"] == [1, 2]
    assert tf.pools(sectors, [], set(), set(), set(), {}, withheld=1).members["scr"] == [2]  # four searched sectors


def test_the_evaluation_field_is_drawn_only_after_the_preregistration_pins_its_configuration(tmp_path):
    # review of 2026-12-21: `fetch tess-field` itself refuses the evaluation field before the record
    from transitsieve.records import RecordStore

    store = RecordStore(tmp_path / "records")
    cfg, sha = {"name": "tess/eval", "withhold_last": True}, "ab" * 32
    with pytest.raises(SystemExit, match="--preregistration"):
        tf.preregistered(store, cfg, sha, None)
    pre = tmp_path / "pre.md"
    pre.write_text(f"the field `{sha}`\n")
    with pytest.raises(SystemExit, match="not recorded"):
        tf.preregistered(store, cfg, sha, pre)
    store.put("Preregistration", "phase3", {"sha256": "00" * 32})
    with pytest.raises(SystemExit, match="not the recorded"):
        tf.preregistered(store, cfg, sha, pre)
    other = RecordStore(tmp_path / "records2")
    import hashlib
    other.put("Preregistration", "phase3", {"sha256": hashlib.sha256(pre.read_bytes()).hexdigest()})
    tf.preregistered(other, cfg, sha, pre)
    with pytest.raises(SystemExit, match="does not name"):
        tf.preregistered(other, cfg, "cd" * 32, pre)
    tf.preregistered(store, {"name": "tess/dev-pilot"}, sha, None)  # a development sample is not held to it


def test_a_withheld_sector_never_reaches_the_searched_files(tmp_path):
    # the withheld-sector test keys its files under tess/withheld/, which the reader of a star's files never takes
    from transitsieve.analysis.read import PRODUCT, files_of
    from transitsieve.records import RecordStore

    store = RecordStore(tmp_path / "records")
    item = {"product": PRODUCT["tess"], "path": "x", "sha256": "0" * 64}
    store.put("ManifestItem", "tess/lc/7/s14.fits", item | {"path": "lc/7/s14.fits"})
    store.put("ManifestItem", "tess/withheld/7/s20.fits", item | {"path": "withheld/7/s20.fits"})
    assert [f["key"] for f in files_of(store, 7, "tess")] == ["tess/lc/7/s14.fits"]
