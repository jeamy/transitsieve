"""A fake FORUM and FILES behind `httpx.MockTransport`, for the orchestrator's tests (implementation plan T8).

It keeps the state the batch touches (FILES folders, rooms with their link, tasks with their workspace copy and
pictures, one run, the document) and answers the MCP 2026-07-28 requests the client sends, checking the headers. A
fault plan loses replies: `("forum_task_create", 1): "after"` performs the first create and then times out,
`"before"` times out without performing it, `"kill"` performs it and then raises `Killed`, which no handler in the
client catches (a process killed there).
"""

from __future__ import annotations

import hashlib
import itertools
import json
from collections import Counter
from collections.abc import Callable

import httpx

PROTOCOL = "2026-07-28"


class Killed(BaseException):
    pass


def ok(data):
    return {"content": [{"type": "text", "text": json.dumps(data)}], "structuredContent": data}


def tool_error(text):
    return {"content": [{"type": "text", "text": text}], "isError": True}


class FakeFiles:
    def __init__(self, workspace: str):
        self.workspace = workspace
        self.files: dict[str, tuple[str, int]] = {}
        self.folders: set[str] = {""}

    def mkdir(self, path: str):
        parts = path.split("/")
        for i in range(1, len(parts) + 1):
            self.folders.add("/".join(parts[:i]))

    def handle(self, name: str, a: dict):
        if a.get("workspace") != self.workspace:
            return tool_error("no such workspace")
        path = a.get("path", ".")
        if name == "files_write":
            if a["path"] in self.files:
                return tool_error(f"stale: version {self.files[a['path']][1]}")
            if a["path"].rsplit("/", 1)[0] not in self.folders:
                return tool_error("no such folder")
            self.files[a["path"]] = (a["text"], 1)
            return ok({"version": 1})
        if name == "files_read":
            if path not in self.files:
                return tool_error("no such file")
            text, v = self.files[path]
            return ok({"version": v, "bytes": len(text.encode()), "text": text})
        if name == "files_list":
            if path not in self.folders:
                return tool_error("no such folder")
            names = sorted({p[len(path) + 1:].split("/")[0] for p in list(self.files) + list(self.folders)
                            if p.startswith(path + "/")})
            return ok({"entries": [{"name": n, "kind": "file"} for n in names]})
        return tool_error(f"unknown {name}")


class FakeForum:
    def __init__(self, files: FakeFiles, *, report: Callable[[list[str], dict], str], clock: Callable[[], float]):
        self.files, self.report, self.clock = files, report, clock
        self.rooms: dict[str, dict] = {}
        self.tasks: dict[str, dict] = {}
        self.ids = itertools.count(1)
        self.runs_started = 0

    def room(self, name: str, read: str, project: str):
        self.rooms[name] = {"link": {"read": {"workspace": self.files.workspace, "path": read},
                                     "project": {"workspace": self.files.workspace, "path": project}},
                            "tasks": [], "run": None}

    def _task(self, a):
        t = self.tasks.get(a.get("task"))
        if t is None or t["room"] != a["room"]:
            raise KeyError
        return t

    def handle(self, name: str, a: dict):
        if a.get("room") not in self.rooms:
            return tool_error("no such room")
        room = self.rooms[a["room"]]
        try:
            if name == "forum_room":
                return ok({"room": a["room"], "encrypted": False, "link": room["link"], "defaults": {},
                           "tasks": [{"task": t["task"], "name": t["name"], "kind": "document"}
                                     for t in (self.tasks[i] for i in room["tasks"])],
                           "run": room["run"], "questions": []})
            if name == "forum_task_create":
                tid = f"t{next(self.ids)}"
                read = room["link"]["read"]["path"]
                copy = [{"path": f"reference/{p[len(read) + 1:]}", "size": len(text.encode()), "text": True,
                         "textBytes": len(text.encode()), "sha256": hashlib.sha256(text.encode()).hexdigest()}
                        for p, (text, _) in sorted(self.files.files.items()) if p.startswith(read + "/")]
                self.tasks[tid] = {"task": tid, "room": a["room"], "name": a["name"], "args": a, "copy": copy,
                                   "images": {}, "views": [], "doc": None, "accepted": None}
                room["tasks"].append(tid)
                return ok({"task": tid})
            if name == "forum_task_sources":
                t = self._task(a)
                start = int(a.get("cursor", "0"))
                page = t["copy"][start:start + 10]
                more = start + 10 < len(t["copy"])
                return ok({"task": t["task"], "copy": "c1", "total": len(t["copy"]), "files": page,
                           **({"next": str(start + 10)} if more else {})})
            if name == "forum_image_add":
                t = self._task(a)
                import base64
                data = base64.b64decode(a["data"])
                again = a["imageId"] in t["images"]
                t["images"][a["imageId"]] = {"imageId": a["imageId"], "name": a["name"], "bytes": len(data),
                                             "sha256": hashlib.sha256(data).hexdigest(), "width": 1568, "height": 780}
                return ok({"imageId": a["imageId"], "again": again})
            if name == "forum_task_images":
                t = self._task(a)
                first = not a.get("cursor") and not a.get("viewsCursor")
                start = int(a.get("viewsCursor", "0"))
                page = t["views"][start:start + 2]
                more = start + 2 < len(t["views"])
                return ok({"task": t["task"], "images": list(t["images"].values()) if first else [],
                           "notes": [], "total": 0, "views": page, "viewsTotal": len(t["views"]),
                           **({"viewsNext": str(start + 2)} if more else {})})
            if name == "forum_run_start":
                t = self._task(a)
                if room["run"] and room["run"]["active"]:
                    return tool_error("a run is active")
                self.runs_started += 1
                rid = f"r{next(self.ids)}"
                room["run"] = {"runId": rid, "startedAt": int(self.clock() * 1000), "task": t["task"],
                               "table": "B", "phase": "tables", "active": True, "models": a.get("models", [])}
                t["start"] = a
                return ok({"runId": rid, "budgetUsd": a["budgetUsd"]})
            if name == "forum_wait":
                run = room["run"]
                if run and run["active"]:  # the run ends while the client waits: the models write the document
                    t = self.tasks[run["task"]]
                    band = [x["path"][len("reference/"):-3] for x in t["copy"]
                            if x["path"] not in ("reference/band.md", "reference/index.md")]
                    t["doc"] = {"table": "B", "version": 3, "sections": self._sections(self.report(band, t))}
                    ids = list(t["images"])
                    t["views"] = [{"runId": run["runId"], "itemId": "i1", "step": 1, "by": "M1", "views": ids[:12], "ts": 1},
                                  {"runId": run["runId"], "itemId": "i2", "step": 1, "by": "M2", "views": ids[12:], "ts": 2},
                                  {"runId": "older", "itemId": "i0", "step": 1, "by": "M1", "views": ids, "ts": 0}]
                    run["active"] = False
                    return ok({"room": a["room"], "changed": ["run ended"], "run": run, "questions": []})
                return ok({"room": a["room"], "changed": [], "run": run, "questions": []})
            if name == "forum_result":
                t = self._task(a)
                doc = t["doc"]
                if doc is None:
                    return tool_error("this task has no such document yet")
                start = int(a.get("from", 0))
                secs = doc["sections"][start:start + 1]
                more = start + 1 < len(doc["sections"])
                return ok({"task": t["task"], "which": "result", "table": doc["table"], "version": doc["version"],
                           "sectionsTotal": len(doc["sections"]),
                           "sections": [dict(s, index=start + k) for k, s in enumerate(secs)],
                           **({"next": start + 1} if more else {})})
            if name == "forum_accept":
                t = self._task(a)
                t["accepted"] = (a.get("table"), a.get("version"))
                return ok({"accepted": a.get("version")})
        except KeyError:
            return tool_error("no such task in this room")
        return tool_error(f"unknown {name}")

    @staticmethod
    def _sections(text: str) -> list[dict]:
        out = []
        for i, chunk in enumerate(text.split("\n## ")):
            title, _, body = chunk.lstrip("# ").partition("\n")
            out.append({"sectionId": f"s{i}", "rev": 1, "author": "M1", "title": title.strip(), "text": body.strip()})
        return out


class FakeServers:
    """Both servers on one transport; `calls` counts the tool calls by name."""

    def __init__(self, forum: FakeForum, files: FakeFiles):
        self.forum, self.files = forum, files
        self.faults: dict[tuple[str, int], str] = {}
        self.calls: Counter = Counter()

    def __call__(self, request: httpx.Request) -> httpx.Response:
        assert request.headers["authorization"].startswith("Bearer ")
        body = json.loads(request.content)
        assert request.headers["mcp-protocol-version"] == PROTOCOL == body["params"]["_meta"][
            "io.modelcontextprotocol/protocolVersion"]
        assert request.headers["mcp-method"] == body["method"]
        if body["method"] != "tools/call":
            return httpx.Response(200, json={"jsonrpc": "2.0", "id": body["id"], "result": {"tools": []}})
        name = body["params"]["name"]
        assert request.headers["mcp-name"] == name
        self.calls[name] += 1
        fault = self.faults.get((name, self.calls[name]))
        if fault == "before":
            raise httpx.ReadTimeout("lost", request=request)
        server = self.forum if request.url.host == "forum.test" else self.files
        result = server.handle(name, body["params"]["arguments"])
        if fault == "after":
            raise httpx.ReadTimeout("lost", request=request)
        if fault == "kill":
            raise Killed(name)
        return httpx.Response(200, json={"jsonrpc": "2.0", "id": body["id"], "result": result})
