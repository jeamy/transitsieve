# The website transitsieve.eibrain.org

A static site that explains the pilot from the first search to the Phase 2 result, in German and English, with
every step that took place in FORUM. Plan and decisions: `docs/website/plan-2026-12-18.en.md`.

## Files

| Path | What it is |
|---|---|
| `build.py` | builds `out/` (standard library only): pages, navigation, the six charts as SVG from `docs/zenodo-phase2-0.1.0/phase2_run_summary.json` |
| `content/<lang>/<slug>.html` | one chapter per file, an HTML fragment; the first line is `<!-- title: … \| nav: … \| kicker: … -->` |
| `static/site.css`, `static/site.js` | design (the tokens of spaces.eibrain.org) and the little script (mode, menu, tooltips, video format) |
| `examples.json` | the three recorded examples of the FORUM introduction on spaces.eibrain.org, German and English, taken from `help-site/client/components/AppIntro.tsx` of phi-spaces |
| `split.py` | splits a file of chapters (`=== slug` blocks) into `content/<lang>/` |
| `replay/` | the toolchain that turns a FORUM room's export into a replay page and a video (its own README) |
| `deploy/` | the nginx server block and `publish.sh` |
| `media/` (not in git) | videos, posters and replays: the three kepler-5 reviews are copied from `phi-spaces/help-site/public/media/forum/`, the others are built with `replay/` |
| `out/` (not in git) | the built site |

In a chapter, `href="@slug"` links another chapter and `href="@paper"` the PDF; `{{chart:top20|diffs|composition|sensitivity|costs|power}}`,
`{{example:0|1|2}}`, `{{rooms}}` and `{{room:p2-<n>}}` are filled in by `build.py`. The order of the chapters and
which of them are FORUM steps is the list `CHAPTERS` in `build.py`.

## Build and look

    python3 site/build.py
    python3 -m http.server -d site/out 8099     # http://localhost:8099/

## What must not appear

Arm B's anchors (pictures or measurements), labels per star, KIC numbers, pseudonym mappings, plot sheets of
Phase 2 signals. The example plot sheet is the paper's (a development signal). The script reads counts and costs
only, no sealed record.

## Publish

`deploy/publish.sh` copies `out/` to `/var/www/transitsieve.eibrain.org/` on big. The server block is
`deploy/nginx-transitsieve.eibrain.org.conf`; the certificate comes from Let's Encrypt (webroot `/var/www/acme`).
