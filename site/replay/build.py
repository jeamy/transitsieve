#!/usr/bin/env python3
"""Builds one self-contained replay page from the export of a FORUM room (two tables with a blind comparison, or one
table). Usage: build.py <export.json> [out.html] [captions.js]. See README.md."""
import json, sys, pathlib
here = pathlib.Path(__file__).parent
src = pathlib.Path(sys.argv[1]).expanduser()
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else here / "kepler-5-replay.html"
d = json.loads(src.read_text())
snap = d["snapshot"]
b = next((x for x in snap["blocks"] if x["blockId"] == d.get("block")), snap["blocks"][0])  # the task this export is of
# a room with several runs exports only its last run's state and roll call: for an earlier run neither is passed on, R.run states it
run = snap["run"]; own = run.get("blockId", b["blockId"]) == b["blockId"]
texts, plans = {}, {}
for T in "AB":
    plans[T] = []
    for n in sorted(d["versions"][T], key=int):
        doc = d["versions"][T][n]["doc"]
        secs = []
        for s in doc["sections"]:
            key = f'{T}{s["sectionId"]}r{s["rev"]}'
            assert texts.setdefault(key, s["text"]) == s["text"], key
            secs.append(dict(id=s["sectionId"], rev=s["rev"], title=s["title"], model=s["model"], k=key))
        plans[T].append(dict(n=int(n), ts=doc["ts"], model=doc["model"], changed=doc["changed"], bytes=doc["bytes"], secs=secs, chk=d["versions"][T][n].get("check")))
keep = lambda o, ks: {k: o[k] for k in ks if k in o}
data = dict(
    room=d["room"], brief=b["brief"], own=b["criteria"], criteria=d["talkB"]["criteria"],
    src=keep(b["sources"][0], ["kind", "name", "files", "bytes", "commit"]), images=b.get("images", 0),
    lines=snap["lines"], roll=[keep(r, ["alias", "model", "text", "ts"]) for r in snap["rollcall"]] if own else [],
    run=run if own else {}, forecast=snap["forecast"] if own else None, stat=d["outcome"]["stat"],
    talk={T: dict(
        msgs=[keep(m, ["msgId", "thread", "kind", "model", "text", "to", "stance", "ts"]) for m in d["talk" + T]["messages"]],
        decisions=[keep(m, ["thread", "text", "agreed", "against", "of", "ts"]) for m in d["talk" + T]["decisions"]],
        ballots=[keep(m, ["model", "round", "version", "vote", "counts", "why", "criteria", "ts"]) for m in d["talk" + T]["ballots"]],
        objections=[keep(m, ["objId", "sectionId", "defect", "fix", "model", "round", "state", "revisedIn", "ts"]) for m in d["talk" + T]["objections"]],
    ) for T in "AB"},
    compares=[keep(c, ["model", "prefer", "criteria", "points", "ts"]) for c in d["outcome"]["compares"]],
    scripts=[keep(s, ["scriptId", "code", "result", "by", "runId", "ts"]) for s in d["scripts"]["runs"]],
    checks={T: (d["plan" + T].get("check") or {}).get("failures", []) for T in "AB"}, accept=d["outcome"]["chosen"].get("accept"), plans=plans, texts=texts)
cap = here / (sys.argv[3] if len(sys.argv) > 3 else "captions.js")
page = (here / "template.html").read_text().replace("<title>FORUM Replay: transitsieve-review-kepler-5<", f"<title>FORUM Replay: {d['room']}<")
css = (here / "site-base.css").read_text() + (here / "site-forum.css").read_text()
page = page.replace("/*SITE_CSS*/", css).replace("/*APP_JS*/", cap.read_text() + (here / "player.js").read_text())
page = page.replace("/*DATA*/", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--"))
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page)
print(out, len(page))
