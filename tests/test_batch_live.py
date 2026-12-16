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


def unique_sheet(k: int) -> bytes:
    """A sheet no other k shares (`sheet` repeats every 40)."""
    img = Image.open(io.BytesIO(sheet(k % 40)))
    for x in range(392):
        img.putpixel((x, 5 + k), (200, 30, 30))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=75)
    return buf.getvalue()


def test_arm_b_through_a_local_forum(harness, tmp_path):
    """Arm B (T7) through FORUM's single calls: the task with the sheets, the group calls and the merge on lea's own
    access with the fake model `fake/alpha` (whose fake answers arm B's JSON), booked in the ledger."""
    from transitsieve.arms import b
    from transitsieve.arms.forum_model import ForumModel

    cache = tmp_path / "cache"
    src = cache / "dossiers" / "m5" / "dev" / "abc"
    src.mkdir(parents=True)
    pids = [f"{a}{c}CDF-1" for a in "BGHJKLMN" for c in "BGHJKLMN"][:50]
    for k, pid in enumerate(pids):
        (src / f"{pid}.md").write_text(f"# Signal {pid}\n")
        (src / f"{pid}.jpg").write_bytes(unique_sheet(k))
    anchors = tmp_path / "anchors"
    anchors.mkdir()
    for k, pid in enumerate(("HHHHH-1", "LLLLL-1")):
        (anchors / f"{pid}.md").write_text(f"# Signal {pid}\n")
        (anchors / f"{pid}.jpg").write_bytes(unique_sheet(100 + k))
    (tmp_path / "seed.toml").write_text("master_seed = 12345\n")
    (tmp_path / "prices.toml").write_text(
        '[[price]]\nprovider = "fake"\nmodel = "alpha"\nusd_per_mtok_in = 0.5\nusd_per_mtok_out = 3.0\n'
        'image_tokens_max = 1700\nsource = "the harness\'s fake price"\nas_of = "2026-12-16"\n')
    (tmp_path / "arm-b.toml").write_text(
        f'run = "live1"\nmethod = "m5"\ndossier_batch = "dev"\ntemplate = "abc"\nseed_config = "seed.toml"\n'
        f'provider = "fake"\nmodel = "alpha"\nroom = "{harness["room"]}"\nprices = "prices.toml"\ncap_usd = 2.0\n'
        f'[anchors]\nhigh = "{anchors / "HHHHH-1.md"}"\nlow = "{anchors / "LLLLL-1.md"}"\n')
    cfg = b.RunConfig.load(tmp_path / "arm-b.toml")

    def browser(url: str):
        got = httpx.get(harness["approve"], params={"url": url}, timeout=60).json()
        assert "location" in got, got
        httpx.get(got["location"], timeout=10)

    http = httpx.Client(timeout=120)
    ft = oauth.sign_in("forum", harness["forum"], ["forum:read", "forum:write", "forum:run"],
                       secrets_path=tmp_path / "secrets.toml", http=http, open_browser=browser, timeout=60)
    forum = McpClient(harness["forum"], ft, client=http)
    arm = b.ArmB(cfg, cache, ForumModel(forum, cfg.room, cfg.task_name, log=lambda e: None), log=lambda m: None)
    assert arm.notice() is None
    est = arm.estimate()
    assert est["calls"] == 4 and 0.03 <= est["forum_daily_cap_usd_without_retries"] <= 1.0
    out = arm.run()
    assert out["candidates"] == 50 and out["calls"] == 4
    store = RecordStore(cache / "records")
    calls = [r.payload for r in store.records("ArmBCall")]
    assert all(c["tokens_in"] and c["forum_usd"] for c in calls)
    task = next(t["task"] for t in forum.call("forum_room", {"room": cfg.room})["tasks"] if t["name"] == "arm B live1")
    assert len(forum.call("forum_task_images", {"room": cfg.room, "task": task})["images"]) == 52
    again = b.ArmB(cfg, cache, ForumModel(forum, cfg.room, cfg.task_name, log=lambda e: None), log=lambda m: None)
    assert again.run()["record"] == "exists"
