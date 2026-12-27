#!/usr/bin/env bash
# Phase 5 after the signature (preregistrations/phase5/): one stage a call, each resumes where it stopped.
#   scripts/phase5-run.sh fetch | search | batches | drift <1|2|3> | rank <from> <to> | decide | withheld
set -euo pipefail
cd "$(dirname "$0")/.."
PRE=preregistrations/phase5/2026-12-27.md
T="taskset -c 0-7 nice -n 10 .venv/bin/transitsieve"
C="--cache cache-tess"
git rev-parse HEAD
case "${1:-}" in
fetch) $T fetch tess-natural $C --config config/sample-tess-phase5.toml --preregistration $PRE ;;
search)
  $T inject $C --config config/tess-inject-eval.toml --sample tess/phase5 --split sealed
  $T analyse $C --method config/method-tess-4.toml --sample tess/phase5 --split sealed --backend cuda ;;
batches) $T phase5 draw $C --preregistration $PRE ;;
drift) $T rank-b $C --config "config/arm-b-p5-drift-$2.toml" ;;
rank)
  for i in $(seq "$2" "$3"); do
    b=p5-$i; f=config/arm-b-p5-01-25.toml; [ "$i" -le 25 ] || f=config/arm-b-p5-26-50.toml
    $T phase5 dossiers $C --batch $b --workers 4 | tail -1
    $T rank-a $C --method tess-4 --batch $b --template b4421eecc379
    $T rank-a-plus $C --method tess-4 --batch $b --template b4421eecc379 --config config/a-plus-1.toml
    $T rank-b $C --config $f --batch $b
  done ;;
decide) $T phase5 decide $C --preregistration $PRE ;;
withheld) $T phase5 withheld $C ;;
*) echo "a stage is needed: see the head of this file" >&2; exit 2 ;;
esac
