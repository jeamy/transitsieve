"""One batch end to end against a local FORUM and FILES (implementation plan T8), with FORUM's fake models.

Opt-in: set `TRANSITSIEVE_HARNESS` to phi-spaces' `codemode-forum` directory. The test starts its
`tests/transit-harness.ts` (FORUM on http://localhost:4100, which must be free; FILES over HTTPS; the room linked to the
workspace by the person's steps), signs in at both through the real OAuth flow (DCR, PKCE, the loopback redirect; the
harness plays the person's browser), and runs the batch: FILES writes, the task with its workspace copy and pictures,
the run with the fake models, the check of their transit-ranking block, the acceptance and the export, then the replay.
Nothing costs money and nothing leaves this machine.
"""

import io
import json
import os
import ssl
import subprocess
import urllib.parse
from pathlib import Path

import httpx
import pytest
from PIL import Image

from test_batch import DBATCH, METHOD, PIDS, TEMPLATE, dossier
from transitsieve.batch.run import Batch, BatchConfig, replay
from transitsieve.forum import oauth
from transitsieve.forum.mcp import McpClient
from transitsieve.records import RecordStore

HARNESS = os.environ.get("TRANSITSIEVE_HARNESS")
pytestmark = pytest.mark.skipif(not HARNESS, reason="set TRANSITSIEVE_HARNESS to phi-spaces' codemode-forum directory")


def sheet(k: int) -> bytes:
    img = Image.new("RGB", (392, 195), (255, 255, 255))
    for x in range(392):
        img.putpixel((x, 97 + (k * 7 + x) % 40 - 20), (20, 20, 120))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=75)
    return buf.getvalue()


@pytest.fixture
def harness():
    p = subprocess.Popen(["node", "--no-warnings", "--experimental-strip-types", "tests/transit-harness.ts"],
                         cwd=HARNESS, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        line = p.stdout.readline()
        if not line:
            pytest.fail("the harness did not start")
        yield json.loads(line)
    finally:
        p.stdin.close()
        try:
            p.wait(30)
        except subprocess.TimeoutExpired:
            p.kill()


def test_one_batch_against_a_local_forum_and_files(harness, tmp_path):
    import hashlib

    cache = tmp_path / "cache"
    store = RecordStore(cache / "records")
    src = cache / "dossiers" / METHOD / DBATCH / TEMPLATE
    src.mkdir(parents=True)
    for k, pid in enumerate(PIDS):
        text, jpeg = dossier(pid, k), sheet(k)
        (src / f"{pid}.md").write_text(text)
        (src / f"{pid}.jpg").write_bytes(jpeg)
        store.put("Dossier", f"{METHOD}/{DBATCH}/{TEMPLATE}/{pid}",
                  {"pid": pid, "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
                   "sheet_sha256": hashlib.sha256(jpeg).hexdigest()})
    store.put("Ranking", f"A/{METHOD}/{DBATCH}/{TEMPLATE}", {"arm": "A", "order": PIDS, "rule": "test",
                                                            "scores_digest": "d"})

    def browser(url: str):
        got = httpx.get(harness["approve"], params={"url": url}, timeout=60).json()
        assert "location" in got, got
        loc = got["location"]
        assert urllib.parse.urlsplit(loc).hostname == "127.0.0.1", loc
        httpx.get(loc, timeout=10)

    secrets = tmp_path / "secrets.toml"
    forum_http = httpx.Client(timeout=120)
    files_http = httpx.Client(timeout=120, verify=ssl.create_default_context(cafile=harness["filesCa"]))
    ft = oauth.sign_in("forum", harness["forum"], ["forum:read", "forum:write", "forum:run"], secrets_path=secrets,
                       http=forum_http, open_browser=browser, timeout=60)
    fl = oauth.sign_in("files", harness["files"], ["files:read", "files:write"], secrets_path=secrets,
                       http=files_http, open_browser=browser, timeout=60)
    cfg = BatchConfig(batch="live1", method=METHOD, dossier_batch=DBATCH, template=TEMPLATE, base="A",
                      room=harness["room"], workspace=harness["workspace"], read_folder=harness["readFolder"],
                      project_folder=harness["projectFolder"], models=harness["models"], budget_usd=1.0,
                      wait_hours=0.2)
    logs = []
    b = Batch(cfg, cache, McpClient(harness["forum"], ft, client=forum_http),
              McpClient(harness["files"], fl, client=files_http), log=logs.append)
    out = b.run()
    report = store.get("JournalStep", "live1/report/outcome").payload
    if out["fallback"]:  # what the room says, for the failure's message
        f = McpClient(harness["forum"], ft, client=forum_http)
        task = store.get("JournalStep", "live1/task/outcome").payload["task"]
        print(json.dumps(report["run"]), json.dumps(f.call("forum_room", {"room": cfg.room})["tasks"])[:1500])
        _, msgs = f.pages("forum_discussion", {"room": cfg.room, "task": task}, items="messages")
        for m in msgs[-25:]:
            print(m.get("from"), m.get("kind"), str(m.get("text"))[:300])
    assert out == {"ranking": "C/live1", "fallback": False}, report["verdict"]
    band = PIDS[10:30]
    assert store.get("Ranking", "C/live1").payload["order"][10:30] == list(reversed(band))
    files = McpClient(harness["files"], fl, client=files_http)
    names = {e["name"] for e in files.call("files_list", {"workspace": "transit", "path": "output"})["entries"]}
    assert "transit-ranking-report.md" in names
    assert replay(cache, "live1")["replayed"] is True
