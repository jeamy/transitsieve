"""Arm B (T7): the provider clients against answers in each provider's documented shape (written by hand until a first
real call replaces them), the groups, the calibration and the merge with a fake model, the retry, the resume and the
cap that stops a run."""

import json
import re
from pathlib import Path

import httpx
import pytest

from transitsieve.arms import b
from transitsieve.arms.ledger import CapReached, read_prices
from transitsieve.arms.providers import Anthropic, Google, Image, OpenAI, ProviderError, Reply, Text, client
from transitsieve.records import RecordStore

JPEG = b"\xff\xd8\xff\xe0fake\xff\xd9"


# the clients ----------------------------------------------------------------------------------------------------------
def _transport(reply: dict, seen: list, status: int = 200, headers: dict | None = None):
    def handle(req: httpx.Request) -> httpx.Response:
        seen.append(req)
        return httpx.Response(status, json=reply, headers=headers or {})
    return httpx.Client(transport=httpx.MockTransport(handle))


PARTS = [Text("Signal AAAAA-1:"), Image(JPEG, "AAAAA-1")]


def test_anthropic_request_and_reply():
    seen: list = []
    reply = {"id": "msg_1", "type": "message", "role": "assistant", "stop_reason": "end_turn",
             "content": [{"type": "text", "text": '{"order": []}'}],
             "usage": {"input_tokens": 1500, "cache_read_input_tokens": 100, "output_tokens": 40}}
    c = Anthropic("k", http=_transport(reply, seen, headers={"request-id": "req_9"}))
    r = c.send("m", "sys", PARTS, 100)
    body = json.loads(seen[0].content)
    assert seen[0].url.path == "/v1/messages" and seen[0].headers["x-api-key"] == "k"
    assert body["system"] == "sys" and body["max_tokens"] == 100
    assert body["messages"][0]["content"][1]["source"]["media_type"] == "image/jpeg"
    assert (r.text, r.tokens_in, r.tokens_out, r.request_id, r.stop) == ('{"order": []}', 1600, 40, "req_9", "end_turn")


def test_openai_request_and_reply():
    seen: list = []
    reply = {"id": "resp_1", "status": "completed", "output": [
        {"type": "reasoning", "summary": []},
        {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "x"}]}],
        "usage": {"input_tokens": 900, "output_tokens": 12}}
    r = OpenAI("k", http=_transport(reply, seen)).send("m", "sys", PARTS, 50)
    body = json.loads(seen[0].content)
    assert seen[0].url.path == "/v1/responses" and seen[0].headers["authorization"] == "Bearer k"
    assert body["instructions"] == "sys" and body["max_output_tokens"] == 50
    assert body["input"][0]["content"][1]["image_url"].startswith("data:image/jpeg;base64,")
    assert (r.text, r.tokens_in, r.tokens_out, r.request_id) == ("x", 900, 12, "resp_1")


def test_google_request_and_reply_counts_thoughts_as_output():
    seen: list = []
    reply = {"responseId": "g1", "candidates": [{"finishReason": "STOP", "content": {"role": "model", "parts": [
        {"text": "thinking", "thought": True}, {"text": "y"}]}}],
        "usageMetadata": {"promptTokenCount": 700, "candidatesTokenCount": 5, "thoughtsTokenCount": 30}}
    r = Google("k", http=_transport(reply, seen)).send("gem", "sys", PARTS, 50)
    body = json.loads(seen[0].content)
    assert seen[0].url.path == "/v1beta/models/gem:generateContent" and seen[0].headers["x-goog-api-key"] == "k"
    assert body["contents"][0]["parts"][1]["inline_data"]["mime_type"] == "image/jpeg"
    assert (r.text, r.tokens_in, r.tokens_out, r.stop) == ("y", 700, 35, "STOP")


def test_an_http_error_or_an_empty_answer_is_a_provider_error():
    with pytest.raises(ProviderError) as e:
        client("anthropic", "k", http=_transport({"error": {}}, [], status=429)).send("m", "s", PARTS, 10)
    assert e.value.status == 429
    with pytest.raises(ProviderError, match="no text"):
        OpenAI.parse({"status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"}, "output": []})
    with pytest.raises(ValueError):
        client("mistral", "k")


# the pieces -----------------------------------------------------------------------------------------------------------
def test_groups_are_seeded_balanced_and_cover_the_pool():
    pool = [f"P{chr(65 + i // 26)}{chr(65 + i % 26)}AA-1" for i in range(45)]
    g = b.groups_of(pool, 7, "r1", 20)
    assert [len(x) for x in g] == [15, 15, 15] and sorted(sum(g, [])) == sorted(pool)
    assert g == b.groups_of(list(reversed(pool)), 7, "r1", 20)
    assert g != b.groups_of(pool, 7, "r2", 20)


def test_a_group_answer_must_hold_every_signal_once():
    pids = ["AAAAA-1", "BBBBB-1"]
    ok = '```json\n{"signals": [{"signal": "AAAAA-1", "score": 80, "rank": 1}, ' \
         '{"signal": "BBBBB-1", "score": 20.5, "rank": 2}]}\n```'
    assert b.parse_group(ok, pids) == {"AAAAA-1": (80.0, 1), "BBBBB-1": (20.5, 2)}
    for bad, why in [('{"signals": [{"signal": "AAAAA-1", "score": 80, "rank": 1}]}', "left out"),
                     (ok.replace("BBBBB-1", "CCCCC-1"), "not in the group"),
                     (ok.replace("20.5", "120"), "0 to 100"),
                     (ok.replace('"rank": 2', '"rank": 1'), "ranks"),
                     ("I think AAAAA-1 is best.", "not the JSON")]:
        with pytest.raises(ValueError, match=why):
            b.parse_group(bad, pids)


def test_calibration_by_the_anchors():
    s = {"H": (90.0, 1), "L": (10.0, 3), "X": (50.0, 2)}
    assert b.calibrate(s, "H", "L") == {"X": 0.5}
    with pytest.raises(ValueError, match="not above"):
        b.calibrate({"H": (10.0, 2), "L": (10.0, 1), "X": (5.0, 3)}, "H", "L")


def test_the_key_must_be_declared_metered():
    with pytest.raises(b.ArmBError, match="no"):
        b.metered_key({}, "anthropic")
    with pytest.raises(b.ArmBError, match="metered"):
        b.metered_key({"arm-b": {"provider": "anthropic", "key": "k"}}, "anthropic")
    assert b.metered_key({"arm-b": {"provider": "anthropic", "key": "k", "metered": True}}, "anthropic") == "k"


# a run with a fake model ----------------------------------------------------------------------------------------------
SIG = re.compile(r"^Signal ([A-Z]{5}-\d{1,2}):", re.M)


class Fake:
    """Scores each signal by a hidden truth; the high anchor 95, the low 5; the merge orders by the truth."""
    provider = "anthropic"

    def __init__(self, truth: dict[str, float], garbage: int = 0):
        self.truth, self.garbage, self.calls = truth, garbage, 0

    def send(self, model, system, parts, max_tokens):
        self.calls += 1
        if self.garbage:
            self.garbage -= 1
            return Reply("Sure! Here is my ranking.", 30000, 10)
        pids = [m for p in parts if isinstance(p, Text) for m in SIG.findall(p.text)]
        score = {p: 95.0 if p == "HHHHH-1" else 5.0 if p == "LLLLL-1" else self.truth[p] for p in pids}
        if any('"signals"' in p.text for p in parts if isinstance(p, Text)):
            ranked = sorted(pids, key=lambda p: (-score[p], p))
            rows = [{"signal": p, "score": score[p], "rank": ranked.index(p) + 1} for p in pids]
            return Reply(json.dumps({"signals": rows}), 30000, 400)
        return Reply(json.dumps({"order": sorted(pids, key=lambda p: (-score[p], p))}), 50000, 300)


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
        (d / f"{p}.jpg").write_bytes(JPEG)
    a = tmp_path / "anchors"
    a.mkdir()
    for p in ("HHHHH-1", "LLLLL-1"):
        (a / f"{p}.md").write_text(f"# Signal {p}\n", encoding="utf-8")
        (a / f"{p}.jpg").write_bytes(JPEG)
    cfgdir = tmp_path / "config"
    cfgdir.mkdir()
    (cfgdir / "seed.toml").write_text("master_seed = 12345\n")
    (cfgdir / "prices.toml").write_text(
        '[[price]]\nprovider = "anthropic"\nmodel = "cheap-1"\nusd_per_mtok_in = 1.0\nusd_per_mtok_out = 5.0\n'
        'image_tokens_max = 1700\nsource = "hand-written for the tests"\nas_of = "2026-12-16"\n')

    def config(cap: float = 5.0, **kw) -> b.RunConfig:
        text = (f'run = "t1"\nmethod = "m5"\ndossier_batch = "dev"\ntemplate = "abc"\nseed_config = "seed.toml"\n'
                f'provider = "anthropic"\nmodel = "cheap-1"\nprices = "prices.toml"\ncap_usd = {cap}\n'
                + "".join(f"{k} = {v}\n" for k, v in kw.items())
                + f'[anchors]\nhigh = "{a / "HHHHH-1.md"}"\nlow = "{a / "LLLLL-1.md"}"\n')
        (cfgdir / "arm-b.toml").write_text(text)
        return b.RunConfig.load(cfgdir / "arm-b.toml")

    return {"cache": tmp_path / "cache", "pool": pool, "truth": truth, "config": config}


def test_a_run_ranks_the_pool_and_resumes_without_a_call(world):
    fake = Fake(world["truth"])
    arm = b.ArmB(world["config"](), world["cache"], fake, log=lambda *_: None)
    out = arm.run()
    assert out["candidates"] == 70 and out["calls"] == 5 and fake.calls == 5  # four groups of 17 or 18, one merge
    store = RecordStore(world["cache"] / "records")
    rec = store.get("Ranking", "B/m5/dev/abc").payload
    assert rec["order"] == sorted(world["pool"], key=lambda p: -world["truth"][p])
    calls = [r.payload for r in store.records("ArmBCall")]
    assert {c["tag"] for c in calls} == {"arm-b"} and [c["images"] for c in calls][-1] == 40
    assert abs(sum(c["usd"] for c in calls) - out["spent_usd"]) < 1e-3
    again = Fake(world["truth"])
    assert b.ArmB(world["config"](), world["cache"], again, log=lambda *_: None).run()["record"] == "exists"
    assert again.calls == 0


def test_an_unparseable_answer_is_asked_again_once(world):
    fake = Fake(world["truth"], garbage=1)
    out = b.ArmB(world["config"](), world["cache"], fake, log=lambda *_: None).run()
    assert out["calls"] == 6 and fake.calls == 6
    with pytest.raises(b.ArmBError, match="two attempts"):
        b.ArmB(world["config"](), world["cache"], Fake(world["truth"], garbage=2),
               store=RecordStore(world["cache"].parent / "r2"), log=lambda *_: None).run()


def test_the_cap_stops_a_run_before_the_call_and_a_larger_one_resumes(world):
    arm = b.ArmB(world["config"](cap=0.2), world["cache"], Fake(world["truth"]), log=lambda *_: None)
    worst = arm.estimate()
    assert worst["calls"] == 5 and worst["worst_usd_without_retries"] > 0.2
    with pytest.raises(CapReached):
        arm.run()
    assert arm.ledger.spent <= 0.2
    done = len(arm.ledger.calls)
    fake = Fake(world["truth"])
    out = b.ArmB(world["config"](cap=5.0), world["cache"], fake, log=lambda *_: None).run()
    assert fake.calls == 5 - done and out["calls"] == 5


def test_another_plan_under_the_same_run_stops(world):
    from transitsieve.records.store import DigestConflict

    b.ArmB(world["config"](), world["cache"], Fake(world["truth"]), log=lambda *_: None).run()
    with pytest.raises(DigestConflict):
        b.ArmB(world["config"](group_size=10), world["cache"], Fake(world["truth"]), log=lambda *_: None).run()


def test_the_price_table_needs_its_source(tmp_path):
    p = tmp_path / "p.toml"
    p.write_text('[[price]]\nprovider = "openai"\nmodel = "x"\nusd_per_mtok_in = 1\nusd_per_mtok_out = 2\n'
                 'image_tokens_max = 100\n')
    with pytest.raises(ValueError, match="source"):
        read_prices(p, "openai", "x")
