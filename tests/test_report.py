"""The operator's page (`transitsieve report`): flags, the page's sections, and the refusal of the sealed splits."""

from pathlib import Path

import pytest

from transitsieve.report import page


def sig(**kw):
    base = {"period": 10.0, "odd_even_sigma": 0.5, "secondary_sigma": 0.2, "depth_ppm": 500.0, "events": 20}
    return base | kw


def test_a_clean_signal_has_no_flag():
    assert page.flags_of(sig(), []) == []


def test_flags_name_the_usual_explanations():
    f = page.flags_of(sig(odd_even_sigma=-4.2, secondary_sigma=5.0, depth_ppm=45_000, events=2), [])
    assert f == ["odd/even differ 4.2σ", "secondary 5.0σ", "deep (4.5 %)", "2 transits"]
    assert page.flags_of(sig(secondary_sigma=-6.0), []) == []  # a brightening is no secondary eclipse
    assert page.flags_of(sig(depth_ppm=-3.0), []) == ["no depth"]


def test_harmonics_of_another_signal():
    assert page.flags_of(sig(), [(2, {"period": 20.05})]) == ["period ratio 2 to signal 2"]
    assert page.flags_of(sig(), [(2, {"period": 5.0})]) == ["period ratio 2 to signal 2"]
    assert page.flags_of(sig(), [(3, {"period": 15.0})]) == ["period ratio 1.5 to signal 3"]
    assert page.flags_of(sig(), [(2, {"period": 10.02})]) == ["same period as signal 2"]
    assert page.flags_of(sig(), [(2, {"period": 13.7})]) == []


def curve(kic, signals, trains):
    return {"kic": kic, "signals": signals, "trains": trains, "span_days": 1400.0}


def entry(n, match=None, flags=(), sde=12.0):
    return {"n": n, "period": 3.5, "duration_hours": 3.0, "depth_ppm": 400.0, "depth_err_ppm": 20.0, "sde": sde,
            "snr": 12.0, "events": 300, "pass": n, "odd_even_sigma": 0.1, "secondary_sigma": 0.1,
            "centroid_sigma": 1.0, "flags": list(flags), "match": match, "picture": f"x-{n}.webp"}


def test_the_page_merges_the_splits_into_folding_sections():
    koi = {"train": "koi K00001.01 confirmed", "period": 3.5, "match": "strict", "signal": 1, "offset_hours": 0.2,
           "kepler_name": "Kepler-1 b", "depth_ppm": 410.0, "same_as": ""}
    lost = {"train": "koi K00001.02 candidate", "period": 70.0, "match": None, "signal": None, "offset_hours": None,
            "kepler_name": None, "depth_ppm": 90.0, "same_as": ""}
    curves = [curve(111, [entry(1, koi), entry(2, flags=["secondary 4.0σ"]), entry(3, sde=30.0)], [koi, lost]),
              curve(222, [entry(1, sde=9.8)], [])]
    meta = {"method": "kepler-5", "sha": "a" * 64, "sample": "phase1", "split": "threshold", "evaluator": "e" * 12,
            "curves_done": 2, "curves_total": 3, "built": "now", "evaluation": None,
            "controls": {"controls": 150, "with_a_signal": 73, "signals": 120}}
    dev = meta | {"split": "development", "curves_done": 1, "curves_total": 9, "controls": None}
    html = page.render_page([(curves, meta), ([curve(333, [entry(1, sde=20.0)], [])], dev)])
    assert "<summary>Signals without a catalogue entry (4, 3 without a flag)</summary>" in html
    assert "<details open><summary>Signals without" in html
    assert "<details><summary>Known objects found (1)</summary>" in html
    assert "<details><summary>Known objects missed (1)</summary>" in html
    assert "73 / 150 (49%), 120 signals" in html and "not evaluated yet" in html
    assert "<b>2 / 3</b>" in html and "<b>1 / 9</b>" in html
    assert "Kepler-1 b" in html and "K00001.02" in html
    # one table for both splits, unflagged first by SDE: 111/3 (30), 333/1 (20, development), 222/1 (9.8), flagged last
    rows = html.split("Signals without a catalogue entry (4")[1].split("Known objects found")[0]
    assert rows.index("x-3-thumb") < rows.index("KIC 333") < rows.index("KIC 222") < rows.index("x-2-thumb")
    assert "<td>development</td>" in rows


@pytest.mark.parametrize("split", ["sealed", "reserve"])
def test_the_sealed_splits_are_refused(split, tmp_path: Path):
    with pytest.raises(SystemExit, match="opened once, by the evaluator"):
        page.cmd_report(tmp_path, Path("config/method-kepler-5.toml"), 1, sample_key="phase1", splits=(split,))
