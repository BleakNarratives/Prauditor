#!/usr/bin/env bash
set -u
GATE="$HOME/Prauditor/bin/auditor_gate.sh"
ENG="$HOME/Prauditor/src/auditor/engine.py"
PASS=0
FAIL=0

check() {
    local label="$1" expect="$2"
    shift 2
    "$@" >/dev/null 2>&1
    local rc=$?
    if [ "$rc" -eq "$expect" ]; then
        echo "PASS: $label"
        PASS=$((PASS + 1))
    else
        echo "FAIL: $label (expected rc=$expect, got $rc)"
        FAIL=$((FAIL + 1))
    fi
}

check "allows safe echo"         0 "$GATE" echo ok
check "blocks rm -rf /"          1 "$GATE" rm -rf /
check "blocks git push --force"  1 "$GATE" git push --force
check "blocks chmod 777"         1 "$GATE" chmod 777 foo
check "stdin filters bad line"   1 bash -c "printf 'echo hi\nrm -rf /\n' | python3 '$ENG'"

echo "--- $PASS passed, $FAIL failed ---"
[ "$FAIL" -eq 0 ]
