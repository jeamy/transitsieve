# Replay of a FORUM room

Turns the export of a FORUM room (`export.json`) into one self-contained page that plays the room back: every
message, vote, decision, version, objection, ballot and script of the record, in the order of its time stamp, with a
caption per scene, in German and English (`#de` / `#en` in the address, the buttons on the page switch too). No
dependencies; the page loads nothing from the network.

Two kinds of room are built by the same files:

- **two tables** (A and B), a blind comparison and a joint final round: the three reviews of kepler-5 and the
  follow-up of the review before the Phase 2 freeze. A run of two tables that ended without a comparison (the first
  run of that review: both tables used up their budget) is shown as that: how each table ended, no comparison, no
  result, nothing to accept. The player sees it from the export (`outcome.stat` is empty);
- **one table** (table A is empty), up to two review rounds and a closing ballot, no comparison: the panel rooms of
  arm C (`phase2/p2-<n>/record/`) and the rehearsal. The player sees this from the export (no version and no message
  at table A) and leaves out the table selector, the comparison and the final round.

A room may hold several tasks, each with a run of its own (`transitsieve-review-phase2` holds two). An export is of one
task: `build.py` takes the task named by `export.block`. Messages, versions, ballots and scripts in it are that
task's; `snapshot.lines` holds the lines of every run (`R.lines` leaves the others out), and `snapshot.run`,
`snapshot.rollcall` and `snapshot.forecast` are those of the room's last run. For an earlier run `build.py` passes
none of the three on: the page shows no roll call and no forecast, and `R.run` states the run (below).

## The files

| File | What it is |
|---|---|
| `build.py` | packs the data it takes from the export, `template.html`, the two style sheets, one caption file and `player.js` into one HTML file |
| `template.html` | the page's frame and the replay's own styles |
| `site-base.css`, `site-forum.css` | copies of FORUM's style sheets (the replay looks like the room) |
| `player.js` | the player: builds the film from the data, draws the room at each event, camera, pointer, transport |
| `captions.js`, `captions-followup.js`, `captions-followup-2.js` | the three kepler-5 reviews (two tables) |
| `captions-phase2-review.js`, `captions-phase2-followup.js` | the review before the Phase 2 freeze: its first run (two tables, no result) and the follow-up (two tables) |
| `captions-p2-1.js` … `captions-p2-8.js` | the batches p2-1 to p2-8 of arm C (one table) |
| `captions-rehearsal.js` | the rehearsal of arm C (one table) |
| `shot.mjs` | headless Chromium: stills, a video, or an expression evaluated in the page |

## Building

    python3 site/replay/build.py <export.json> [out.html] [captions file in site/replay]

    python3 site/replay/build.py reviews/2026-12-14-kepler-5/export.json site/out/replay/kepler-5-replay.html captions.js
    python3 site/replay/build.py reviews/2026-12-14-kepler-5-followup/record/export.json site/out/replay/kepler-5-followup-replay.html captions-followup.js
    python3 site/replay/build.py reviews/2026-12-14-kepler-5-followup-2/record/export.json site/out/replay/kepler-5-followup-2-replay.html captions-followup-2.js
    python3 site/replay/build.py reviews/2026-12-17-phase2/record/export.json site/out/replay/phase2-review-replay.html captions-phase2-review.js
    python3 site/replay/build.py reviews/2026-12-17-phase2/followup/export.json site/out/replay/phase2-followup-replay.html captions-phase2-followup.js
    python3 site/replay/build.py reviews/2026-12-16-t8-rehearsal-1/record/export.json site/out/replay/rehearsal-replay.html captions-rehearsal.js
    for n in 1 2 3 4 5 6 7 8; do python3 site/replay/build.py phase2/p2-$n/record/export.json site/out/replay/p2-$n-replay.html captions-p2-$n.js; done

These fourteen are all the pages; each is built from the export as it is. `site/out/` is build output and not
committed. The page's address takes these words after `#`, in any combination:
`de` or `en`; `full` (every scene at its own length instead of the five-minute film); `cut` (the two-minute cut,
`CUT` in the caption file); `video` (no controls, for recording).

## Stills, video, checks

`shot.mjs` needs a Chromium (`CHROME=/usr/bin/chromium-browser`) and, for a video, `ffmpeg`. `REPLAY` names the page
(a path; a relative one is read from `site/replay/`).

    export CHROME=/usr/bin/chromium-browser REPLAY=../out/replay/p2-1-replay.html
    # stills of the scenes with these keys, 3 s into each (key@seconds for another moment): <outdir> <keys> [w] [h] [hash]
    node site/replay/shot.mjs stills /tmp/stills "L0,v:B4,b:B:3:1,L7,K4,sum" 1600 900 de
    node site/replay/shot.mjs stills /tmp/stills "L0,b:B:3:1,K4" 420 900 en
    # the film as mp4: <out.mp4> [hash] [w] [h] [scale]
    node site/replay/shot.mjs video /tmp/p2-1-de.mp4 video,de 1600 900 1.2
    # an expression in the page: '<js>' [hash]; prints PAGE ERRORS and exits 1 if the page threw
    node site/replay/shot.mjs eval "REPLAY.film.map(e => [e.i, e.key, e.type, e.dur.toFixed(1), REPLAY.caption(e)].join(' | '))" full

The last command lists every scene with its key: the list to write captions from. To step through the whole film and
see that no scene throws:

    node site/replay/shot.mjs eval "(() => { for (const e of REPLAY.film) REPLAY.show(e.t, true, e.dur ? undefined : e.i); for (let t = 0; t < REPLAY.TOTAL; t += .25) REPLAY.show(t); return REPLAY.film.length })()" de

## The keys of the film

Each record of the export is one event with a key:

| Key | Event |
|---|---|
| `L0`, `L1`, … or as `R.lines` names them | a line of the room's own account (`snapshot.lines`) |
| `r:M1` | a model answers the roll call |
| `m:<msgId>` | a message (understanding, proposal, question, answer, vote, note) |
| `d:<table>:<n>` | the n-th group of decisions at a table (decisions recorded one after the other are one scene) |
| `v:<table><n>` | version n of a table's document |
| `b:<table>:<round>:<i>` | the i-th ballot (from 0) of a round; the objections a model raised come with its ballot |
| `c:<i>` | a model's blind comparison (two tables) |
| `s:<scriptId>` | a script run |
| `go`, `go0`, `go2`, `switch` | added clicks: start of the run, the acceptance, a change of table |
| `end`, `sum` | added at the end: the result document, the summary card |
| the keys of `R.after` | what happened to the result after the run |

Lines whose key the player knows: `L0` the task (the camera shows the brief), `L1` the run starts (a click on "Start
run" comes before it), `L7` the run has ended, `L8` a person accepts the version (a click on the button comes before
it), `LA` the table's own acceptance, `X1`…`X4` a failed first start; in a room of two tables also `L2`/`L3` (table
B / A ends), `L4` the comparison begins, `L5` the base is chosen, `L6` the end of the final round. `skip` leaves a
line out of the film. Any other key (`P0` in p2-1) is a scene of its own: give it a caption and, in `R.look`, what
the camera looks at.

## A caption file

A caption file is plain JavaScript put in front of `player.js`. It defines:

- `R`: what differs from room to room beside the captions (below);
- `CAP`: `{ key: [German, English] }`, the hand-written captions. A scene without one gets a generated caption
  ("M2 votes for #cac3.") and, when playing, a short time or none: uncaptioned votes, answers, notes, understandings
  and scripts are passed over (their records still appear, and the arrow keys reach them);
- `FIVE`: the length of the played film in seconds (300); `PASS`: keys of further scenes to pass over;
- `CH`: the chapter list `[[de, en], …]`; `R.chap` says with which key each chapter begins;
- `SUM`: the lines of the summary card `[[key, de, en], …]`, each with the time of its scene;
- `CUT`: `{ key: seconds }`, the scenes of the two-minute cut (`CUT.sum` takes what is left of 120 s); `CUTCAP`:
  captions that replace `CAP` in the cut, where a caption leans on a skipped scene.

### `R`

For every room:

| Field | Meaning |
|---|---|
| `base` | the table whose document is the result (`'B'` in a room of one table) |
| `ver` | the version shown as the result at the end |
| `verdict` | the section (`sectionId`) the camera shows at `end` and behind the summary |
| `first` | the key of the first message of the kickoff: until it, the status bar shows the roll call |
| `ask` | `{ q, a }`: the keys of a question to the person and its answer, or `null` |
| `chap` | `{ key: chapter index }`: the scene with which chapter 1, 2, … begins (chapter 0 begins the film) |

Optional, for every room:

| Field | Meaning |
|---|---|
| `lines` | a key per line of `snapshot.lines`, where they are not simply `L0`, `L1`, … in order (`skip` leaves one out) |
| `plan` | keys whose scene shows the plan pane instead of the table pane (lines show the table pane by default) |
| `look` | `{ key: data-id }`: what the camera looks at for a line: `bal` the ballots, `doc` the document, `chk` the findings of FORUM's check, `cmp` the comparison, `pics` the pictures in the files pane, `brief`. For a version (`'v:B9': 'chk'`) it replaces the changed section, within the plan pane |
| `spot` | `{ key: 'first words' }`: the paragraph, heading or list item (of the changed section, at `end` of the verdict section) the caption speaks of; the camera goes there |
| `slow` | keys of scenes that get four seconds more |
| `byTable` | `true` when the table itself accepted the version (then there is no button for a person) |
| `checks` | `[[table, version, key, passed], …]`: FORUM's check of a version and the event from which it shows. Left out, each version shows the check the export has for it |
| `drop` | `['B:57ec']`: messages recorded twice (table and message id) that are shown once |
| `where` | `{ key: [de, en] }`: the label beside the clock for single scenes (who acts) |
| `sum` | `{ title, video, note }`, each `[de, en]`: the summary card's heading, its caption in a video, a sentence added to its footnote |
| `after` | the steps after the run, which no export holds, or which the film tells later than the record has them: `[{ key, clock: [de, en], chip: [de, en], tone: 'ok' / 'bad' / none, text: [de, en] }, …]`. They follow `end`, each a scene of its own (caption in `CAP`), and fill a panel above the document. `clock` is written out, date included, in the film's time zone (Europe/Vienna); `text` may use `` `code` ``. In a room of two tables say in `where` who acts in each. In a room of one table a step with the key `L8` is the acceptance of the version in the room: the click on the button comes before it and the room shows the version as accepted |
| `afterTitle` | `[de, en]`: the heading of that panel ("After the run") |
| `run` | only for a run that is not the room's last (the export holds the last run's state): what `snapshot.run` would say of this run, in its shape. `{ aliases: { model: 'M1', … }, rounds, budget: { tokens, usd }, usage: { tokens, costUsd }, tables: { A: { ended: 'budget' / 'rounds', usage: { tokens, costUsd } }, B: { … } } }`. The aliases from the scripts' `by` and the models' own words, the rest from the room's lines of that run ("Run started …", "Table B finished (budget used up): … (457851 tokens, $2.0836)", "Run finished …"). Without it such a page does not start |

Only for a room of two tables: `view` (`{ key: table }`, the table a line is shown at), `failed` (the pill of a failed
first start).

The steps of the batches of arm C run the check of the report before the acceptance in the owner's name, and the
export holds only the acceptance. So that every room shows check, then acceptance, the export's line "jea via
transitsieve accepted version …" is `skip` in `R.lines` and the acceptance is a step of `R.after`, after the check: with
the key `L8` where the table had not accepted (p2-3, p2-4, p2-7), with a key of its own (`LB`) after the table's own
acceptance (p2-6, p2-8). Its clock is the line's time.

In a room of one table the player takes from the export itself: the rounds and the closing ballot (a ballot of a round
after `run.rounds`; FORUM counts it as the next round), an approval FORUM did not count (`counts: false`, with the
reason `why` and the criterion whose words are not `backed`), the end without a majority (`run.ended: "rounds"`), an
acceptance by the table (`run.accepted`), the budget in dollars, the workspace as the source and the number of the
task's pictures. The pictures themselves are never part of a replay. Also from the export:

- who accepted the version (`outcome.chosen.accept.who`): "jea via transitsieve" makes the document's pill read
  "accepted (transitsieve, in the owner's name)", any other "accepted (by jea)". An export without an acceptance
  shows none;
- a majority of counted approvals that was still no acceptance, because every approving model had written a section of
  the version (FORUM's rule until deviation 3 of Phase 2; p2-4): the panel "Why the closing ballot did not accept" then
  begins with a line that names the approvers and the author of each section. It needs all ballots of the round, more
  than half of them counted approvals, no acceptance by the table, and each approver among the version's authors.

In a room of two tables without a comparison the player takes how each table ended from `run.tables` (of the export
or of `R.run`): the pills of the tables, the status line and the run panel say it, the document has no button to
accept and no table is called the result; at `L7` the camera shows the run panel.

## Adding the next room (one table)

1. Read the room's record first: `README.md`, `notes.md` (what the generated record does not show), then
   `transcript.md` and `objections-and-ballots.md`; for the steps after the run `phase2/log.md` (the batch's section
   and the deviations) and the paper's sections on the deviations and on how the reports of arm C came about.
2. Copy `captions-p2-1.js` to `captions-<room>.js`. Empty `CAP`, `CUTCAP`, `SUM`, `PASS`; set `CUT = { L0: 5, sum: 0 }`
   for the moment; in `R` set `ver`, `first: 'm:<first msgId>'`, `chap: {}`, `spot: {}`, `slow: []`, `after: []`.
3. Set `R.lines` from `snapshot.lines` of the export, one key per line. In the rooms of arm C: the link to the
   workspace `skip`, the task `L0`, the first picture `P0` and the other 19 `skip`, the start `L1`; "The table
   accepted version …" `LA` (and `byTable: true`), "Version … cites 1 source …" `skip`, "Run finished" `L7`, "jea via
   transitsieve accepted version …" `skip` (the acceptance is told in `R.after`, step 6).
4. Build, then list the film with the `eval` command above. Check the list against the transcript.
5. Write `R.chap` and `CH` (task and start, kickoff, voting on the rules, writing, each review round, the last
   revision, the closing ballot, the outcome, the check), then `CAP`: one caption per event that matters, about 40 to
   60, each `[German, English]`, short. Every statement must stand in the room's record; for the steps after the run
   in `phase2/log.md` or the paper. Model names as the export has them (M1, M2, M3 differ from room to room).
6. Write `R.after` from the log: what transitsieve's program did with the report (accepted version or newest version
   checked, passed or failed, fallback, a revision under a deviation), with the log's times turned from UTC into CET.
   After the check comes the acceptance in the owner's name, where the export has its line: a step with the key `L8`
   where the table had not accepted, `LB` after the table's own acceptance, with the line's time as its clock.
7. Fill `SUM` (about ten lines), `PASS`, `CUT` (keys and seconds, under 120 in all) and `CUTCAP`.
8. Build, take stills at 1600 × 900 and 420 × 900 and look at them, step through the film by script (above) with
   `de`, `en`, `full` and `cut`; no `PAGE ERRORS`.

What must not be in a replay of a Phase 2 room: a signal under another name than its pseudonym, a catalogue number or
star name, a label of the sealed subset or which signal is a reference positive, a picture of a plot sheet (a
caption may say that a model asked for the sheet of a pseudonym), the measurements of arm B's two anchors. German
captions use umlauts; what the models wrote stays in its English.

After a change to `player.js` or `build.py`, build all fourteen pages again and compare each scene with the build
before the change (the room's HTML, caption, clock, label, the panes' scroll and the pointer per scene, in `de` and
`en`, plain, `full` and `cut`): they may differ only where the change means them to.
