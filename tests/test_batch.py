"""One batch of arm C against a fake FORUM and FILES (implementation plan T8): the steps end to end, a lost reply at
the create, the upload and the start, a kill after a partial upload, an orphan run claimed, a failed report falling
back, and a replay giving the same ranking."""

import hashlib
import json

import httpx
import pytest

from fake_mcp import FakeFiles, FakeForum, FakeServers, Killed
from transitsieve.batch import verify
from transitsieve.batch.run import Batch, BatchConfig, BatchStop
from transitsieve.forum.mcp import McpClient, StaticTokens
from transitsieve.records import RecordStore

METHOD, DBATCH, TEMPLATE = "kepler-5", "dev-1", "abcdefabcdef"
PIDS = [f"{a}{b}CDF-1" for a in "BGHJKL" for b in "BGHJKL"][:34]


def dossier(pid: str, k: int) -> str:
    return (f"# Signal {pid}\n\nPicture: {pid}.jpg\n\n| Measurement | Value |\n|---|---|\n"
            f"| Period | {3 + k / 10:.3f} d |\n| Duration | 3.60 h |\n| Depth | {300 + k} ± 30 ppm |\n"
            f"| Odd minus even | 0.{k % 10} σ |\n\n## Alternatives found by the search\n\n- None\n")


def good_report(band: list[str], task: dict) -> str:
    order = sorted(band, reverse=True)
    lines = "\n".join(f"{11 + i} {p}" for i, p in enumerate(order))
    k = PIDS.index(order[0])
    return (f"## Ranking\n\n```transit-ranking\n{lines}\n```\n\n## Evidence\n\n{order[0]} has a depth of "
            f"{300 + k} ppm and a period of {3 + k / 10:.3f} d.\n\n## Next observations\n\nRadial velocities.")


@pytest.fixture
def world(tmp_path):
    cache = tmp_path / "cache"
    store = RecordStore(cache / "records")
    src = cache / "dossiers" / METHOD / DBATCH / TEMPLATE
    src.mkdir(parents=True)
    for k, pid in enumerate(PIDS):
        text, jpeg = dossier(pid, k), b"\xff\xd8fake-jpeg-" + pid.encode()
        (src / f"{pid}.md").write_text(text)
        (src / f"{pid}.jpg").write_bytes(jpeg)
        store.put("Dossier", f"{METHOD}/{DBATCH}/{TEMPLATE}/{pid}",
                  {"pid": pid, "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
                   "sheet_sha256": hashlib.sha256(jpeg).hexdigest()})
    store.put("Ranking", f"A/{METHOD}/{DBATCH}/{TEMPLATE}", {"arm": "A", "order": PIDS, "rule": "test",
                                                            "scores_digest": "d"})
    clock = {"t": 1_000_000.0}
    files = FakeFiles("ws1")
    files.mkdir("transit/b1/input")
    files.mkdir("transit/b1/output")
    forum = FakeForum(files, report=good_report, clock=lambda: clock["t"])
    forum.room("transit-b1", "transit/b1/input", "transit/b1/output")
    servers = FakeServers(forum, files)
    cfg = BatchConfig(batch="b1", method=METHOD, dossier_batch=DBATCH, template=TEMPLATE, base="A",
                      room="transit-b1", workspace="ws1", read_folder="transit/b1/input",
                      project_folder="transit/b1/output", models=["fake/a", "fake/b", "fake/c"], budget_usd=1.5)

    def batch():
        http = httpx.Client(transport=httpx.MockTransport(servers))
        mk = lambda host: McpClient(f"https://{host}/api/mcp", StaticTokens("t"), client=http)
        return Batch(cfg, cache, mk("forum.test"), mk("files.test"), clock=lambda: clock["t"], log=lambda e: None)

    return {"cache": cache, "store": store, "forum": forum, "files": files, "servers": servers, "batch": batch,
            "clock": clock, "cfg": cfg}


def test_one_batch_end_to_end(world):
    out = world["batch"]().run()
    assert out == {"ranking": "C/b1", "fallback": False}
    rec = world["store"].get("Ranking", "C/b1").payload
    band = PIDS[10:30]
    assert rec["order"][:10] == PIDS[:10] and rec["order"][30:] == PIDS[30:]
    assert rec["order"][10:30] == sorted(band, reverse=True) and rec["stand_in"] is True
    task = world["forum"].tasks["t1"]
    assert task["args"]["pictures"] == "view" and task["args"]["describe"] == "none" and task["args"]["workspace"]
    assert task["args"]["outline"] == ["Ranking", "Evidence", "Next observations"]
    assert "b1" in task["args"]["name"] and "`b1`" in task["args"]["brief"]
    assert len(task["images"]) == 20 and task["accepted"] == ("B", 3)
    assert task["start"]["budgetUsd"] == 1.5 and task["start"]["way"] == "parallel"
    assert "transit/b1/output/transit-ranking-report.md" in world["files"].files
    report = world["store"].get("JournalStep", "b1/report/outcome").payload
    assert all(report["verdict"]["viewed"].values())  # the older run's views are not counted, these cover all
    assert world["batch"]().run() == out  # done: a no-op
    assert world["forum"].runs_started == 1


@pytest.mark.parametrize("fault", ["after", "before"])
def test_a_lost_create_reply_is_reconciled_by_name(world, fault):
    world["servers"].faults[("forum_task_create", 1)] = fault
    with pytest.raises(Exception):
        world["batch"]().run()
    world["batch"]().run()
    assert len(world["forum"].tasks) == 1
    assert world["store"].get("Ranking", "C/b1").payload["fallback"] is False


def test_a_lost_upload_reply_and_a_kill_after_a_partial_upload(world):
    world["servers"].faults[("forum_image_add", 3)] = "after"
    world["servers"].faults[("forum_image_add", 7)] = "kill"
    with pytest.raises(Killed):
        world["batch"]().run()
    assert len(world["forum"].tasks["t1"]["images"]) == 7
    world["batch"]().run()
    assert len(world["forum"].tasks["t1"]["images"]) == 20
    assert world["servers"].calls["forum_image_add"] == 20  # the seven held were not sent again


def test_a_damaged_picture_is_healed_with_the_same_id(world):
    orig = world["forum"].handle

    def drop_one(name, a):
        r = orig(name, a)
        if name == "forum_image_add" and world["servers"].calls[name] == 5:
            world["forum"].tasks[a["task"]]["images"].pop(a["imageId"])  # stored, then the file lost
        return r

    world["forum"].handle = drop_one
    world["batch"]().run()
    assert len(world["forum"].tasks["t1"]["images"]) == 20 and world["servers"].calls["forum_image_add"] == 21


@pytest.mark.parametrize("fault", ["after", "before"])
def test_a_lost_start_reply_claims_the_orphan_or_starts_once(world, fault):
    world["servers"].faults[("forum_run_start", 1)] = fault
    with pytest.raises(Exception):
        world["batch"]().run()
    world["clock"]["t"] += 30
    world["batch"]().run()
    assert world["forum"].runs_started == 1
    step = world["store"].get("JournalStep", "b1/run/outcome").payload
    assert step.get("reconciled") is (True if fault == "after" else None)


def test_a_failed_report_falls_back_to_the_base_and_is_not_accepted(world):
    def bad(band, task):
        lines = "\n".join(f"{11 + i} {p}" for i, p in enumerate(band[:-1]))  # one member left out
        return f"## Ranking\n\n```transit-ranking\n{lines}\n```\n\n## Evidence\n\nKIC 1234567 looks fine."

    world["forum"].report = bad
    assert world["batch"]().run() == {"ranking": "C/b1", "fallback": True}
    assert world["store"].get("Ranking", "C/b1").payload["order"] == PIDS
    assert world["forum"].tasks["t1"]["accepted"] is None
    fb = json.loads(world["files"].files["transit/b1/output/transit-ranking-fallback.json"][0])
    assert any("missing" in p for p in fb["problems"]) and any("identifier" in p or "catalogue" in p for p in fb["problems"])


def test_a_foreign_file_or_a_full_project_folder_stops_the_batch(world):
    world["files"].files["transit/b1/output/old.md"] = ("x", 1)
    with pytest.raises(BatchStop, match="not empty"):
        world["batch"]().run()


def test_an_unlinked_room_stops_before_the_create(world):
    world["forum"].rooms["transit-b1"]["link"] = None
    with pytest.raises(BatchStop, match="not linked"):
        world["batch"]().run()
    assert world["servers"].calls["forum_task_create"] == 0


def test_the_check_of_a_report():
    band = ["BBBBB-1", "CCCCC-2"]
    dossiers = {"BBBBB-1": "| Depth | 391 ± 30 ppm |\n| Period | 26.323 d |", "CCCCC-2": "| Depth | 100 ± 9 ppm |"}
    good = "```transit-ranking\n11 CCCCC-2\n12 BBBBB-1\n```\nBBBBB-1 dips by 391 ppm every 26.32 d."
    v = verify.verify(good, band, 11, dossiers, {"BBBBB-1"})
    assert v.ok and v.order == ["CCCCC-2", "BBBBB-1"] and v.viewed == {"BBBBB-1": True, "CCCCC-2": False}
    assert not verify.verify(good.replace("391 ppm", "392 ppm"), band, 11, dossiers).ok
    assert not verify.verify(good.replace("12 BBBBB-1", "13 BBBBB-1"), band, 11, dossiers).ok
    assert not verify.verify(good + "\nLike Kepler-22b.", band, 11, dossiers).ok
    assert not verify.verify(good + "\n" + good, band, 11, dossiers).ok
    # a sentence naming both signals is not held to one dossier
    assert verify.verify(good + "\nBBBBB-1 and CCCCC-2 differ: 391 ppm against 100 ppm.", band, 11, dossiers).ok
    # a value read off a sheet: the file name's point ends no sentence, so the sentence still names its signal
    assert verify.cited_problems("The dossier gives `391 ± 30 ppm` (`BBBBB-1.md`), while `BBBBB-1.jpg` shows a dip "
                                 "reaching roughly 35,000 ppm.", dossiers) == ["BBBBB-1: 35000 ppm is not in its dossier"]
    # under a heading that names one signal, a sentence that names none is held to that signal's dossier
    section = "#### 12. BBBBB-1\n- The dip of `391 ppm` lasts `26.32 d`.\n- The sheet shows depths of about 4000 ppm.\n"
    assert verify.cited_problems(section, dossiers) == ["BBBBB-1: 4000 ppm is not in its dossier"]
    # a sentence there that names another signal may cite either one's values
    assert verify.cited_problems("#### 12. BBBBB-1\nBelow CCCCC-2 because of its 391 ppm against 100 ppm.\n",
                                 dossiers) == []
    # a heading that names no signal holds the sentences under it to none
    assert verify.cited_problems(section + "### Open decisions\nA threshold of 1,000 ppm.\n", dossiers) == [
        "BBBBB-1: 4000 ppm is not in its dossier"]
    assert not verify.verify(good + "\n" + section, band, 11, dossiers).ok
    # deviation 4: a list item that compares two signals by name holds the lines below it to both dossiers (p2-5)
    pair = ("- **BBBBB-1 (11) vs CCCCC-2 (12).** Both are shallow.\n"
            "  - Reversal: CCCCC-2's shallower dip (`100 ppm` against `391 ppm`) would swap them.\n")
    assert verify.cited_problems(pair, dossiers) == []
    assert verify.cited_problems(pair.replace("`391 ppm`", "`500 ppm`"), dossiers) == [
        "BBBBB-1/CCCCC-2: 500 ppm is not in its dossier"]
    # the item ends at the next top-level line: a paragraph after it is held to its own names only
    assert verify.cited_problems(pair + "CCCCC-2 is shallow: 391 ppm.\n", dossiers) == [
        "CCCCC-2: 391 ppm is not in its dossier"]
    # a heading that names several signals holds its sentences to all of them
    assert verify.cited_problems("### BBBBB-1 and CCCCC-2\nOne is 391 ppm, the other 100 ppm; neither 7 ppm.\n",
                                 dossiers) == ["BBBBB-1/CCCCC-2: 7 ppm is not in its dossier"]


def test_replay_rebuilds_the_ranking_and_notices_a_changed_report(world):
    from transitsieve.batch.run import replay

    world["batch"]().run()
    assert replay(world["cache"], "b1") == {"batch": "b1", "replayed": True, "fallback": False}
    kept = world["cache"] / "batches" / "b1" / "report.md"
    kept.write_text(kept.read_text().replace("Radial", "radial"))
    with pytest.raises(BatchStop, match="kept report differs"):
        replay(world["cache"], "b1")


def test_a_run_without_a_document_or_without_a_result_falls_back(world):
    orig = world["forum"].handle

    def no_doc(name, a):
        r = orig(name, a)
        if name == "forum_wait":
            for t in world["forum"].tasks.values():
                t["doc"] = None  # the budget was spent before a version was written
        return r

    world["forum"].handle = no_doc
    assert world["batch"]().run() == {"ranking": "C/b1", "fallback": True}
    rep = world["store"].get("JournalStep", "b1/report/outcome").payload
    assert "without a document" in rep["verdict"]["problems"][0] and rep["run"]["runId"]
    from transitsieve.batch.run import replay
    assert replay(world["cache"], "b1")["fallback"] is True


def _newest(world):
    orig = world["forum"].handle

    def newest(name, a):
        r = orig(name, a)
        if name == "forum_result" and "structuredContent" in r:
            r["structuredContent"]["which"] = "newest"
        return r

    world["forum"].handle = newest


def test_the_newest_version_is_checked_when_the_table_reached_no_majority(world):
    """Deviation 2 of Phase 2: no majority at the table, and its newest version passes the check: it is arm C's
    report, accepted in the owner's name."""
    _newest(world)
    assert world["batch"]().run() == {"ranking": "C/b1", "fallback": False}
    assert world["forum"].tasks["t1"]["accepted"] is not None
    rep = world["store"].get("JournalStep", "b1/report/outcome").payload
    assert rep["which"] == "newest" and rep["sha256"] and rep["verdict"]["ok"]
    assert sum(v["runId"] == rep["run"]["runId"] for v in rep["views"]) == 2
    acc = world["store"].get("JournalStep", "b1/accept/outcome").payload
    assert acc["accepted"] is not None and acc["by"] == "owner" and "no majority" in acc["reason"]
    assert world["store"].get("Ranking", "C/b1").payload["which"] == "newest"
    from transitsieve.batch.run import replay
    assert replay(world["cache"], "b1")["fallback"] is False


def test_a_newest_version_that_fails_the_check_falls_back(world, monkeypatch):
    from transitsieve.batch import verify
    _newest(world)
    monkeypatch.setattr(verify, "verify", lambda *a, **k: verify.Verdict(ok=False, problems=["a value no dossier shows"]))
    assert world["batch"]().run()["fallback"] is True
    assert world["forum"].tasks["t1"]["accepted"] is None
    assert world["store"].get("JournalStep", "b1/report/outcome").payload["which"] == "newest"


def test_a_batch_closed_on_the_earlier_rule_is_revised(world, monkeypatch):
    """A batch that fell back for want of a majority before deviation 2: its journal and Ranking C stay, the revision
    checks the recorded newest version and writes Ranking C/<batch>/dev2; replay checks both."""
    from transitsieve.batch.run import Batch, replay
    _newest(world)
    orig = Batch._report

    def earlier_rule(self, frozen, task, run):
        r = orig(self, frozen, task, run)
        return {"which": None, "newest": "newest", "table": r["table"], "version": r["version"], "sha256": None,
                "run": r["run"], "views": r["views"],
                "verdict": {"ok": False, "order": [], "problems": ["the run gave no result (forum_result: newest)"],
                            "viewed": {}}}

    monkeypatch.setattr(Batch, "_report", earlier_rule)
    assert world["batch"]().run()["fallback"] is True
    monkeypatch.setattr(Batch, "_report", orig)
    held = world["store"].get("Ranking", "C/b1").payload
    got = world["batch"]().revise()
    assert got == {"batch": "b1", "revision": "b1/dev2", "ok": True, "ranking": "C/b1/dev2"}
    rev = world["store"].get("Ranking", "C/b1/dev2").payload
    assert rev["fallback"] is False and rev["revises"] == "C/b1" and sorted(rev["order"]) == sorted(held["order"])
    assert world["store"].get("Ranking", "C/b1").payload == held
    assert world["batch"]().revise() == got  # once more: the same records
    assert replay(world["cache"], "b1") == {"batch": "b1", "replayed": True, "fallback": False, "revised": "dev2"}


def test_a_report_that_failed_the_earlier_check_is_revised_under_deviation_4(world, monkeypatch):
    from transitsieve.batch import verify
    from transitsieve.batch.run import BatchStop, replay
    real = verify.verify
    monkeypatch.setattr(verify, "verify", lambda *a, **k: verify.Verdict(ok=False, problems=["BBBBB-1: 2.7 σ is not in its dossier"]))
    assert world["batch"]().run()["fallback"] is True
    with pytest.raises(BatchStop, match="the check gives another verdict now"):
        monkeypatch.setattr(verify, "verify", real)
        replay(world["cache"], "b1")
    with pytest.raises(BatchStop, match="only a batch that fell back"):
        world["batch"]().revise("dev2")
    got = world["batch"]().revise("dev4")
    assert got == {"batch": "b1", "revision": "b1/dev4", "ok": True, "ranking": "C/b1/dev4"}
    assert world["store"].get("Ranking", "C/b1").payload["fallback"] is True
    assert world["store"].get("Ranking", "C/b1/dev4").payload["fallback"] is False
    assert replay(world["cache"], "b1") == {"batch": "b1", "replayed": True, "fallback": False, "revised": "dev4"}


def test_only_a_fallback_for_want_of_a_majority_is_revised(world):
    from transitsieve.batch.run import BatchStop
    world["batch"]().run()
    with pytest.raises(BatchStop, match="only a batch that fell back"):
        world["batch"]().revise()


def test_a_changed_batch_file_stops_the_resume(world, monkeypatch):
    import dataclasses

    world["servers"].faults[("forum_run_start", 1)] = "before"
    with pytest.raises(Exception):
        world["batch"]().run()
    b = world["batch"]()
    b.cfg = dataclasses.replace(b.cfg, budget_usd=9.0)
    with pytest.raises(BatchStop, match="differs from the one frozen"):
        b.run()


def test_a_phase2_batch_reranks_arm_b_within_the_comparisons_cap(world):
    """R-B2: before the paid start of a Phase 2 batch, the base must be arm B and the cap must hold the budget."""
    import dataclasses
    from transitsieve.phase2 import budget
    store, cache = world["store"], world["cache"]
    mk = lambda **kw: Batch(dataclasses.replace(world["cfg"], **kw), cache, None, None, log=lambda e: None)
    mk(dossier_batch="dev-1", base="A")._admit()  # a development batch: nothing checked, nothing written
    with pytest.raises(BatchStop, match="arm B's ranking"):
        mk(dossier_batch="p2-3", base="A")._admit()
    with pytest.raises(BatchStop, match="no frozen EUR-USD rate"):
        mk(dossier_batch="p2-3", base="B")._admit()
    budget.set_rate(store, 1.0, "2026-12-18")
    store.put("ArmBPlan", "B/p2-3-b", {"run": "p2-3-b", "batch": "p2-3"})
    store.put("ArmBCall", "B/p2-3-b/c0", {"run": "B/p2-3-b", "usd": 1.5})
    store.put("JournalStep", "p2-1-c/freeze/intent", {"config": {"batch": "p2-1-c", "dossier_batch": "p2-1",
                                                                 "budget_usd": 7.0}})
    store.put("JournalStep", "p2-1-c/run/intent", {})
    store.put("JournalStep", "p2-1-c/report/outcome", {"run": {"usage": {"costUsd": 4.25}}})
    mk(dossier_batch="p2-3", base="B", budget_usd=54.0)._admit()  # 1.5 + 4.25 + 54 = 59.75
    check = store.get(budget.CHECK, "C/p2-3/0").payload
    assert check["spent_usd"] == 5.75 and check["arm_c"] == {"p2-1-c": 4.25}
    with pytest.raises(BatchStop, match="the comparison's cap"):
        mk(dossier_batch="p2-3", base="B", budget_usd=54.5)._admit()
