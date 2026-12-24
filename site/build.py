#!/usr/bin/env python3
"""Builds the static site transitsieve.eibrain.org into site/out/ (standard library only).

    python3 site/build.py            # writes site/out/de/*.html, site/out/en/*.html, site/out/index.html

Sources: the chapters `site/content/<lang>/<slug>.html` (HTML fragments; first line a comment
`<!-- title: … | nav: … | kicker: … -->`), `site/examples.json` (the three recorded examples of the FORUM
introduction on spaces.eibrain.org), `site/rooms.json` (the eight rooms of arm C), the paper's bundle
`docs/zenodo-phase2-0.1.0/` (the PDF, the example plot sheet, `phase2_run_summary.json` for the charts), and
`site/media/` (videos, posters, replays; copied or built, not in git, see site/README.md).
In a fragment: `href="@slug"` links a chapter, `{{chart:name}}`, `{{example:n}}`, `{{rooms}}`, `{{room:p2-n}}` and `{{replay:name|German label|English label}}` (a button, if `media/name-replay.html` exists)
are filled in here. The script reads counts and costs only, no sealed record."""
import hashlib, html, json, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
OUT = HERE / "out"
BUNDLE = ROOT / "docs" / "zenodo-phase2-0.1.0"
PAPER = "paper-transitsieve_phase2_ai_review_comparison_20261218_en.pdf"
BUNDLE3 = ROOT / "docs" / "zenodo-phase3-0.1.0"  # Phase 3: its paper as paper-phase3.pdf, its figures under img/
PAPER3 = "paper-transitsieve_phase3_tess_transfer_20261222_en.pdf"
NARROW3 = ("phase3_recovery_by_sectors",)  # drawn for one column of the paper
PAPER4 = ROOT / "docs" / "zenodo-summary-0.1.0" / "paper-transitsieve_pilot_summary_gaia_dr4_20261224_en.pdf"  # the whole pilot, with Phase 4
# a new address when the paper changes: Cloudflare keeps the old one for hours
SUMMARY_URL = "../paper-summary.pdf?v=" + hashlib.sha256(PAPER4.read_bytes()).hexdigest()[:10]
FIGS3 = ("phase3_top20_by_batch", "phase3_top20_composition", "phase3_recovery_by_sectors", "phase3_withheld")
LANGS = ("de", "en")
FORUM_URL = "https://codeforum.eibrain.org"
FORUM_INTRO = "https://spaces.eibrain.org/?lang={lang}&view=intro&app=forum"
REPO = "https://github.com/jeamy/transitsieve"

# (slug, group, FORUM step or None, sub-page)
CHAPTERS = [
    ("index", "overview", None, False), ("path", "overview", None, False),
    ("light-curve", "search", None, False), ("signals", "search", None, False), ("sample", "search", None, False),
    ("forum", "forum", None, False), ("review-kepler-5", "forum", 1, False), ("follow-up", "forum", 2, False),
    ("release", "forum", 3, False),
    ("comparison", "phase2", None, False), ("rehearsal", "phase2", 4, False), ("review-phase-2", "phase2", 5, False),
    ("preregistration", "phase2", None, False), ("arm-b", "phase2", 6, False), ("arm-c", "phase2", 7, False),
    *[(f"room-p2-{n}", "phase2", 6 + n, True) for n in range(1, 9)],
    ("deviations", "phase2", None, False), ("result", "phase2", None, False),
    ("tess", "phase3", None, False), ("tess-field", "phase3", None, False), ("tess-review", "phase3", None, False),
    ("tess-result", "phase3", None, False), ("tess-checks", "phase3", None, False), ("tess-deviations", "phase3", None, False),
    ("gaia", "phase4", None, False),
    ("limitations", "ref", None, False), ("glossary", "ref", None, False), ("sources", "ref", None, False),
]
FOLD = ("phase2", "phase3", "phase4")  # sidebar groups shown folded, but open on their own pages
GROUPS = {"overview": ("Überblick", "Overview"), "search": ("Die Suche", "The search"), "forum": ("FORUM", "FORUM"),
          "phase2": ("Der Vergleich (Phase 2)", "The comparison (Phase 2)"),
          "phase3": ("Übertragung auf TESS (Phase 3)", "Transfer to TESS (Phase 3)"),
          "phase4": ("Gegenprobe mit Gaia (Phase 4)", "Check against Gaia (Phase 4)"), "ref": ("Nachschlagen", "Reference")}
T = {
    "de": dict(paper="Paper (PDF)", dark="Dunkel", light="Hell", lang="Sprache", mode="Darstellung", menu="Kapitel",
               prev="←", next="→", table="Als Tabelle", land="Querformat", port="Hochformat", fmt="Videoformat",
               foot="transitsieve · Jeamy Lee · Papers vom 18.12.2026 (Phase 2), 22.12.2026 (Phase 3) und 24.12.2026 (Phase 1 bis 4) · Zahlen aus den Aufzeichnungen der Läufe",
               step="FORUM-Schritt {n} von 14", repo="Protokoll des Raums im Repository", desc="transitsieve: KI-gestützte Rangfolge von Kepler-Transitsignalen bei festem Prüfbudget"),
    "en": dict(paper="Paper (PDF)", dark="Dark", light="Light", lang="Language", mode="Appearance", menu="Chapters",
               prev="←", next="→", table="As a table", land="Landscape", port="Portrait", fmt="Video format",
               foot="transitsieve · Jeamy Lee · papers of 18 December 2026 (Phase 2), 22 December 2026 (Phase 3) and 24 December 2026 (Phases 1 to 4) · numbers from the runs' records",
               step="FORUM step {n} of 14", repo="The room's record in the repository", desc="transitsieve: AI-assisted ranking of Kepler transit signals at a fixed review budget"),
}
GAIA = json.loads((ROOT / "phase4" / "result" / "2026-12-24.json").read_text())  # Phase 4: counts only
S = json.loads((BUNDLE / "phase2_run_summary.json").read_text())
EXAMPLES = json.loads((HERE / "examples.json").read_text())
ROOMS = json.loads((HERE / "rooms.json").read_text()) if (HERE / "rooms.json").exists() else {}
esc = html.escape


def num(x, lang, nd=None):
    s = f"{x:.{nd}f}" if nd is not None else str(x)
    return s.replace(".", ",") if lang == "de" else s


def usd(x, lang, nd=2):
    return f"{num(x, lang, nd)} $" if lang == "de" else f"${x:.{nd}f}"


# ---------------------------------------------------------------------------------------------------------------- charts
ARM = {"A": "var(--arm-a)", "B": "var(--arm-b)", "C": "var(--arm-c)"}
L = {
    "de": dict(arm="Arm", amended="geändert", cap="Prüfkapazität: 20 Signale", of="von", batch="Stapel", in_top="Referenztreffer in den Top 20",
               among="darunter: Referenztreffer unter allen Signalen des Stapels", only_ch="nur beim Herausforderer", only_in="nur beim Bisherigen",
               against="gegen", net="Gewinn", passes="besteht", fails="besteht nicht", inj1="injizierte Planeten (INJ1)", cat="Katalog-Ereignisse",
               uncl="unklassifiziert", other="übrige Signale", places="Plätze in den acht Top-20-Listen (160 je Arm)", primary="Hauptauswertung",
               inj_only="nur INJ1", uncl_pos="Unklassifizierte als Treffer", gate="Schwelle: 8", diag="nur zur Einordnung", armb="Arm B", panel="zusätzlich: Runde von Arm C",
               loss="Verlust", power_y="Anteil der Läufe, die alle vier Prüfungen bestehen", power_x="mittlerer Gewinn in der Simulation über acht Stapel",
               observed="beobachtet, B gegen A: +20", pass_all="alle vier Prüfungen bestanden", fail_one="mindestens eine nicht bestanden"),
    "en": dict(arm="Arm", amended="amended", cap="review capacity: 20 signals", of="of", batch="batch", in_top="reference positives in the top 20",
               among="below: reference positives among all signals of the batch", only_ch="only the challenger's", only_in="only the incumbent's",
               against="against", net="net gain", passes="passes", fails="does not pass", inj1="injected planets (INJ1)", cat="catalogue events",
               uncl="unclassified", other="other signals", places="places in the eight top-20 lists (160 per arm)", primary="primary analysis",
               inj_only="INJ1 only", uncl_pos="unclassified as positives", gate="gate: 8", diag="diagnostic only", armb="Arm B", panel="in addition: the panel of arm C",
               loss="loss", power_y="share of runs that pass all four gates", power_x="mean net gain in the simulation over eight batches",
               observed="observed, B against A: +20", pass_all="all four gates passed", fail_one="at least one gate failed"),
}


def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">{"".join(body)}</svg>'


def rect(x, y, w, h, fill, tip, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{max(h, 0):.1f}" fill="{fill}" data-tip="{esc(tip)}" {extra}/>'


def text(x, y, s, anchor="middle", cls=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{f" class={cls!r}" if cls else ""}>{esc(str(s))}</text>'


def line(x1, y1, x2, y2, cls="ax", extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}" {extra}/>'


def legend(items):
    return '<div class="legend">' + "".join(f'<span><i class="sw" style="background:{c}{";opacity:" + str(o) if o else ""}"></i>{esc(t)}</span>' for c, t, o in items) + "</div>"


def table(head, rows, lang):
    th = "".join(f'<th{" class=num" if i else ""}>{esc(h)}</th>' for i, h in enumerate(head))
    tr = "".join("<tr>" + "".join(f'<td{" class=num" if i else ""}>{esc(str(c))}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<details class="tv"><summary>{T[lang]["table"]}</summary><div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></details>'


def armname(a, l):
    return f'{l["arm"]} {a}' + (f', {l["amended"]}' if a == "C" else "")


def chart_top20(lang):
    l, B = L[lang], S["batches"]
    X0, W, Y0, H, bw = 44, 820, 240, 200, 24
    y = lambda v: Y0 - v / 20 * H
    gw, b = W / len(B), []
    for v in (0, 5, 10, 15, 20):
        b += [line(X0, y(v), X0 + W, y(v), "ax2" if v == 20 else "ax", 'stroke-dasharray="5 4"' if v == 20 else ""), text(X0 - 8, y(v) + 4, v, "end")]
    b.append(text(X0 + W, y(20) - 6, l["cap"], "end"))
    for i, bt in enumerate(B):
        gx = X0 + i * gw + (gw - 3 * bw - 4) / 2
        for j, a in enumerate("ABC"):
            v, x = bt["top20"][a], gx + j * (bw + 2)
            b += [rect(x, y(v), bw, Y0 - y(v), ARM[a], f'{bt["batch"]} · {armname(a, l)}: {v} {l["of"]} 20'), text(x + bw / 2, y(v) - 5, v, cls="val")]
        cx = X0 + i * gw + gw / 2
        b += [text(cx, Y0 + 18, bt["batch"], cls="val"), text(cx, Y0 + 34, f'{bt["positives"]} {l["of"]} {bt["signals"]}')]
    b.append(text(X0 + W / 2, Y0 + 54, l["among"]))
    tot = {a: sum(bt["top20"][a] for bt in B) for a in "ABC"}
    rows = [[bt["batch"], *[bt["top20"][a] for a in "ABC"], f'{bt["positives"]} {l["of"]} {bt["signals"]}'] for bt in B] + [["Σ", tot["A"], tot["B"], tot["C"], f'{S["totals"]["positives"]} {l["of"]} {S["totals"]["signals"]}']]
    return legend([(ARM[a], f'{armname(a, l)} ({tot[a]})', None) for a in "ABC"]) + svg(880, 300, b, l["in_top"]) + \
        table([l["batch"], *[armname(a, l) for a in "ABC"], l["among"].split(": ")[1]], rows, lang)


def chart_diffs(lang):
    l, out = L[lang], []
    for key, ch, inc in (("B_vs_A", "B", "A"), ("C_vs_B", "C", "B")):
        d = S["decisions"][key]
        X0, W, Y0, u = 34, 380, 150, 16
        gw, b = W / 8, []
        for v in range(-6, 9, 2):
            b += [line(X0, Y0 - v * u, X0 + W, Y0 - v * u, "ax2" if v == 0 else "ax"), text(X0 - 6, Y0 - v * u + 4, abs(v), "end")]
        for i, bt in enumerate(S["discordant"]):
            p, x, name = bt[key], X0 + i * gw + gw / 2 - 13, S["batches"][i]["batch"]
            b += [rect(x, Y0 - p["b"] * u, 26, p["b"] * u, ARM[ch], f'{name}: {p["b"]} {l["only_ch"]} ({l["arm"]} {ch})'),
                  rect(x, Y0 + 1, 26, p["c"] * u, ARM[inc], f'{name}: {p["c"]} {l["only_in"]} ({l["arm"]} {inc})', 'opacity="0.55"'),
                  text(x + 13, Y0 - p["b"] * u - 6, f'{p["b"] - p["c"]:+d}'.replace("+0", "0"), cls="val"), text(x + 13, Y0 + 6 * u + 22, name)]
        title = f'{armname(ch, l)} {l["against"]} {inc}: {l["net"]} {d["net_gain"]:+d} ({l["passes"] if d["passed"] else l["fails"]})'
        out.append(f'<div><h3>{esc(title)}</h3>' + legend([(ARM[ch], f'{l["only_ch"]} (b = {d["b"]})', None), (ARM[inc], f'{l["only_in"]} (c = {d["c"]})', 0.55)])
                   + svg(430, 280, b, title) + "</div>")
    rows = [[S["batches"][i]["batch"], *[bt[k][s] for k in ("B_vs_A", "C_vs_B") for s in "bc"]] for i, bt in enumerate(S["discordant"])]
    return f'<div class="chart--pair">{"".join(out)}</div>' + table([l["batch"], "B–A: b", "B–A: c", "C–B: b", "C–B: c"], rows, lang)


def chart_composition(lang):
    l, C = L[lang], S["top20_composition"]
    X0, W, b = 120, 720, []
    parts = (("inj1", 1), ("catalogue", 0.6), ("unclassified", None), ("other", None))
    names = dict(inj1=l["inj1"], catalogue=l["cat"], unclassified=l["uncl"], other=l["other"])
    b.append('<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--neutral-fill)"/><line x1="0" y1="0" x2="0" y2="6" stroke="var(--surface)" stroke-width="3"/></pattern></defs>')
    for i, a in enumerate("ABC"):
        y, x = 14 + i * 52, X0
        b.append(text(X0 - 10, y + 23, armname(a, l), "end", "val"))
        for k, op in parts:
            v = C[a][k]
            w = v / 160 * W
            fill = ARM[a] if op else ("url(#hatch)" if k == "unclassified" else "var(--neutral-fill)")
            if v:
                b += [rect(x + 1, y, w - 2, 36, fill, f'{armname(a, l)} · {names[k]}: {v} {l["of"]} 160', f'opacity="{op}"' if op else ""), text(x + w / 2, y + 23, v, cls="val")]
            x += w
    for v in range(0, 161, 20):
        b.append(text(X0 + v / 160 * W, 186, v))
    b.append(text(X0 + W / 2, 206, l["places"]))
    lg = legend([("var(--text-strong)", l["inj1"], None), ("var(--text-strong)", l["cat"], 0.6), ("repeating-linear-gradient(45deg, var(--neutral-fill) 0 3px, var(--surface) 3px 6px)", l["uncl"], None), ("var(--neutral-fill)", l["other"], None)])
    rows = [[armname(a, l), *[C[a][k] for k, _ in parts]] for a in "ABC"]
    return lg + svg(860, 214, b, l["places"]) + table(["", *[names[k] for k, _ in parts]], rows, lang)


def chart_sensitivity(lang):
    l, out = L[lang], []
    views = (("decisions", l["primary"]), ("inj1_only", l["inj_only"]), ("unclassified_as_positives", l["uncl_pos"]))
    rows = []
    for key, ch, inc in (("B_vs_A", "B", "A"), ("C_vs_B", "C", "B"), ("C_vs_A", "C", "A")):
        X0, W, b = 196, 200, []
        x = lambda v: X0 + v / 35 * W
        col = ARM[ch] if key != "C_vs_A" else "var(--muted)"
        for v in (0, 10, 20, 30):
            b += [line(x(v), 8, x(v), 112, "ax"), text(x(v), 128, v)]
        b += [line(x(8), 4, x(8), 112, "ax2", 'stroke-dasharray="4 3"'), text(x(8) + 3, 12, l["gate"], "start")]
        for i, (vk, vn) in enumerate(views):
            d, y = S[vk][key], 30 + i * 32
            b += [text(X0 - 10, y + 4, vn, "end"), line(X0, y, x(d["net_gain"]), y, "ax2", f'style="stroke:{col};stroke-width:2"'),
                  f'<circle cx="{x(d["net_gain"]):.1f}" cy="{y}" r="6" fill="{col if d["passed"] else "var(--surface)"}" stroke="{col}" stroke-width="2" data-tip="{esc(vn)}: {d["net_gain"]:+d}, {l["pass_all"] if d["passed"] else l["fail_one"]}"/>',
                  text(x(d["net_gain"]) + 12, y + 4, f'{d["net_gain"]:+d}', "start", "val")]
            rows.append([f'{ch} {l["against"]} {inc}', vn, f'{d["net_gain"]:+d}', num(d["p_mcnemar"], lang, 4), num(d["p_permutation"], lang, 4), l["passes"] if d["passed"] else l["fails"]])
        title = f'{armname(ch, l)} {l["against"]} {inc}' + (f' ({l["diag"]})' if key == "C_vs_A" else "")
        out.append(f"<div><h3>{esc(title)}</h3>" + svg(440, 136, b, title) + "</div>")
    lg = f'<div class="legend"><span>● {esc(l["pass_all"])}</span><span>○ {esc(l["fail_one"])}</span></div>'
    return lg + f'<div class="chart--pair">{"".join(out)}</div>' + table(["", "", l["net"], "McNemar p", "Sign-flip p", ""], rows, lang)


def chart_costs(lang):
    l, B = L[lang], S["batches"]
    X0, W, Y0, H, b = 44, 620, 220, 190, []
    y = lambda v: Y0 - v / 5 * H
    gw = W / 8
    for v in range(0, 6):
        b += [line(X0, y(v), X0 + W, y(v)), text(X0 - 8, y(v) + 4, v, "end")]
    for i, bt in enumerate(B):
        x, ub, uc = X0 + i * gw + gw / 2 - 18, bt["arm_b"]["usd"], bt["arm_c"]["usd"]
        b += [rect(x, y(ub), 36, Y0 - y(ub), ARM["B"], f'{bt["batch"]} · {l["armb"]}: {usd(ub, lang, 3)}'),
              rect(x, y(ub + uc), 36, y(ub) - y(ub + uc) - 2, ARM["C"], f'{bt["batch"]} · {l["panel"]}: {usd(uc, lang, 3)}'),
              text(x + 18, y(ub + uc) - 6, num(ub + uc, lang, 2), cls="val"), text(x + 18, Y0 + 18, bt["batch"])]
    c = S["costs_usd"]
    rows = [[bt["batch"], num(bt["arm_b"]["usd"], lang, 3), num(bt["arm_c"]["usd"], lang, 3), num(bt["arm_b"]["usd"] + bt["arm_c"]["usd"], lang, 3)] for bt in B]
    rows.append(["Σ", num(c["arm_b"], lang, 3), num(c["arm_c"], lang, 3), num(c["arm_b"] + c["arm_c"], lang, 3)])
    lg = legend([(ARM["B"], f'{l["armb"]} ({usd(c["arm_b"], lang)})', None), (ARM["C"], f'{l["panel"]} ({usd(c["arm_c"], lang)})', None)])
    return lg + svg(680, 250, b, "USD") + table([l["batch"], l["armb"], l["panel"], "Σ USD"], rows, lang)


def chart_power(lang):
    l, G = L[lang], S["power_analysis"]["grid"]
    X0, W, Y0, H, b = 50, 560, 230, 200, []
    x, y = lambda v: X0 + v / 40 * W, lambda p: Y0 - p * H
    for p in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        b += [line(X0, y(p), X0 + W, y(p), "ax2" if p == 0.8 else "ax", 'stroke-dasharray="5 4"' if p == 0.8 else ""), text(X0 - 8, y(p) + 4, f"{int(p * 100)} %", "end")]
    for v in (0, 10, 20, 30, 40):
        b.append(text(x(v), Y0 + 18, v))
    b += [line(x(8), y(1), x(8), Y0, "ax2", 'stroke-dasharray="4 3"'), text(x(8) + 4, Y0 - 6, l["gate"], "start")]
    rows = []
    for loss, dash, op in ((0.0, "", 1), (0.05, "6 4", 0.75), (0.1, "2 4", 0.55)):
        pts = sorted((g["net_gain_mean"], g["power"], g["gain"]) for g in G if g["loss"] == loss and 0 <= g["net_gain_mean"] <= 40)
        b.append(f'<polyline fill="none" stroke="var(--text-strong)" stroke-width="2" opacity="{op}" stroke-dasharray="{dash}" points="{" ".join(f"{x(a):.1f},{y(p):.1f}" for a, p, _ in pts)}"/>')
        for a, p, g in pts:
            b.append(f'<circle cx="{x(a):.1f}" cy="{y(p):.1f}" r="4.5" fill="var(--text-strong)" opacity="{op}" data-tip="{l["loss"]} {num(loss, lang, 2)} · {l["net"]} {num(a, lang, 1)}: {num(p * 100, lang, 1)} %"/>')
            rows.append([num(loss, lang, 2), num(g, lang, 2), num(a, lang, 1), f"{num(p * 100, lang, 1)} %"])
    b += [f'<path d="M{x(20) - 7:.1f},{y(1) - 20:.1f} h14 l-7,12 z" fill="var(--arm-b)" data-tip="{esc(l["observed"])}"/>', text(x(20) + 12, y(1) - 10, l["observed"], "start", "val"),
          text(X0 + W / 2, Y0 + 38, l["power_x"])]
    lg = legend([("var(--text-strong)", f'{l["loss"]} {num(v, lang, 2)}', o) for v, o in ((0.0, None), (0.05, 0.75), (0.1, 0.55))])
    return lg + svg(640, 280, b, l["power_y"]) + table([l["loss"], "gain", l["net"], l["power_y"]], rows, lang)


ARMB = {
    "de": [("Mischen", "Die rund 141 Signale eines Stapels werden mit einem festen Zufallsstrom gemischt. Das Modell soll keine Reihenfolge der Suche erben."),
           ("Gruppen mit Ankern", "Gruppen von höchstens 20 Signalen, je ein Aufruf. Jede Gruppe enthält dieselben zwei Anker: einen klaren Planetentransit und einen klaren Fehlalarm."),
           ("Punkte", "Das Modell sieht nur die Plotblätter und gibt jedem Signal 0 bis 100 Punkte. Jeder Aufruf nutzt die Skala etwas anders, wie die Lage der Anker zeigt."),
           ("Kalibrieren", "Jede Punktzahl wird zwischen die beiden Anker ihrer eigenen Gruppe gelegt: (s − tief) / (hoch − tief). Danach sind die Gruppen vergleichbar."),
           ("Zusammenführen", "Die 40 besten Signale gehen in einem letzten Aufruf noch einmal an das Modell, das ihre Reihenfolge festlegt. Die übrigen folgen nach kalibriertem Wert.")],
    "en": [("Shuffle", "The roughly 141 signals of a batch are shuffled with a seeded stream. The model is not to inherit an order from the search."),
           ("Groups with anchors", "Groups of at most 20 signals, one call each. Every group holds the same two anchors: one clear planet transit and one clear false positive."),
           ("Scores", "The model sees the plot sheets only and gives every signal a score from 0 to 100. Each call uses the scale a little differently, as the positions of the anchors show."),
           ("Calibrate", "Every score is placed between the two anchors of its own group: (s − low) / (high − low). After that the groups are comparable."),
           ("Merge", "The 40 best signals go to the model once more in a single call, which returns their order. The rest follow by calibrated score.")],
}


def chart_armb(lang):
    """A schematic of arm B's five steps (no data of a batch: the dots and scales are drawn, not measured)."""
    steps, b, W = ARMB[lang], [], 172
    dot = lambda x, y, c="var(--muted)", r=2.6: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'
    anchor = lambda x, y, up: f'<path d="M{x - 5:.1f},{y + (4 if up else -4):.1f} h10 l-5,{-9 if up else 9} z" fill="none" stroke="var(--accent-readable)" stroke-width="1.6"/>'
    for i, (name, _) in enumerate(steps):
        x0, g = 8 + i * W, []
        g.append(f'<rect x="{x0}" y="26" width="{W - 12}" height="170" fill="var(--card-surface)" stroke="var(--line-strong)"/>')
        g.append(text(x0 + (W - 12) / 2, 16, f"{i + 1}. {name}", cls="val"))
        cx = x0 + (W - 12) / 2
        if i == 0:
            g += [dot(x0 + 20 + (k % 12) * 11 + (3 if (k // 12) % 2 else 0), 44 + (k // 12) * 12) for k in range(141)]
        elif i == 1:
            for c in range(8):
                gx = x0 + 16 + c * 18.5
                g += [anchor(gx, 46, True), anchor(gx, 60, False)] + [dot(gx, 74 + k * 6.2, r=2.2) for k in range(18 if c < 7 else 15)]
        elif i in (2, 3):
            for r_, (lo, hi, pts) in enumerate(((18, 82, (30, 44, 61, 70, 90)), (35, 95, (40, 52, 66, 88, 97)), (8, 64, (12, 25, 37, 52, 70)))):
                y, x1, x2 = 62 + r_ * 48, x0 + 16, x0 + W - 28
                sx = (lambda v: x1 + v / 100 * (x2 - x1)) if i == 2 else (lambda v, lo=lo, hi=hi: x1 + 14 + (v - lo) / (hi - lo) * (x2 - x1 - 44))
                g += [line(x1, y, x2, y, "ax2"), anchor(sx(lo), y - 9, False), anchor(sx(hi), y - 9, True)] + [dot(sx(v), y, r=3) for v in pts if x1 <= sx(v) <= x2]
                g.append(text(x1, y + 16, "0" if i == 2 else "", "start"))
                g.append(text(x2, y + 16, "100" if i == 2 else "", "end"))
            if i == 3:
                g += [text(x0 + 30, 190, "0"), text(x0 + W - 58, 190, "1")]
        else:
            g.append(f'<rect x="{x0 + 18}" y="42" width="{W - 48}" height="88" fill="none" stroke="var(--arm-b)" stroke-width="2"/>')
            g += [dot(x0 + 30 + (k % 8) * 13.5, 54 + (k // 8) * 15, "var(--arm-b)", 3.4) for k in range(40)]
            g += [text(cx, 148, "1–40", cls="val")] + [dot(x0 + 22 + (k % 17) * 7.2, 162 + (k // 17) * 6.5, r=1.8) for k in range(101)]
        b.append(f'<g data-step="{i}">{"".join(g)}</g>')
        if i < 4:
            b.append(f'<path d="M{x0 + W - 10},111 h6" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arr)"/>')
    defs = '<defs><marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--muted)"/></marker></defs>'
    btns = "".join(f'<button type="button" data-step-set="{i}" aria-pressed="{"true" if i == 0 else "false"}">{i + 1}</button>' for i in range(5))
    caps = "".join(f'<p data-step-text="{i}"{"" if i == 0 else " hidden"}><b>{i + 1}. {esc(n)}.</b> {esc(t)}</p>' for i, (n, t) in enumerate(steps))
    note = "Schematisch: Punkte und Skalen sind gezeichnet, nicht gemessen. Dreiecke: die beiden Anker." if lang == "de" else "Schematic: dots and scales are drawn, not measured. Triangles: the two anchors."
    return (f'<div class="stepper" data-active="0">' + svg(872, 204, [defs] + b, " · ".join(n for n, _ in steps))
            + f'<div class="seg" role="group" aria-label="{"Schritt" if lang == "de" else "Step"}">{btns}<button type="button" data-step-play>▶</button></div>{caps}<p class="note">{note}</p></div>')


def chart_gaia(lang):
    """Phase 4: the share of each outcome among the candidates and the control cases (nulls) of both methods."""
    de, X0, W, b, rows = lang == "de", 170, 640, [], []
    names = (("Abfall gesehen", "kein Abfall oder unklar", "kein Urteil möglich") if de else ("dimming seen", "no dimming, or unclear", "no judgment possible"))
    fills = ("var(--accent-readable)", "var(--muted)", "var(--neutral-fill)")
    y = 10
    for m in ("tess-0", "tess-4"):
        for null in (False, True):
            gs = [g for n, g in GAIA[m]["groups"].items() if (n == "null" if null else n.startswith("candidate, "))]
            total, judged, sup = (sum(g[k] for g in gs) for k in ("cases", "judged", "supporting"))
            who = f'{("Gegenprobe" if de else "Control") if null else ("Kandidaten" if de else "Candidates")}, {m}'
            b.append(text(X0 - 10, y + 20, who, "end", "val"))
            x = X0
            for v, nm, f in zip((sup, judged - sup, total - judged), names, fills):
                w = v / total * W
                if v:
                    b.append(rect(x + 1, y, max(w - 2, 2), 30, f, f'{who} · {nm}: {v} {L[lang]["of"]} {total}'))
                x += w
            b.append(text(X0 + W + 8, y + 20, f'{sup} / {judged - sup} / {total - judged}', "start", "val"))
            rows.append([who, sup, judged - sup, total - judged, total])
            y += 40 if not null else 54
    for p in (0, 25, 50, 75, 100):
        b.append(text(X0 + p / 100 * W, y, f"{p} %" if de else f"{p}%"))
    label = "Anteil der Fälle" if de else "Share of cases"
    b.append(text(X0 + W / 2, y + 20, label))
    return legend([(f, n, None) for f, n in zip(fills, names)]) + svg(920, y + 28, b, label) + table(["", *names, "Σ"], rows, lang)


CHARTS = dict(gaia=chart_gaia, top20=chart_top20, diffs=chart_diffs, composition=chart_composition, sensitivity=chart_sensitivity, costs=chart_costs, power=chart_power, armb=chart_armb)


# ------------------------------------------------------------------------------------------------------- page blocks
def example(n, lang, with_title=True):
    e, t = EXAMPLES[n], T[lang]
    m = lambda p: "../media/" + p.rsplit("/", 1)[1]
    head = f'<h2>{esc(e["title"][lang])}</h2>' if with_title else ""
    return (f'<section class="example">{head}' + "".join(f"<p>{esc(x[lang])}</p>" for x in e["text"])
            + video(m(e["video"]), m(e["poster"]), m(e["tall"]["video"]), m(e["tall"]["poster"]), e["videoLabel"][lang], lang)
            + f'<p class="note">{esc(e["note"][lang])}</p><div class="actions"><a class="btn btn--secondary" href="{m(e["replay"])}#{lang}" target="_blank" rel="noopener">{esc(e["replayLabel"][lang])} →</a></div></section>')


def video(wide, wposter, tall, tposter, label, lang):
    t = T[lang]
    return (f'<video controls playsinline preload="none" poster="{wposter}" src="{wide}" data-wide="{wide}" data-wide-poster="{wposter}" data-tall="{tall}" data-tall-poster="{tposter}" aria-label="{esc(label)}"></video>'
            f'<div class="seg" role="group" aria-label="{t["fmt"]}"><button type="button" data-format="wide" aria-pressed="true">{t["land"]}</button><button type="button" data-format="tall" aria-pressed="false">{t["port"]}</button></div>')


def how(bt, lang):
    c, de = bt["arm_c"], lang == "de"
    if c["table_majority"]:
        s = (f'von der Runde angenommen (Fassung {c["version_used"]})' if de else f'accepted by the panel (version {c["version_used"]})')
    else:
        s = (f'keine Mehrheit, neueste Fassung ({c["version_used"]})' if de else f'no majority, newest version ({c["version_used"]})')
    if c["revision"]:
        n = c["revision"].rsplit("dev", 1)[1]
        s += (f'; nachträglich geprüft unter Abweichung {n}' if de else f'; checked afterwards under deviation {n}')
    return s


def rooms(lang):
    de = lang == "de"
    head = ["Raum", "Wie der Bericht zustande kam", "Top 20: B → C", "Tokens", "Kosten"] if de else ["Room", "How the report came about", "Top 20: B → C", "Tokens", "Cost"]
    th = "".join(f'<th{" class=num" if i > 1 else ""}>{h}</th>' for i, h in enumerate(head))
    tok = lambda n: f"{n:,}".replace(",", "." if de else ",")
    rows = "".join(f'<tr><td><a href="room-{bt["batch"]}.html">{bt["batch"]}</a></td><td>{esc(how(bt, lang))}</td><td class="num">{bt["top20"]["B"]} → {bt["top20"]["C"]} ({bt["d"]["C_vs_B"] or 0:+d})</td>'
                   f'<td class="num">{tok(bt["arm_c"]["tokens"])}</td><td class="num">{usd(bt["arm_c"]["usd"], lang)}</td></tr>' for bt in S["batches"])
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{rows.replace("(+0)", "(0)")}</tbody></table></div>'


def ver(name):
    """A short hash of a static file, so that a changed file gets a new address (Cloudflare keeps the old one for hours)."""
    return hashlib.sha256((HERE / "static" / name).read_bytes()).hexdigest()[:10]


def room_facts(batch, lang):
    """The card "the room in numbers" and the media of one room of arm C (replay; a video where one exists)."""
    bt, de, t = next(b for b in S["batches"] if b["batch"] == batch), lang == "de", T[lang]
    c, media, out = bt["arm_c"], HERE / "media", []
    if (media / f"{batch}.mp4").exists():
        v = f"{batch}-de" if de and (media / f"{batch}-de.mp4").exists() else batch  # a German film where one exists
        mv = lambda n: f"../media/{n}?v={hashlib.sha256((media / n).read_bytes()).hexdigest()[:10]}"  # a new address when the file changes
        out.append('<section class="example">' + video(mv(f"{v}.mp4"), mv(f"{v}.jpg"), mv(f"{v}-tall.mp4"), mv(f"{v}-tall.jpg"), batch, lang) + "</section>")
    acts = []
    if (media / f"{batch}-replay.html").exists():
        acts.append(f'<a class="btn btn--secondary" href="../media/{batch}-replay.html#{lang}" target="_blank" rel="noopener">{"Interaktives Replay öffnen" if de else "Open the interactive replay"} →</a>')
    acts.append(f'<a class="btn btn--secondary" href="{REPO}/tree/master/phase2/{batch}/record" target="_blank" rel="noopener">{t["repo"]}</a>')
    out.append(f'<div class="actions">{"".join(acts)}</div>')
    items = [
        (f'{bt["signals"]} Signale im Stapel, davon {bt["positives"]} Referenztreffer' if de else f'{bt["signals"]} signals in the batch, {bt["positives"]} of them reference positives'),
        (f'Referenztreffer in den Top 20: Arm A {bt["top20"]["A"]}, Arm B {bt["top20"]["B"]}, Arm C {bt["top20"]["C"]}' if de else f'Reference positives in the top 20: arm A {bt["top20"]["A"]}, arm B {bt["top20"]["B"]}, arm C {bt["top20"]["C"]}'),
        (f'Bericht: {how(bt, lang)}' if de else f'Report: {how(bt, lang)}'),
        (f'{round(c["tokens"] / 1000)}.000 Tokens, {usd(c["usd"], lang)}; Arm B davor: {bt["arm_b"]["calls"]} Aufrufe, {usd(bt["arm_b"]["usd"], lang)}' if de
         else f'{round(c["tokens"] / 1000)},000 tokens, {usd(c["usd"], lang)}; arm B before it: {bt["arm_b"]["calls"]} calls, {usd(bt["arm_b"]["usd"], lang)}'),
    ]
    out.append(f'<div class="grid"><section class="card"><h3>{"Der Raum in Zahlen" if de else "The room in numbers"}</h3><ul>{"".join(f"<li>{esc(i)}</li>" for i in items)}</ul></section></div>')
    return "".join(out)


# ------------------------------------------------------------------------------------------------------------ pages
def load(lang, slug):
    p = HERE / "content" / lang / f"{slug}.html"
    if not p.exists():
        return None
    raw = p.read_text()
    m = re.match(r"\s*<!--(.*?)-->", raw, re.S)
    meta = dict((k.strip(), v.strip()) for k, v in (kv.split(":", 1) for kv in m.group(1).split("|"))) if m else {}
    return meta, raw[m.end():] if m else raw


def fill(body, lang):
    body = re.sub(r"\{\{chart:(\w+)\}\}", lambda m: f'<div class="chart">{CHARTS[m.group(1)](lang)}</div>', body)
    body = re.sub(r"\{\{example:(\d)\}\}", lambda m: example(int(m.group(1)), lang, False), body)
    body = re.sub(r"\{\{room:(p2-\d)\}\}", lambda m: room_facts(m.group(1), lang), body)
    body = re.sub(r"\{\{replay:([\w-]+)\|([^|}]*)\|([^|}]*)\}\}", lambda m: (f'<a class="btn btn--secondary" href="../media/{m.group(1)}-replay.html#{lang}" target="_blank" rel="noopener">{esc(m.group(2 if lang == "de" else 3))} →</a>' if (HERE / "media" / f"{m.group(1)}-replay.html").exists() else ""), body)
    body = body.replace("{{rooms}}", rooms(lang)).replace("{{forum}}", FORUM_URL).replace("{{forum-intro}}", FORUM_INTRO.format(lang=lang)).replace("{{repo}}", REPO)
    body = re.sub(r"\{\{fig:(\w+)\|([^|}]*)\|([^|}]*)\}\}", lambda m: f'<figure{' style="max-width:520px"' if m.group(1) in NARROW3 else ''}><img src="../img/{m.group(1)}.png" alt="{esc(m.group(2 if lang == "de" else 3))}" loading="lazy"><figcaption>{m.group(2 if lang == "de" else 3)}</figcaption></figure>', body)
    papers = {"paper": "../paper.pdf", "paper3": "../paper-phase3.pdf", "paper4": SUMMARY_URL}
    return re.sub(r'href="@([\w-]+)(#[\w-]+)?"', lambda m: f'href="{papers.get(m.group(1), m.group(1) + ".html")}{m.group(2) or ""}"', body)


def page(lang, slug, pages):
    meta, body = pages[slug]
    t, order = T[lang], [c[0] for c in CHAPTERS if c[0] in pages]
    side, group, n = [], None, 0
    here = next(c[1] for c in CHAPTERS if c[0] == slug)
    for s, g, step, sub in CHAPTERS:
        if s not in pages:
            continue
        if g != group:
            if group in FOLD:
                side.append("</details>")
            title = GROUPS[g][LANGS.index(lang)]
            # the phases fold; a group opens by itself where the page belongs to it
            side.append(f'<details class="grp"{" open" if g == here else ""}><summary><h2>{title}</h2></summary>' if g in FOLD
                        else f"<h2>{title}</h2>")
            group = g
        num_ = "" if sub or g == "ref" else str(n)
        n += 0 if sub or g == "ref" else 1
        tag = '<span class="tag">FORUM</span>' if step and not sub else ""
        side.append(f'<a href="{s}.html" class="{"sub" if sub else ""}"{" aria-current=page" if s == slug else ""}><span class="n">{num_}</span>{esc(pages[s][0].get("nav", pages[s][0].get("title", s)))}{tag}</a>')
    if group in FOLD:
        side.append("</details>")
    i = order.index(slug)
    pn = (f'<a class="btn btn--secondary" href="{order[i - 1]}.html">{t["prev"]} {esc(pages[order[i - 1]][0].get("nav", ""))}</a>' if i else "<span></span>") + \
         (f'<a class="btn btn--primary" href="{order[i + 1]}.html">{esc(pages[order[i + 1]][0].get("nav", ""))} {t["next"]}</a>' if i + 1 < len(order) else "")
    step = next(c[2] for c in CHAPTERS if c[0] == slug)
    kicker = " · ".join(x for x in (meta.get("kicker"), t["step"].format(n=step) if step else None) if x)
    head = "" if slug == "index" else (f'<p class="kicker">{esc(kicker)}</p>' if kicker else "") + f'<h1>{esc(meta["title"])}</h1>'
    other = "en" if lang == "de" else "de"
    return f"""<!doctype html>
<html lang="{lang}" data-mode="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(meta["title"])} · transitsieve</title><meta name="description" content="{esc(meta.get("desc", t["desc"]))}">
<link rel="alternate" hreflang="{other}" href="../{other}/{slug}.html"><link rel="stylesheet" href="../site.css?v={ver("site.css")}">
<script>try{{document.documentElement.dataset.mode=localStorage.getItem('mode')||'dark'}}catch(e){{}}</script></head>
<body><header class="bar"><a class="bar__brand" href="index.html">transit<span>sieve</span></a>
<nav><a href="path.html">{esc(pages["path"][0].get("nav", "")) if "path" in pages else ""}</a><a href="forum.html">FORUM</a><a href="result.html">{esc(pages["result"][0].get("nav", "")) if "result" in pages else ""}</a><a href="../paper.pdf">{t["paper"]} 2</a><a href="../paper-phase3.pdf">{t["paper"]} 3</a><a href="{SUMMARY_URL}">{t["paper"]} 1–4</a><a href="{REPO}">GitHub</a></nav>
<button class="seg menu" id="menu" type="button" aria-expanded="false"><span style="padding:0 10px;line-height:30px">☰ {t["menu"]}</span></button>
<div class="seg" role="group" aria-label="{t["lang"]}"><a href="../de/{slug}.html"{" aria-current=true" if lang == "de" else ""}>DE</a><a href="../en/{slug}.html"{" aria-current=true" if lang == "en" else ""}>EN</a></div>
<div class="seg" role="group" aria-label="{t["mode"]}"><button type="button" data-mode-set="dark">{t["dark"]}</button><button type="button" data-mode-set="light">{t["light"]}</button></div></header>
<div class="shell"><aside class="side" id="side">{"".join(side)}</aside>
<main><article class="page">{head}{fill(body, lang)}<div class="pn">{pn}</div><footer>{t["foot"]}</footer></article></main></div>
<div id="tip"></div><script src="../site.js?v={ver("site.js")}"></script></body></html>
"""


def main():
    if OUT.exists():
        for p in OUT.iterdir():
            if p.name not in ("replay",):
                shutil.rmtree(p) if p.is_dir() else p.unlink()
    OUT.mkdir(exist_ok=True)
    missing = []
    for lang in LANGS:
        (OUT / lang).mkdir()
        pages = {}
        for slug, *_ in CHAPTERS:
            got = load(lang, slug)
            if got:
                pages[slug] = got
            else:
                missing.append(f"{lang}/{slug}")
        for slug in pages:
            (OUT / lang / f"{slug}.html").write_text(page(lang, slug, pages))
    for f in ("site.css", "site.js"):
        shutil.copy(HERE / "static" / f, OUT / f)
    shutil.copy(BUNDLE / PAPER, OUT / "paper.pdf")
    (OUT / "img").mkdir()
    shutil.copy(BUNDLE / "example_plot_sheet.jpg", OUT / "img" / "plot-sheet.jpg")
    shutil.copy(BUNDLE3 / PAPER3, OUT / "paper-phase3.pdf")
    shutil.copy(PAPER4, OUT / "paper-summary.pdf")
    for f in FIGS3:
        shutil.copy(BUNDLE3 / f"{f}.png", OUT / "img" / f"{f}.png")
    if (HERE / "media").exists():
        shutil.copytree(HERE / "media", OUT / "media")
    if (OUT / "replay").exists():  # replays built by site/replay/build.py
        for p in (OUT / "replay").glob("*.html"):
            shutil.copy(p, OUT / "media" / p.name)
    (OUT / "index.html").write_text("""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>transitsieve</title>
<script>location.replace((/[?&]lang=de/.test(location.search)||(!/[?&]lang=en/.test(location.search)&&(navigator.language||'').slice(0,2)==='de')?'de':'en')+'/index.html')</script>
<meta name="viewport" content="width=device-width, initial-scale=1"></head><body><p><a href="de/index.html">Deutsch</a> · <a href="en/index.html">English</a></p></body></html>
""")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    print("built", OUT, "missing chapters:", ", ".join(missing) or "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
