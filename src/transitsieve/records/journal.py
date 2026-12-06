"""The journal of a batch: per step its intent before an external call and its outcome after (implementation plan T4).

A restart resumes at the first step without an outcome. A step with an intent but no outcome is *uncertain*: the call
may or may not have happened (a lost reply), so the caller reconciles against the other side (`forum_room`, a FILES
read) before it acts again, as the pilot plan's steps 1 to 7 ask. Records are `JournalStep` with the key
`<batch>/<step>/intent` or `<batch>/<step>/outcome`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from .store import RecordStore

TYPE = "JournalStep"


@dataclass(frozen=True)
class Resume:
    step: str | None  # None: every step has its outcome
    state: Literal["fresh", "uncertain", "done"]
    intent: Any = None  # the intent recorded for an uncertain step


class Journal:
    def __init__(self, store: RecordStore, batch: str, steps: list[str]):
        if len(set(steps)) != len(steps) or not steps:
            raise ValueError("a journal's steps are distinct and not empty")
        if "/" in batch or any("/" in s for s in steps):
            raise ValueError("a batch or step name has no '/'")
        self.store, self.batch, self.steps = store, batch, steps

    def _key(self, step: str, kind: str) -> str:
        if step not in self.steps:
            raise ValueError(f"{step!r} is not a step of this journal")
        return f"{self.batch}/{step}/{kind}"

    def intend(self, step: str, intent: Any) -> str:
        """Before the step's external call, for the open step only (steps go in order). The same intent again after a
        restart is a no-op; another intent for an uncertain step is a DigestConflict: reconcile first."""
        key = self._key(step, "intent")
        open_ = self.resume().step
        if open_ != step:
            raise ValueError(f"the open step of {self.batch} is {open_!r}, not {step!r}")
        return self.store.put(TYPE, key, intent)

    def record(self, step: str, outcome: Any) -> str:
        """After the call: its outcome. Needs the intent."""
        if self.store.get(TYPE, self._key(step, "intent")) is None:
            raise ValueError(f"{step!r} has no intent: write it before the call")
        return self.store.put(TYPE, self._key(step, "outcome"), outcome)

    def outcome(self, step: str) -> Any:
        r = self.store.get(TYPE, self._key(step, "outcome"))
        return None if r is None else r.payload

    def resume(self) -> Resume:
        held = {r.key: r.payload for r in self.store.records(TYPE) if r.key.startswith(f"{self.batch}/")}
        for step in self.steps:
            if f"{self.batch}/{step}/outcome" in held:
                continue
            intent_key = f"{self.batch}/{step}/intent"
            if intent_key in held:
                return Resume(step, "uncertain", held[intent_key])
            return Resume(step, "fresh")
        return Resume(None, "done")
