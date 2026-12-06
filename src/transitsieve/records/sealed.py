"""The sealed ledger: identities, labels, injection parameters, the pseudonym map (implementation plan T4).

It is a record store in a directory of its own, mode 700, refused when the directory is open to others. The dossier
writer and the orchestrator's FORUM path never import this module: `tests/test_import_graph.py` walks their imports.
`records/__init__.py` does not import it either, so importing the records package does not bring it in.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path

from .store import RecordStore


class SealedLedger(RecordStore):
    def __init__(self, root: Path | str, **kw):
        root = Path(root)
        if not root.exists():
            root.mkdir(parents=True, mode=0o700)
            os.chmod(root, 0o700)  # mkdir's mode is masked by the umask
        mode = stat.S_IMODE(root.stat().st_mode)
        if mode & 0o077:
            raise PermissionError(f"{root} is mode {mode:o}: the sealed ledger's directory is 700")
        super().__init__(root, **kw)
