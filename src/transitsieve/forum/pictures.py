"""Pictures of a FORUM task, added by content-derived IDs and read back (implementation plan T7 and T8).

A picture's ID is derived from its bytes (`image_id`), so adding the same picture again adds nothing, and a reply that
got lost is settled by reading the task's pictures back: what is missing or differs is added once more, then a second
readback decides. The batch (T8) and arm B (T7) share this.
"""

from __future__ import annotations

import base64
import hashlib
from collections.abc import Callable
from typing import Any

from .mcp import LostReply, McpClient


class PictureError(Exception):
    pass


def image_id(sha: str) -> str:
    return f"s-{sha[:32]}"


def picture(name: str, jpeg: bytes) -> dict[str, Any]:
    sha = hashlib.sha256(jpeg).hexdigest()
    return {"imageId": image_id(sha), "name": name, "sha256": sha, "bytes": len(jpeg)}


def held(forum: McpClient, room: str, task: str) -> dict[str, dict]:
    first = forum.call("forum_task_images", {"room": room, "task": task})
    return {x["imageId"]: x for x in first.get("images", [])}


def ensure(forum: McpClient, room: str, task: str, want: dict[str, dict], data: Callable[[str], bytes], *,
           log: Callable[[Any], None] = lambda _: None, only: bool = False) -> dict[str, dict]:
    """Every picture of `want` (`key -> picture(...)`) held by the task with its bytes; `data(key)` gives the bytes.
    With `only`, a task that holds other pictures as well is refused. Returns the task's pictures."""

    def add(key: str) -> None:
        pic = want[key]
        try:
            forum.call("forum_image_add", {"room": room, "task": task, "imageId": pic["imageId"], "name": pic["name"],
                                           "data": base64.b64encode(data(key)).decode()})
        except LostReply as e:  # the same ID and bytes again add nothing; the readback decides
            log({"picture": key, "add": repr(e)[:200]})

    have = held(forum, room, task)
    for key, pic in want.items():
        if pic["imageId"] not in have:
            add(key)
    for attempt in (1, 2):
        have = held(forum, room, task)
        bad = [k for k, pic in want.items()
               if (h := have.get(pic["imageId"])) is None or h.get("sha256") != pic["sha256"] or h.get("bytes") != pic["bytes"]]
        if not bad:
            break
        if attempt == 2:
            raise PictureError(f"pictures missing or damaged after healing: {bad[:5]}")
        for k in bad:  # heal: the same ID and bytes
            add(k)
    if only:
        extra = sorted(set(have) - {p["imageId"] for p in want.values()})
        if extra:
            raise PictureError(f"the task holds pictures that are not the batch's: {extra[:5]}")
    return have
