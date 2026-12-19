#!/usr/bin/env bash
# Mirror the Space stores from the NVMe (where they live for fsync speed, records/space_import.py spaces_root) onto
# the disk RAID next to the rest of the data, so every piece of transitsieve data has a copy on /media/data.
# The JSON Lines records in cache/ stay the source; the stores can be imported again, the mirror saves that work.
# Refuses while a process holds a store file, so the SQLite files are copied at rest.
set -euo pipefail
src="${TRANSITSIEVE_SPACES:-$HOME/phi-soak/transitsieve-spaces}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
dst="${1:-$repo/cache/spaces-mirror}"
[ -d "$src" ] || { echo "no stores at $src" >&2; exit 1; }
if find "$src" -name 'store.sqlite*' -type f -print0 | xargs -0 -r fuser -s 2>/dev/null; then
  echo "a store in $src is open; stop the run first" >&2; exit 1
fi
mkdir -p "$dst"
taskset -c 0-7 nice -n 10 rsync -a --delete "$src/" "$dst/"
echo "mirrored $(du -sh "$src" | cut -f1) from $src to $dst"
