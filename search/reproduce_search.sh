#!/bin/bash
# usage: reproduce_search.sh SPEC_FILE OUT_JSON [TIMEOUT_SECONDS]
# Rebuilds a symmetric balanced 6-colouring from a group spec: full CNF (genfull2) -> kissat -> decode -> checker.
set -e
SPEC=$1; OUT=$2; TMO=${3:-600}
HERE=$(cd "$(dirname "$0")" && pwd)
KISSAT=${KISSAT:-kissat}
[ -x "$HERE/genfull2" ] || gcc -O2 -o "$HERE/genfull2" "$HERE/genfull2.c"
W=$(mktemp -d)
"$HERE/genfull2" "$SPEC" "$W/f.cnf"
nv=$(head -1 "$W/f.cnf" | awk '{print $3}'); nc=$(($(wc -l < "$W/f.cnf")-1))
sed -i "1s/.*/p cnf $nv $nc/" "$W/f.cnf"
timeout "$TMO" "$KISSAT" -q "$W/f.cnf" > "$W/f.out" || true
if grep -q '^s SATISFIABLE' "$W/f.out"; then
  python3 "$HERE/decode.py" "$W/f.cnf" "$W/f.out" "$OUT" "reproduced from $(basename $SPEC)"
  python3 "$HERE/../checker/checker.py" "$OUT"
else
  echo "no SAT answer within ${TMO}s: $(grep '^s ' "$W/f.out" || echo timeout)"
fi
rm -rf "$W"
