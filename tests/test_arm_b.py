"""Arm B (T7): the groups, the sample, the calibration and the merge with a fake model, the retry, the resume (an
answer FORUM already holds is fetched under the same call id and booked once) and the cap that stops a run; the FORUM
model against a fake FORUM over MCP (the task, the pictures, the marks of their places, a lost reply, polling), and a
whole run through it."""

import json
from pathlib import Path
import re

import httpx
import pytest

from fake_mcp import FakeFiles, FakeForum, FakeServers, ok, tool_error
from transitsieve.arms import b
from transitsieve.arms.forum_model import ForumModel, flatten, forum_worst_usd
from transitsieve.arms.ledger import CapReached, read_prices
from transitsieve.arms.model import Image, ProviderError, Reply, Text
from transitsieve.forum.mcp import McpClient, StaticTokens
from transitsieve.records import RecordStore
from transitsieve.records.store import DigestConflict

HIGH, LOW = "HHHHH-1", "LLLLL-1"


def jpeg(pid: str) -> bytes:
    return b"\xff\xd8\xff\xe0fake-" + pid.encode() + b"\xff\xd9"


# the pieces -----------------------------------------------------------------------------------------------------------
def test_groups_are_seeded_balanced_and_cover_the_pool():
    pool = [f"P{chr(65 + i // 26)}{chr(65 + i % 26)}AA-1" for i in range(45)]
    g = b.groups_of(pool, 7, "r1", 20)
    assert [len(x) for x in g] == [15, 15, 15] and sorted(sum(g, [])) == sorted(pool)
    assert g == b.groups_of(list(reversed(pool)), 7, "r1", 20)
    assert g != b.groups_of(pool, 7, "r2", 20)


def test_the_sample_is_seeded_and_never_more_than_a_task_holds():
    pids = [_pid(i) for i in range(500)]
    s = b.sample_of(pids, 7, "r1", 198)
    assert len(s) == 198 == len(set(s)) and set(s) <= set(pids) and s == sorted(s)
    assert s == b.sample_of(list(reversed(pids)), 7, "r1", 198) and s != b.sample_of(pids, 7, "r2", 198)
    assert b.sample_of(pids[:50], 7, "r1", 198) == sorted(pids[:50])
    assert b.POOL_MAX == 198


def test_call_ids_fit_forum_for_the_longest_run_name():
    run = "a" * 63
    ids = {b.call_id(run, w, k) for w in ("group 0", "group 1", "merge") for k in (0, 1)}
    assert len(ids) == 6 and all(re.fullmatch(r"[A-Za-z0-9_-]{8,64}", i) for i in ids)
    assert b.call_id("r1", "merge", 0) != b.call_id("r2", "merge", 0)


def test_a_group_answer_must_hold_every_signal_once():
    pids = ["AAAAA-1", "BBBBB-1"]
    good = '```json\n{"signals": [{"signal": "AAAAA-1", "score": 80, "rank": 1}, ' \
           '{"signal": "BBBBB-1", "score": 20.5, "rank": 2}]}\n```'
    assert b.parse_group(good, pids) == {"AAAAA-1": (80.0, 1), "BBBBB-1": (20.5, 2)}
    for bad, why in [('{"signals": [{"signal": "AAAAA-1", "score": 80, "rank": 1}]}', "left out"),
                     (good.replace("BBBBB-1", "CCCCC-1"), "not in the group"),
                     (good.replace("20.5", "120"), "0 to 100"),
                     (good.replace('"rank": 2', '"rank": 0'), "from 1 up"),
                     (good.replace('"rank": 2', '"rank": 2.5'), "from 1 up"),
                     ("I think AAAAA-1 is best.", "not the JSON")]:
        with pytest.raises(ValueError, match=why):
            b.parse_group(bad, pids)


def test_the_rank_in_a_group_follows_the_scores():
    pids = ["AAAAA-1", "BBBBB-1", "CCCCC-1"]
    text = json.dumps({"signals": [{"signal": "AAAAA-1", "score": 40, "rank": 2}, {"signal": "BBBBB-1", "score": 90,
                                    "rank": 2}, {"signal": "CCCCC-1", "score": 40, "rank": 1}]})
    assert b.parse_group(text, pids) == {"AAAAA-1": (40.0, 3), "BBBBB-1": (90.0, 1), "CCCCC-1": (40.0, 2)}
    beyond = text.replace('"rank": 1', '"rank": 4')  # a rank past the group's size only breaks ties
    assert b.parse_group(beyond, pids) == {"AAAAA-1": (40.0, 2), "BBBBB-1": (90.0, 1), "CCCCC-1": (40.0, 3)}


def test_calibration_by_the_anchors():
    s = {"H": (90.0, 1), "L": (10.0, 3), "X": (50.0, 2)}
    assert b.calibrate(s, "H", "L") == {"X": 0.5}
    with pytest.raises(ValueError, match="not above"):
        b.calibrate({"H": (10.0, 2), "L": (10.0, 1), "X": (5.0, 3)}, "H", "L")


def test_the_prompt_marks_the_place_of_every_picture():
    text, images = flatten([Text("intro"), Text("Signal AAAAA-1:"), Image(b"1", "AAAAA-1"), Text("Signal BBBBB-1:"),
                            Image(b"2", "BBBBB-1"), Text("answer")])
    assert [i.label for i in images] == ["AAAAA-1", "BBBBB-1"]
    assert text.startswith("2 pictures are attached after this text")
    assert text.index("[picture 1: the sheet of Signal AAAAA-1]") < text.index("[picture 2: the sheet of Signal BBBBB-1]")


def test_forums_worst_case_is_whole_cents_and_at_least_one():
    assert forum_worst_usd(0.18, 3000, 0, 10) == 0.01
    assert forum_worst_usd(3.6, 3000, 22, 4000) == pytest.approx(0.26)  # (40,664 x 1.25 + 20,000) x 3.6 / 1e6 = 0.255


# a run with a fake model ----------------------------------------------------------------------------------------------
SIG = re.compile(r"^Signal ([A-Z]{5}-\d{1,2}):", re.M)


def answer(text: str, truth: dict[str, float]) -> tuple[str, int, int]:
    """Scores each signal by a hidden truth; the high anchor 95, the low 5; the merge orders by the truth."""
    pids = SIG.findall(text)
    score = {p: 95.0 if p == HIGH else 5.0 if p == LOW else truth[p] for p in pids}
    ranked = sorted(pids, key=lambda p: (-score[p], p))
    if '"signals"' in text:
        rows = [{"signal": p, "score": score[p], "rank": ranked.index(p) + 1} for p in pids]
        return json.dumps({"signals": rows}), 30000, 400
    return json.dumps({"order": ranked}), 50000, 300


class Fake:
    """FORUM's single calls in miniature: the same call id again returns its answer and costs nothing."""

    def __init__(self, truth: dict[str, float], garbage: int = 0, subscription: bool = False, available: bool = True,
                 unsent: int = 0, lost: int = 0, usd_per_m: float = 3.6):
        self.truth, self.garbage, self.unsent, self.lost = truth, garbage, unsent, lost
        self.subscription, self.available, self.usd_per_m = subscription, available, usd_per_m
        self.answers: dict[str, Reply] = {}
        self.calls = 0

    def describe(self, provider, model):
        return {"model": f"{provider}/{model}", "available": self.available, "images": True, "pictures": 42,
                "maxTokens": 8000, "usdPerM": self.usd_per_m, "subscription": self.subscription}

    def send(self, model, system, parts, max_tokens, *, provider, call_id):
        if call_id in self.answers:
            return self.answers[call_id]
        if self.unsent:
            self.unsent -= 1
            raise ProviderError("FORUM refused the call: the daily cap", sent=False)
        self.calls += 1
        if self.lost:
            self.lost -= 1
            raise ProviderError("no model process took the call in time", sent=True)
        if self.garbage:
            self.garbage -= 1
            reply = Reply("Sure! Here is my ranking.", 30000, 10, call_id)
        else:
            reply = Reply(*answer("\n".join(p.text for p in parts if isinstance(p, Text)), self.truth), call_id,
                          forum_usd=0.01)
        self.answers[call_id] = reply
        return reply


def _pid(i: int) -> str:
    return "".join(chr(66 + (i // 20 ** k) % 20) for k in range(5)) + "-1"


@pytest.fixture
def world(tmp_path):
    d = tmp_path / "cache" / "dossiers" / "m5" / "dev" / "abc"
    d.mkdir(parents=True)
    pool = [_pid(i) for i in range(70)]
    truth = {p: 10 + 80 * i / 69 for i, p in enumerate(pool)}  # the later, the better
    for p in pool:
        (d / f"{p}.md").write_text(f"# Signal {p}\n", encoding="utf-8")
        (d / f"{p}.jpg").write_bytes(jpeg(p))
    a = tmp_path / "anchors"
    a.mkdir()
    for p in (HIGH, LOW):
        (a / f"{p}.md").write_text(f"# Signal {p}\n", encoding="utf-8")
        (a / f"{p}.jpg").write_bytes(jpeg(p))
    cfgdir = tmp_path / "config"
    cfgdir.mkdir()
    (cfgdir / "seed.toml").write_text("master_seed = 12345\n")
    (cfgdir / "prices.toml").write_text(
        '[[price]]\nprovider = "anthropic"\nmodel = "cheap-1"\nusd_per_mtok_in = 2.0\nusd_per_mtok_out = 10.0\n'
        'image_tokens_max = 1700\nsource = "hand-written for the tests"\nas_of = "2026-12-16"\n')

    def config(cap: float = 5.0, dossier_batch: str = "dev", **kw) -> b.RunConfig:
        other = d.parent.parent / dossier_batch
        if not other.exists():  # the same dossiers under another batch's name
            other.mkdir()
            (other / "abc").symlink_to(d)
        text = (f'run = "t1"\nmethod = "m5"\ndossier_batch = "{dossier_batch}"\ntemplate = "abc"\nseed_config = "seed.toml"\n'
                f'provider = "anthropic"\nmodel = "cheap-1"\nroom = "transit-b"\nprices = "prices.toml"\n'
                f'cap_usd = {cap}\n' + "".join(f"{k} = {v}\n" for k, v in kw.items())
                + f'[anchors]\nhigh = "{a / f"{HIGH}.md"}"\nlow = "{a / f"{LOW}.md"}"\n')
        (cfgdir / "arm-b.toml").write_text(text)
        return b.RunConfig.load(cfgdir / "arm-b.toml")

    return {"cache": tmp_path / "cache", "pool": pool, "truth": truth, "config": config, "tmp": tmp_path}


def quiet(*_):
    pass


def test_a_run_ranks_the_pool_and_resumes_without_a_call(world):
    fake = Fake(world["truth"])
    out = b.ArmB(world["config"](), world["cache"], fake, log=quiet).run()
    assert out["candidates"] == 70 and out["calls"] == 5 and fake.calls == 5  # four groups of 17 or 18, one merge
    store = RecordStore(world["cache"] / "records")
    rec = store.get("Ranking", "B/m5/dev/abc").payload
    assert rec["order"] == sorted(world["pool"], key=lambda p: -world["truth"][p]) and rec["pool"] == 70
    calls = [r.payload for r in store.records("ArmBCall")]
    assert {c["tag"] for c in calls} == {"arm-b"} and [c["images"] for c in calls][-1] == 40
    assert all(c["forum_usd"] == 0.01 and c["call_id"].startswith("tsb-") for c in calls)
    assert abs(sum(c["usd"] for c in calls) - out["spent_usd"]) < 1e-3
    again = Fake(world["truth"])
    assert b.ArmB(world["config"](), world["cache"], again, log=quiet).run()["record"] == "exists"
    assert again.calls == 0


def test_a_sample_of_the_dossiers_is_the_pool(world):
    out = b.ArmB(world["config"](pool_sample=30), world["cache"], Fake(world["truth"]), log=quiet).run()
    assert out["candidates"] == 30
    plan = RecordStore(world["cache"] / "records").get("ArmBPlan", "B/t1").payload
    assert plan["dossiers"] == 70 and plan["pool_sample"] == 30 and len(sum(plan["groups"], [])) == 30
    with pytest.raises(ValueError, match="pool_sample"):
        world["config"](pool_sample=199)


def test_a_run_of_another_model_sees_what_the_first_saw(world):
    b.ArmB(world["config"](), world["cache"], Fake(world["truth"]), log=quiet).run()
    cfg = world["config"](seed_run='"t1"')
    other = b.RunConfig(**{**cfg.__dict__, "run": "t1-other"})
    out = b.ArmB(other, world["cache"], Fake(world["truth"]), log=quiet).run()
    store = RecordStore(world["cache"] / "records")
    assert out["ranking"] == "B/m5/dev/abc/t1-other" and store.get("Ranking", "B/m5/dev/abc") is not None
    first, second = (store.get("ArmBPlan", k).payload for k in ("B/t1", "B/t1-other"))
    assert first["groups"] == second["groups"] and first["pool_digest"] == second["pool_digest"]
    shown = {r.payload["run"]: r.payload["shown"] for r in store.records("ArmBGroup") if r.payload["group"] == 0}
    assert shown["t1"] == shown["t1-other"]


def test_an_answer_fetched_again_after_a_crash_is_booked_once(world, monkeypatch):
    fake = Fake(world["truth"])
    arm = b.ArmB(world["config"](), world["cache"], fake, log=quiet)
    real = arm.store.put

    def crash(type_, key, payload, **kw):
        if type_ == "ArmBGroup":
            raise KeyboardInterrupt("killed after the call was booked")
        return real(type_, key, payload, **kw)

    monkeypatch.setattr(arm.store, "put", crash)
    with pytest.raises(KeyboardInterrupt):
        arm.run()
    assert fake.calls == 1
    out = b.ArmB(world["config"](), world["cache"], fake, log=quiet).run()
    assert fake.calls == 5 and out["calls"] == 5  # the first group's answer fetched again under its id, not paid again


def test_an_unparseable_answer_is_asked_again_once(world):
    fake = Fake(world["truth"], garbage=1)
    out = b.ArmB(world["config"](), world["cache"], fake, log=quiet).run()
    assert out["calls"] == 6 and fake.calls == 6
    other = RecordStore(world["cache"].parent / "r2")
    with pytest.raises(b.ArmBError, match="two attempts"):
        b.ArmB(world["config"](), world["cache"], Fake(world["truth"], garbage=2), store=other, log=quiet).run()
    fresh = Fake(world["truth"])  # a resume asks anew, under new ids
    assert b.ArmB(world["config"](), world["cache"], fresh, store=other, log=quiet).run()["calls"] == 7
    assert fresh.calls == 5


def test_a_call_sent_without_an_answer_is_booked_at_its_worst_case(world):
    fake = Fake(world["truth"], lost=1)
    out = b.ArmB(world["config"](), world["cache"], fake, log=quiet).run()
    calls = [r.payload for r in RecordStore(world["cache"] / "records").records("ArmBCall")]
    assert out["calls"] == 6 and calls[0]["estimated"] and calls[0]["usd"] == calls[0]["worst_usd"] > 0
    assert len({c["call_id"] for c in calls}) == 6


def test_the_cap_stops_a_run_before_the_call_and_a_larger_one_resumes(world):
    arm = b.ArmB(world["config"](cap=0.2), world["cache"], Fake(world["truth"]), log=quiet)
    worst = arm.estimate()
    assert worst["calls"] == 5 and worst["worst_usd_without_retries"] > 0.2
    assert worst["forum_daily_cap_usd_without_retries"] >= 0.05  # FORUM: whole cents, at least one a call
    with pytest.raises(CapReached):
        arm.run()
    assert arm.ledger.spent <= 0.2
    done = len(arm.ledger.calls)
    fake = Fake(world["truth"])
    out = b.ArmB(world["config"](cap=5.0), world["cache"], fake, log=quiet).run()
    assert fake.calls == 5 - done and out["calls"] == 5


def test_another_plan_under_the_same_run_stops(world):
    b.ArmB(world["config"](), world["cache"], Fake(world["truth"]), log=quiet).run()
    with pytest.raises(DigestConflict):
        b.ArmB(world["config"](group_size=10), world["cache"], Fake(world["truth"]), log=quiet).run()


def test_the_price_table_needs_its_source(tmp_path):
    p = tmp_path / "p.toml"
    p.write_text('[[price]]\nprovider = "openai"\nmodel = "x"\nusd_per_mtok_in = 1\nusd_per_mtok_out = 2\n'
                 'image_tokens_max = 100\n')
    with pytest.raises(ValueError, match="source"):
        read_prices(p, "openai", "x")


def test_the_ledger_prices_the_prompt_cache_as_the_provider_bills_it():
    prices = Path(__file__).resolve().parents[1] / "config" / "prices-arm-b.toml"
    opus = read_prices(prices, "anthropic", "claude-opus-5-5")
    # FORUM's costUsd of an Opus 5.5 group of dev-k5-1-opus: a cache write of 35,671 tokens, 4 plain, 625 out
    write = {"input": 4, "cacheWrite": 35671, "cacheRead": 0, "output": 625}
    assert opus.cost_of(write, 35675, 625) == pytest.approx(0.190871, abs=1e-6)
    sonnet = read_prices(prices, "anthropic", "claude-sonnet-5-5")
    read = {"input": 4, "cacheWrite": 0, "cacheRead": 35671, "output": 538}
    assert sonnet.cost_of(read, 35675, 538) == pytest.approx(0.0089551, abs=1e-6)
    assert opus.cost_of({}, 1000, 10) == pytest.approx(0.0042)  # no split given: all input at the input price
    assert opus.cost(1000, 10) == pytest.approx(0.0052)  # the worst case takes the dearer cache write
    old = b.Price("anthropic", "claude-opus-5-5", 4.0, 20.0, 1700, "s", "d")  # frozen before the cache rates
    assert old.cost_of(write, 35675, 625) == pytest.approx(35675 * 4e-6 + 625 * 20e-6)


def test_the_price_table_is_held_to_forums_list_price_and_frozen(world):
    with pytest.raises(b.ArmBError, match="stale table"):
        b.ArmB(world["config"](), world["cache"], Fake(world["truth"], usd_per_m=1.0), log=quiet)
    arm = b.ArmB(world["config"](), world["cache"], Fake(world["truth"]), log=quiet)
    assert (arm.ledger.price.usd_per_mtok_in, arm.ledger.price.source) == (2.0, "hand-written for the tests")
    arm.run()
    later = b.ArmB(world["config"](), world["cache"], Fake(world["truth"], usd_per_m=1.0), log=quiet)
    assert later.ledger.price.as_of == "2026-12-16"  # frozen in the plan: a later list price changes nothing


def test_a_subscription_is_allowed_with_a_notice_and_recorded(world):
    fake = Fake(world["truth"], subscription=True)
    arm = b.ArmB(world["config"](), world["cache"], fake, log=quiet)
    assert "subscription" in arm.notice() and "not billed per token" in arm.notice()
    assert arm.estimate()["access"]["subscription"] is True
    arm.run()
    store = RecordStore(world["cache"] / "records")
    assert store.get("ArmBPlan", "B/t1").payload["access"] == {"type": "forum", "subscription": True}
    assert all(r.payload["subscription"] for r in store.records("ArmBCall"))
    assert b.ArmB(world["config"](), world["cache"], Fake(world["truth"]), log=quiet).notice() is None


def test_a_resume_on_another_kind_of_access_stops(world):
    arm = b.ArmB(world["config"](cap=0.2), world["cache"], Fake(world["truth"]), log=quiet)
    with pytest.raises(CapReached):
        arm.run()
    with pytest.raises(DigestConflict):
        b.ArmB(world["config"](), world["cache"], Fake(world["truth"], subscription=True), log=quiet).run()


def test_a_model_forum_does_not_offer_or_a_refused_call_books_nothing(world):
    arm = b.ArmB(world["config"](), world["cache"], Fake(world["truth"], available=False), log=quiet)
    assert "FORUM offers no anthropic/cheap-1" in arm.notice()
    with pytest.raises(b.ArmBError, match="offers no"):
        arm.run()
    with pytest.raises(b.ArmBError, match="daily cap"):
        b.ArmB(world["config"](), world["cache"], Fake(world["truth"], unsent=1), log=quiet).run()
    assert not list(RecordStore(world["cache"] / "records").records("ArmBCall"))


# the FORUM model against a fake FORUM ---------------------------------------------------------------------------------
class ModelForum(FakeForum):
    """The fake FORUM of the batch's tests with the three tools of single calls; a call is pending on its first
    result and done on the second."""

    def __init__(self, files, truth, **kw):
        super().__init__(files, **kw)
        self.truth = truth
        self.single: dict[str, dict] = {}
        self.started = 0

    def handle(self, name, a):
        if name == "forum_model_info":
            return ok({"model": a["model"], "available": True, "images": True, "usdPerM": 3.6, "subscription": False,
                       "pictures": 42, "maxTokens": 8000})
        if name == "forum_room_create":
            if a["room"] not in self.rooms:
                self.room(a["room"], "none", "none")
            return ok({"room": a["room"], "role": "owner", "existed": True})
        if name == "forum_model_call":
            t = self.tasks.get(a["task"])
            if t is None or t["room"] != a["room"]:
                return tool_error("Unknown plan task")
            missing = [x for x in a["pictures"] if x not in t["images"]]
            if missing:
                return tool_error(f"Not pictures of this task: {missing[0]}")
            if a["callId"] in self.single:
                return ok({"callId": a["callId"], "worstUsd": 0.27, "subscription": False, "existed": True})
            self.started += 1
            self.single[a["callId"]] = {"args": a, "polled": 0}
            return ok({"callId": a["callId"], "worstUsd": 0.27, "subscription": False, "existed": False})
        if name == "forum_model_result":
            c = self.single.get(a["callId"])
            if c is None:
                return tool_error("No such call")
            c["polled"] += 1
            if c["polled"] == 1:
                return ok({"callId": a["callId"], "state": "pending"})
            text, tin, tout = answer(c["args"]["prompt"], self.truth)
            return ok({"callId": a["callId"], "state": "done", "ok": True, "text": text, "model": c["args"]["model"],
                       "usage": {"input": tin - 100, "output": tout, "cacheRead": 100, "cacheWrite": 0, "total": tin + tout,
                                 "costUsd": 0.02}, "subscription": False})
        return super().handle(name, a)


@pytest.fixture
def forum(world):
    files = FakeFiles("ws1")
    files.mkdir("transit/in")
    fake = ModelForum(files, world["truth"], report=lambda band, task: "", clock=lambda: 0.0)
    fake.room("transit-b", "transit/in", "transit/out")
    servers = FakeServers(fake, files)
    http = httpx.Client(transport=httpx.MockTransport(servers))
    client = McpClient("https://forum.test/api/mcp", StaticTokens("t"), client=http)
    return {"fake": fake, "servers": servers,
            "model": lambda: ForumModel(client, "transit-b", "arm B t1", wait_s=0, log=quiet)}


def test_the_forum_model_adds_the_pictures_once_and_marks_their_places(forum):
    m = forum["model"]()
    parts = [Text('Give "signals" for:'), Text(f"Signal {HIGH}:"), Image(jpeg(HIGH), HIGH), Text(f"Signal {LOW}:"),
             Image(jpeg(LOW), LOW)]
    reply = m.send("cheap-1", "sys", parts, 100, provider="anthropic", call_id="tsb-0001")
    assert json.loads(reply.text)["signals"][0]["signal"] == HIGH
    assert (reply.tokens_in, reply.forum_usd, reply.request_id) == (30000, 0.02, "tsb-0001")
    fake = forum["fake"]
    task = fake.tasks["t1"]
    assert task["name"] == "arm B t1" and task["args"]["pictures"] == "view" and task["args"]["describe"] == "none"
    sent = fake.single["tsb-0001"]["args"]
    assert sent["model"] == "anthropic/cheap-1" and sent["system"] == "sys" and sent["maxTokens"] == 100
    assert [task["images"][i]["name"] for i in sent["pictures"]] == [f"{HIGH}.jpg", f"{LOW}.jpg"]
    assert f"[picture 1: the sheet of Signal {HIGH}]" in sent["prompt"]
    adds = forum["servers"].calls["forum_image_add"]
    m.send("cheap-1", "sys", parts, 100, provider="anthropic", call_id="tsb-0002")
    assert forum["servers"].calls["forum_image_add"] == adds == 2 and forum["servers"].calls["forum_task_create"] == 1


def test_a_lost_reply_to_the_start_starts_one_call(forum):
    forum["servers"].faults[("forum_model_call", 1)] = "after"
    m = forum["model"]()
    m.send("cheap-1", "sys", [Text('"signals"'), Text(f"Signal {HIGH}:"), Image(jpeg(HIGH), HIGH)], 10,
           provider="anthropic", call_id="tsb-lost-1")
    assert forum["fake"].started == 1 and forum["servers"].calls["forum_model_call"] == 2


def test_a_refusal_before_the_start_is_not_sent(forum):
    m = forum["model"]()
    with pytest.raises(ProviderError) as e:
        m.send("cheap-1", "s", [Text("x"), Image(b"1", "A"), Image(b"1", "B")], 10, provider="p", call_id="tsb-dup1")
    assert e.value.sent is False and "twice" in str(e.value)


def test_a_whole_run_through_the_forum_model(world, forum):
    out = b.ArmB(world["config"](pool_sample=40), world["cache"], forum["model"](), log=quiet).run()
    assert out["candidates"] == 40 and out["calls"] == 3
    fake = forum["fake"]
    assert fake.started == 3 and len(fake.tasks["t1"]["images"]) == 42
    rec = RecordStore(world["cache"] / "records").get("Ranking", "B/m5/dev/abc").payload
    assert rec["order"] == sorted(rec["order"], key=lambda p: -world["truth"][p])


def test_a_phase2_run_is_held_to_the_comparisons_cap(world):
    """R-B2: a run on a Phase 2 batch needs the frozen rate, books its check, and stops before a call that the
    comparison's cap cannot hold; a development batch is never counted."""
    from transitsieve.phase2 import budget
    store = RecordStore(world["cache"] / "records")
    fake = Fake(world["truth"])
    with pytest.raises(budget.BudgetStop, match="no frozen EUR-USD rate"):
        b.ArmB(world["config"](dossier_batch="p2-1"), world["cache"], fake, log=quiet).run()
    assert fake.calls == 0 and [r.key for r in store.records(budget.STOP)] == ["B/p2-1/0"]
    budget.set_rate(store, 1.10, "2026-12-18")
    store.put("JournalStep", "c-other/freeze/intent", {"config": {"batch": "c-other", "dossier_batch": "p2-2",
                                                                  "budget_usd": 64.0}})
    store.put("JournalStep", "c-other/run/intent", {"task": "x"})  # an arm C run of 64 USD started
    with pytest.raises(budget.BudgetStop, match="the comparison's cap"):  # 64 + 5 > 66
        b.ArmB(world["config"](dossier_batch="p2-1"), world["cache"], fake, log=quiet).run()
    assert fake.calls == 0
    out = b.ArmB(world["config"](cap=2.0, dossier_batch="p2-1"), world["cache"], fake, log=quiet).run()
    check = store.get(budget.CHECK, "B/p2-1/0").payload
    assert check["cap_usd"] == 66.0 and check["spent_usd"] == 64.0 and check["reserve_usd"] == 2.0
    assert budget.spent(store).arm_b == {"B/t1": pytest.approx(out["spent_usd"], abs=1e-3)}


def test_a_phase2_run_refuses_a_subscription(world):
    from transitsieve.phase2 import budget
    store = RecordStore(world["cache"] / "records")
    budget.set_rate(store, 1.10, "2026-12-18")
    fake = Fake(world["truth"], subscription=True)
    with pytest.raises(b.ArmBError, match="API key"):
        b.ArmB(world["config"](dossier_batch="p2-1"), world["cache"], fake, log=quiet).run()
    assert fake.calls == 0


def test_the_phase2_run_file_is_the_preregistered_one():
    """R-B1: one run file for every Phase 2 batch, Opus with the development comparison's anchors."""
    path = Path(__file__).resolve().parents[1] / "config" / "arm-b-p2.toml"
    cfg = b.RunConfig.load(path, "p2-3")
    assert (cfg.run, cfg.dossier_batch, cfg.task_name) == ("b-p2-3", "p2-3", "arm B p2-3")
    assert (cfg.provider, cfg.model, cfg.method, cfg.template) == ("anthropic", "claude-opus-5-5", "kepler-5",
                                                                   "0f5b80c54dd3")
    assert (cfg.group_size, cfg.merge_size, cfg.pool_sample, cfg.cap_usd) == (20, 40, 198, 4.0)
    assert cfg.anchor_high.name == "NFBLH-1.md" and cfg.anchor_low.name == "TGRPP-1.md"
    assert cfg.ranking_key == "B/kepler-5/p2-3/0f5b80c54dd3"
    with pytest.raises(ValueError, match="needs --batch"):
        b.RunConfig.load(path)
    with pytest.raises(ValueError, match="Phase 2 batches only"):
        b.RunConfig.load(path, "dev-k5")
