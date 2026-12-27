"""Arm B's model: FORUM's model process over MCP (implementation plan T7), so arm B and arm C reach their models
through the same layer and the same access, chosen on FORUM's page.

- `describe` is `forum_model_info`: whether the signed-in person may call the model (an administrator through the
  installation's access, anyone else through their own key), whether it takes pictures, its blended list price and
  whether the access is a subscription's sign-in.
- `send` adds the call's pictures to arm B's task in the room (the room and the task made on the first call where
  they are missing; content-derived IDs, read back, `forum/pictures.py`),
  then `forum_model_call` with the prompt as one text and the pictures in their order, then `forum_model_result` until
  the answer is there. FORUM sends the text first and the pictures after it, unlabelled, so the text marks the place of
  every picture (`[picture 3: the sheet of Signal ABCDE-1]`) and says that they follow in that order.
- The call's id is the caller's: the same id again returns the call it started and FORUM books it once against the
  connection's daily cap; a reply that got lost is asked again under the same id.

A refusal before the call started (no access, the daily cap, a picture refused) is `ProviderError(sent=False)`; a call
that started and gave no answer (the model failed, no model process took it in time, no answer within the patience)
is `ProviderError(sent=True)`, booked at its worst case by the ledger.
"""

from __future__ import annotations

import math
import time
from collections.abc import Callable
from typing import Any

from ..forum import pictures
from ..forum.mcp import LostReply, McpClient, ToolError
from .model import Image, Part, ProviderError, Reply, Text

# FORUM's bounds of one call (codemode-forum/server/direct.ts)
SYSTEM_CHARS, PROMPT_CHARS, PICTURES, MAX_TOKENS = 4_000, 40_000, 42, 8_000
TASK_PICTURES = 200


def forum_worst_usd(usd_per_m: float, chars: int, n_pictures: int, max_tokens: int) -> float:
    """What FORUM books against the connection's daily cap for one call: its worst case in whole cents, at least one
    (direct.ts `worstUsd` and hub.ts `directStart`)."""
    tokens_in = math.ceil(chars / 3) + n_pictures * 1800 + 64
    worst = round(((tokens_in * 1.25 + max_tokens * 5) * usd_per_m) / 1e6, 6)
    return max(0.01, math.ceil(worst * 100) / 100)


def flatten(parts: list[Part]) -> tuple[str, list[Image]]:
    """The prompt as one text with the place of every picture marked, and the pictures in that order."""
    lines: list[str] = []
    images: list[Image] = []
    for p in parts:
        if isinstance(p, Text):
            lines.append(p.text)
        else:
            images.append(p)
            lines.append(f"[picture {len(images)}" + (f": the sheet of Signal {p.label}" if p.label else "") + "]")
    if images:
        lines.insert(0, f"{len(images)} pictures are attached after this text, in the order of the [picture n] marks "
                        "below.")
    return "\n\n".join(lines), images


class ForumModel:
    def __init__(self, forum: McpClient, room: str, task_name: str, *, wait_s: int = 25, patience_s: float = 1800.0,
                 log: Callable[[Any], None] = print, clock: Callable[[], float] = time.monotonic):
        self.forum, self.room, self.task_name = forum, room, task_name
        self.wait_s, self.patience_s, self.log, self.clock = wait_s, patience_s, log, clock
        self.task: str | None = None

    def describe(self, provider: str, model: str) -> dict[str, Any]:
        try:
            return self.forum.call("forum_model_info", {"model": f"{provider}/{model}"})
        except (ToolError, LostReply) as e:
            raise ProviderError(f"FORUM: {e}", sent=False) from e

    # arm B's task: the holder of its pictures, never run ------------------------------------------------------------
    def _find(self) -> str | None:
        room = self.forum.call("forum_room", {"room": self.room})
        found = [t["task"] for t in room.get("tasks", []) if t.get("name") == self.task_name]
        if len(found) > 1:
            raise ProviderError(f"{len(found)} tasks named {self.task_name!r} in {self.room}: keep one", sent=False)
        return found[0] if found else None

    def task_id(self) -> str:
        if self.task is None:
            try:
                self.forum.call("forum_room_create", {"room": self.room})  # the person's own room: kept as it is
                self.task = self._find()
                if self.task is None:
                    try:
                        self.task = self.forum.call("forum_task_create", {
                            "room": self.room, "kind": "document", "name": self.task_name, "lang": "en",
                            "brief": "The plot sheets arm B of transitsieve sends to one model in single calls "
                                     "(forum_model_call). Not for a run.",
                            "pictures": "view", "describe": "none"})["task"]
                    except LostReply:  # created or not: the room decides
                        self.task = self._find()
                        if self.task is None:
                            raise ProviderError(f"the task {self.task_name!r} could not be created", sent=False)
            except (ToolError, LostReply) as e:
                raise ProviderError(f"FORUM, room {self.room}: {e}", sent=False) from e
        return self.task

    # one call -------------------------------------------------------------------------------------------------------
    def send(self, model: str, system: str, parts: list[Part], max_tokens: int, *, provider: str,
             call_id: str) -> Reply:
        prompt, images = flatten(parts)
        if len(images) > PICTURES or len(system) > SYSTEM_CHARS or len(prompt) > PROMPT_CHARS or max_tokens > MAX_TOKENS:
            raise ProviderError(f"the call exceeds FORUM's bounds: {len(images)} pictures (at most {PICTURES}), "
                                f"{len(prompt)} characters (at most {PROMPT_CHARS}), {max_tokens} tokens", sent=False)
        want = {img.label or str(i): pictures.picture(f"{img.label or i}.jpg", img.jpeg) for i, img in enumerate(images)}
        ids = [p["imageId"] for p in want.values()]
        if len(set(ids)) != len(ids):
            raise ProviderError("one picture twice in a call", sent=False)
        task = self.task_id()
        jpegs = {img.label or str(i): img.jpeg for i, img in enumerate(images)}
        try:
            have = pictures.ensure(self.forum, self.room, task, want, jpegs.__getitem__,
                                   log=lambda e: self.log({"arm_b": call_id, **e}))
        except (pictures.PictureError, ToolError, LostReply) as e:
            raise ProviderError(f"the pictures of {call_id}: {e}", sent=False) from e
        if len(have) > TASK_PICTURES:
            raise ProviderError(f"the task holds {len(have)} pictures, more than {TASK_PICTURES}", sent=False)
        args = {"room": self.room, "task": task, "callId": call_id, "model": f"{provider}/{model}", "system": system,
                "prompt": prompt, "pictures": ids, "maxTokens": max_tokens}
        try:
            try:
                self.forum.call("forum_model_call", args)
            except LostReply:  # the same id again starts nothing new
                self.forum.call("forum_model_call", args)
        except ToolError as e:
            raise ProviderError(f"FORUM refused the call: {e}", sent=False) from e
        except LostReply as e:
            raise ProviderError(f"FORUM: no answer to the start of {call_id}: {e}", sent=True) from e
        return self._result(call_id)

    def _result(self, call_id: str) -> Reply:
        until = self.clock() + self.patience_s
        while True:
            try:
                r = self.forum.call("forum_model_result", {"room": self.room, "callId": call_id,
                                                           "waitSeconds": self.wait_s})
            except LostReply as e:
                r = {"state": "pending", "lost_reply": str(e)}
            except ToolError as e:
                raise ProviderError(f"FORUM: {e}", sent=True) from e
            state = r.get("state")
            if state == "done":
                if not r.get("ok"):
                    raise ProviderError(f"the model failed: {r.get('error')}", sent=True)
                u = r.get("usage") or {}
                tin = int(u.get("input", 0)) + int(u.get("cacheRead", 0)) + int(u.get("cacheWrite", 0))
                if not r.get("text"):
                    raise ProviderError("no text in the answer", sent=True)
                cost = u.get("costUsd")
                return Reply(r["text"], tin, int(u.get("output", 0)), call_id, "", u,
                             float(cost) if isinstance(cost, (int, float)) else None, str(r.get("model") or ""))
            if state == "lost":
                raise ProviderError("no model process took the call in time", sent=True)
            if self.clock() >= until:
                raise ProviderError(f"no answer within {self.patience_s:.0f} s", sent=True)
