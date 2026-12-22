#!/bin/sh
# Runs the programs listed in certxiv.json and code/rev10/pairing_search.py, and stores their output in the directory
# given as the first argument (default logs/rev13).  Stops at the first failure.
set -eu
cd "$(dirname "$0")"
out="${1:-logs/rev13}"
mkdir -p "$out"
python3 --version > "$out/summary.txt" 2>&1
for f in $(python3 -c 'import json;print("\n".join(c["run"] for c in json.load(open("certxiv.json"))["checks"]))') code/rev10/pairing_search.py; do
  log="$out/$(basename "$f" .py).log"
  start=$(date +%s)
  if python3 "$f" > "$log" 2>&1; then code=0; else code=$?; fi
  end=$(date +%s)
  echo "$f  exit $code  $((end-start)) s  | $(grep -v '^$' "$log" | tail -n 1)" | tee -a "$out/summary.txt"
  [ "$code" -eq 0 ] || exit 1
done
