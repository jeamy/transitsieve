#!/bin/sh
# Copies the built site to big. Run site/build.py first. Usage: site/deploy/publish.sh [--dry-run]
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
test -f "$here/out/de/index.html" && test -f "$here/out/en/index.html" || { echo "build the site first: python3 site/build.py" >&2; exit 1; }
rsync -rlt --delete --exclude="*.part" --chmod=D755,F644 ${1:+"$1"} "$here/out/" bigi:/var/www/transitsieve.eibrain.org/
