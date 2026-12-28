#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"
mkdir -p logs

PY="${PYTHON:-python3}"

run_logged() {
    log="$1"
    shift
    if "$@" > "$log" 2>&1; then
        cat "$log"
    else
        rc=$?
        cat "$log" >&2
        exit "$rc"
    fi
}

echo "[run_all] Running primary verification (code/verify_primary.py)..."
run_logged logs/primary.log "$PY" -u code/verify_primary.py logs/primary_report.json

echo "[run_all] Running independent verification (code/verify_independent.py)..."
run_logged logs/independent.log "$PY" -u code/verify_independent.py logs/independent_report.json

echo "[run_all] Cross-checking primary vs independent JSON reports..."
"$PY" -c '
import json, sys
p = json.load(open("logs/primary_report.json"))
ind = json.load(open("logs/independent_report.json"))
p_by_q = {row["q"]: row for row in p["singer3"]}
ind_poly_q = {row["q"]: row for row in ind["poly_exhaustion"]}
for q in (3, 5, 7, 13):
    pm = p_by_q[q]["max_extra"]
    im = ind_poly_q[q]["max_extra"]
    if pm != im:
        sys.exit(f"Exact max_extra mismatch at q={q}: primary={pm} vs indep={im}")
if p_by_q[11]["affine_classes"] != ind["obryant_q11"]["classes"]:
    sys.exit("q=11 class count mismatch")
for fam in ("BoseCh_4(3)", "BoseCh_4(5)", "Singer_5(3)"):
    pw = [w for w in p["non_frob_witnesses"] if w["family"] == fam]
    iw = [w for w in ind["twisted_witnesses"] if w["family"] == fam]
    if len(pw) != 1 or len(iw) != 1 or pw[0]["m"] != iw[0]["m"] or pw[0]["shift"] != iw[0]["shift"]:
        sys.exit(f"Witness mismatch for {fam}")
print("CROSS-CHECK PASSED: primary and independent reports match on every shared metric.")
'
echo "[run_all] ALL VERIFICATIONS PASSED."
