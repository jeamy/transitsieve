#!/bin/bash
# T1 acceptance (implementation plan): fetch the 40-star sample's light curves, SIGKILL the run after KILL_AT files,
# resume, verify every manifest record. Needs `fetch catalogs --scripts` and `fetch sample` first. Logs in cache/logs/.
set -u
cd "$(dirname "$0")/.."
KILL_AT=${KILL_AT:-150}
mkdir -p cache/logs
count() { local n; n=$(grep -c '"key":"\(lc\|inj[123]\)/' cache/records/ManifestItem.jsonl 2>/dev/null); echo "${n:-0}"; }
start=$(count)
uv run transitsieve fetch lc > cache/logs/lc-1.txt 2>&1 &
pid=$!
until [ "$(count)" -ge $((start + KILL_AT)) ] || ! kill -0 $pid 2>/dev/null; do sleep 1; done
pkill -9 -f "transitsieve fetch lc"; wait $pid 2>/dev/null
echo "killed at $(count) files; parts left: $(find cache -name '*.part' | wc -l)"
uv run transitsieve fetch lc > cache/logs/lc-2.txt 2>&1; echo "resume rc=$?"
uv run transitsieve fetch verify > cache/logs/verify.txt 2>&1; v=$?; echo "verify rc=$v"
tail -1 cache/logs/lc-2.txt; cat cache/logs/verify.txt
exit $v
