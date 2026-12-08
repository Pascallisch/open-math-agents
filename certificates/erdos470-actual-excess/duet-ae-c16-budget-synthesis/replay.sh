#!/bin/bash
# Replay the quick C16.9-C16.14 checks and compare with the recorded outputs (timing lines ignored).
B=${1:-..}
W=$(mktemp -d)
run() {  # dir script args... ; recorded output
  local d=$1 s=$2 rec=$3; shift 3
  cp -r "$B/$d/." "$W/$d/" 2>/dev/null || { mkdir -p "$W/$d"; cp -r "$B/$d/." "$W/$d/"; }
  ( cd "$W/$d" && timeout 1800 python3 "$s" "$@" > replay.out 2>&1 )
  if diff <(grep -v -E "time [0-9]+ s|^\s*\.\.\. " "$W/$d/replay.out" | sed -E 's/, [0-9]+s$//') <(grep -v -E "time [0-9]+ s|^\s*\.\.\. " "$B/$d/$rec" | sed -E 's/, [0-9]+s$//') > /dev/null; then
    echo "MATCH    $d/$s -> $rec"; else echo "DIFFERS  $d/$s -> $rec"; fi
}
run duet-ae-c16-9-sparse-budget c16_9_budget_check.py c16_9_budget_check.out
run duet-ae-c16-9-sparse-budget c16_9_many_outputs.py c16_9_many_outputs.out
run duet-ae-c16-9-sparse-budget c16_9_input_and_outputs.py c16_9_input_and_outputs.out
run duet-ae-c16-10-budget-stress c16_10_identity_check.py c16_10_identity_check.out
run duet-ae-c16-13-prime-power-blocks fs.py fs_selftest.out
run duet-ae-c16-13-prime-power-blocks latt.py latt_selftest.out
run duet-ae-c16-13-prime-power-blocks c16_13_prime_power_pb.py run_H1_a2.out H1 2 4
run duet-ae-c16-13-prime-power-blocks c16_13_prime_power_pb.py run_H2_a2.out H2 2 4
run duet-ae-c16-13-prime-power-blocks c16_13_prime_power_pb.py run_H2_a3.out H2 3 4
run duet-ae-c16-14-small-omission c16_14_controls.py c16_14_controls.out
run duet-ae-c16-14-small-omission c16_14_small_omission.py c16_14_greedy300.out 300
rm -rf "$W"
