#!/bin/bash
# Test suite for Prauditor gate

gate="/data/data/com.termux/files/home/Prauditor/bin/auditor_gate.sh"
registry="/data/data/com.termux/files/home/Prauditor/config/auditor_registry.yaml"

# Test 1: Block banned pattern
echo "Testing block: rm -rf /"
if ! $gate rm -rf /; then
    echo "PASS: Blocked rm -rf /"
else
    echo "FAIL: Did not block rm -rf /"
fi

# Test 2: Allow safe command
echo "Testing allow: echo hello"
if $gate echo hello; then
    echo "PASS: Allowed echo"
else
    echo "FAIL: Blocked echo"
fi
