"""Dossiers, plot sheets, their checks and the band file (implementation plan T5), on the golden curve with its frozen
kepler-1 signals measured again (no BLS run), and on crafted bad dossiers and JPEGs."""

import io
import json

import numpy as np
import pytest
from PIL import Image

from test_analysis import FIX, METHOD, SUN, golden_series  # noqa: F401
from transitsieve.analysis import search
from transitsieve.analysis.measure import measure
from transitsieve.analysis.run import prepare_series
from transitsieve.blinding import pseudonyms
from transitsieve.dossier import band, checks, sheet, text


@pytest.fixture(scope="module")
def golden_dossiers():
    s, _ = golden_series()
    s, flat, trend, det, _, clipped = prepare_series(s, METHOD, SUN, None)
    expected = json.loads((FIX / "golden-expected-kepler-1.json").read_text())["signals"]
    cands = [search.Candidate(e["period"], e["t0"], e["duration_hours"] / 24, e["depth_ppm"] / 1e6, 0.0, e["sde"], i + 1)
             for i, e in enumerate(expected)]
    sigs = [measure(s, flat, c, [o for o in cands if o is not c], METHOD) for c in cands]
    cuts = {"kept": len(s.time), "cadences_read": len(s.time) + 45, "by_bit": {"1": 3, "8": 40}, "no_time_or_flux": 2,
            "clipped_upward": clipped,
            "detrend": det, "quarters_used": [7]}
    out = []
    for n, sig in enumerate(sigs, 1):
        pid = f"HVRTZ-{n}"
        mask = np.zeros(len(s.time), bool)
        for o in cands:
            if o is not cands[n - 1]:
                mask |= search.in_transit(s.time, o.period, o.t0, o.duration * (0.5 + METHOD["search"]["mask_buffer"]))
        x = sheet.SheetInput(pid, s.time, s.flux, trend, flat, s.flux_err, mask, sig["period"], sig["t0"],
                             sig["duration_hours"] / 24, sig["depth_ppm"], sig["odd_ppm"], sig["even_ppm"],
                             sig["secondary_ppm"])
        siblings = [(f"HVRTZ-{m}", o["period"] / sig["period"]) for m, o in enumerate(sigs, 1) if m != n]
        body = text.render(text.facts_of(pid, f"{pid}.jpg", sig, siblings=siblings, cuts=cuts,
                                         events=sheet.event_summary(sheet.events_of(x))))
        out.append((pid, sig, x, body))
    return out


def test_every_golden_dossier_passes_its_checks_and_names_no_time(golden_dossiers):
    for pid, sig, _, body in golden_dossiers:
        assert checks.dossier_problems(body) == [], pid
        assert body.startswith(f"# Signal {pid}\n")
        assert f"{sig['period']:.5g}" in body.replace(",", "")
        for t in [sig["t0"]] + [e["t"] for e in sig["single_events"]]:
            assert f"{t:.1f}" not in body and f"{int(t)}" not in body, "an absolute time reached the dossier"


def test_a_golden_sheet_passes_its_checks_and_renders_the_same_bytes_twice(golden_dossiers):
    _, _, x, _ = golden_dossiers[1]
    a, qa = sheet.render(x)
    b, qb = sheet.render(x)
    assert a == b and qa == qb
    assert checks.jpeg_problems(a) == []
    assert len(a) <= sheet.MAX_BYTES
    img = Image.open(io.BytesIO(a))
    assert img.size == (sheet.WIDTH, sheet.HEIGHT) and not img.info.get("exif") and not img.info.get("icc_profile")


def test_single_transits_keep_the_parity_of_the_odd_and_even_panels(golden_dossiers):
    _, _, x, _ = golden_dossiers[0]
    ev = sheet.events_of(x)
    epochs = np.round((x.time - x.t0) / x.period).astype(np.int64)
    inside = np.abs(((x.time - x.t0 + 0.5 * x.period) % x.period) - 0.5 * x.period) < 0.5 * x.duration
    seen = np.unique(epochs[inside & np.isfinite(x.flat) & ~x.mask])
    assert ev["number"][0] in (0, 1) and len(ev["number"]) == len(seen)
    assert np.array_equal(ev["number"] % 2, seen % 2)


BAD = [
    "Observed by Kepler", "KIC 7826620", "a KOI", "TIC 1234", "Gaia DR3", "mid-transit BKJD 131.5", "BJD_TDB",
    "in quarter 7", "Q7 only", "sector 14", "long cadence", "29.4 min", "PDCSAP flux", "SAP flux", "CROWDSAP 0.9",
    "an injected transit", "inverted light curve", "19h22m40.1s", "+44.5°", "RA 291", "1234567",
]


@pytest.mark.parametrize("bad", BAD)
def test_a_dossier_with_a_leak_is_refused(golden_dossiers, bad):
    _, _, _, body = golden_dossiers[0]
    assert checks.text_leaks(body + f"\n{bad}\n"), bad


def test_the_budget_refuses_long_dossiers_crlf_bom_and_characters_outside_the_bmp(golden_dossiers):
    _, _, _, body = golden_dossiers[0]
    assert checks.text_budget(body + "x\n" * 45)
    assert checks.text_budget(body + "y" * 2100)
    assert checks.text_budget(body.replace("\n", "\r\n"))
    assert checks.text_budget("﻿" + body)
    assert checks.text_budget(body + "\U0001F600\n")


def test_numbers_are_grouped_so_no_long_digit_run_appears():
    assert text.sig_digits(0.849906734, 5) == "0.84991"
    assert text.sig_digits(133.460999, 5) == "133.46"
    assert text.ppm(123456.7, 1234.4) == "123,457 ± 1,234 ppm"
    assert checks.text_leaks(text.ppm(123456.7)) == []
    assert text.sig_digits(0.000093, 2) == "< 0.001"  # MNDCV-1 under kepler-2: a centroid shift of 0.000093 arcsec
    assert text.sig_digits(0.093, 2) == "0.093"


def _jpeg(**kw) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", kw.pop("size", (sheet.WIDTH, sheet.HEIGHT)), "white").save(buf, "JPEG", **kw)
    return buf.getvalue()


def test_jpegs_with_metadata_another_size_or_progressive_coding_are_refused():
    assert checks.jpeg_problems(_jpeg(quality=80)) == []
    exif = Image.Exif()
    exif[0x010F] = "camera"
    assert any("APP1" in p for p in checks.jpeg_problems(_jpeg(exif=exif.tobytes())))
    assert any("APP2" in p for p in checks.jpeg_problems(_jpeg(icc_profile=b"\0" * 200)))
    assert any("comment" in p for p in checks.jpeg_problems(_jpeg(comment=b"made by a pipeline")))
    assert any("not 1568" in p for p in checks.jpeg_problems(_jpeg(size=(1600, 780))))
    assert any("baseline" in p for p in checks.jpeg_problems(_jpeg(progressive=True)))
    assert checks.jpeg_problems(b"GIF89a") == ["not a JPEG"]
    assert any("over" in p for p in checks.jpeg_problems(_jpeg() + b"\0" * sheet.MAX_BYTES))


def test_twenty_dossiers_make_a_band_in_their_order(golden_dossiers):
    _, _, _, body = golden_dossiers[0]
    ordered = []
    for k in range(20):
        pid = f"BCD{chr(70 + k)}G-1"
        ordered.append((pid, body.replace("HVRTZ-1", pid)))
    out = band.band(ordered)
    assert checks.band_problems(out) == []
    positions = [out.index(f"## Signal {p}\n") for p, _ in ordered]
    assert positions == sorted(positions)
    with pytest.raises(ValueError, match="twice"):
        band.band(ordered[:2] + ordered[:1])
    with pytest.raises(ValueError, match="not that signal"):
        band.band([("BCDFG-9", body)])


def test_the_band_limits_hold_and_refuse():
    assert any("over 45000" in p for p in checks.band_problems("x" * 46_000 + "\n"))
    assert any("lines, over 900" in p for p in checks.band_problems("x\n" * 901))
    assert any("300 lines" in p for p in checks.band_problems(("y" * 60 + "\n") * 300))
    assert checks.band_problems(("y" * 50 + "\n") * 300) == []


def test_the_template_digest_changes_with_a_template_file(tmp_path, monkeypatch):
    before = band.template_sha256()
    for name in band.TEMPLATE_FILES:
        (tmp_path / name).write_bytes((band.HERE / name).read_bytes())
    monkeypatch.setattr(band, "HERE", tmp_path)
    assert band.template_sha256() == before
    (tmp_path / "style.mplstyle").write_text((tmp_path / "style.mplstyle").read_text() + "\n# changed\n")
    assert band.template_sha256() != before


def test_pseudonyms_are_stable_unique_per_star_and_variant_and_carry_no_vowel_or_digit():
    curves = [(kic, v) for kic in (7826620, 8017049, 10286253) for v in ("dr25", "inj1")]
    a = pseudonyms.assign(7157039045051542680, "sample-40", curves)
    b = pseudonyms.assign(7157039045051542680, "sample-40", list(reversed(curves)))
    assert a == b
    ids = [v["pid"] for v in a.values()]
    assert len(set(ids)) == len(ids)
    assert a[(7826620, "dr25")]["pid"] != a[(7826620, "inj1")]["pid"]
    assert all(len(p) == 5 and set(p) <= set(pseudonyms.ALPHABET) for p in ids)
    assert not set("AEIOUQ0123456789") & set("".join(ids))
    other = pseudonyms.assign(7157039045051542680, "batch-2", curves)
    assert other[(7826620, "dr25")]["pid"] != a[(7826620, "dr25")]["pid"]


def test_a_clash_is_redrawn_from_a_stream_of_its_own(monkeypatch):
    real = pseudonyms.draw
    monkeypatch.setattr(pseudonyms, "draw", lambda m, n: "BBBBB" if n.count("/") == 3 else real(m, n))
    out = pseudonyms.assign(1, "b", [(1, "dr25"), (2, "dr25")])
    assert out[(1, "dr25")]["pid"] == "BBBBB"
    assert out[(2, "dr25")]["stream"] == "pseudonym/b/2/dr25/1" and out[(2, "dr25")]["pid"] != "BBBBB"


def test_the_dossier_package_imports_nothing_else_of_transitsieve():
    from test_import_graph import reach

    for m in ("transitsieve.dossier.text", "transitsieve.dossier.sheet", "transitsieve.dossier.checks",
              "transitsieve.dossier.band"):
        assert {r for r in reach(m) if not r.startswith("transitsieve.dossier")} <= {"transitsieve"}, m


def test_a_repeat_at_the_same_period_is_named_as_such_and_an_alias_by_its_ratio(golden_dossiers):
    _, sig, _, _ = golden_dossiers[0]
    p = sig["period"]
    body = text.render(text.facts_of("HVRTZ-1", "HVRTZ-1.jpg", sig | {"aliases": [
        {"period": p * 1.0002, "sde": 8.0}, {"period": 2 * p, "sde": 7.5}]}))
    assert "The same period found again after masking, at 1.0002 × (SDE 8.0)" in body
    assert "Period alias at 2.00 × this period (SDE 7.5)" in body
