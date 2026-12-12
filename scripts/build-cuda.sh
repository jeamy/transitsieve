#!/usr/bin/env bash
# Build the optional BLS backend for the active TransitSieve Python installation.
set -euo pipefail
cd "$(dirname "$0")/.."
prefix=$("${PYTHON:-.venv/bin/python}" -c 'import sys; print(sys.prefix)')
dest="$prefix/lib/transitsieve"
mkdir -p "$dest"
temp=$(mktemp "$dest/bls.XXXXXXXX.so")
trap 'rm -f "$temp"' EXIT
nvcc -O3 --fmad=false "-arch=${CUDA_ARCH:-native}" --shared -Xcompiler=-fPIC \
    "$@" src/transitsieve/analysis/bls.cu -o "$temp"
mv "$temp" "$dest/bls.so"
