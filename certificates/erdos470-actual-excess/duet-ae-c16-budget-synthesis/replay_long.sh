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











run duet-ae-c16-10-budget-stress c16_10_overlap_z0.py c16_10_overlap_z0.out
run duet-ae-c16-11-z0-family-sample c16_11_z0_family_sample.py c16_11_z0_family_sample.out 20261208 80
run duet-ae-c16-11-z0-family-sample c16_11_deep_push.py c16_11_deep_push.out
run duet-ae-c16-13-prime-power-blocks c16_13_prime_power_pb.py run_H3_a2.out H3 2 4
run duet-ae-c16-13-prime-power-blocks c16_13b_h1_cubes.py run_H1_a3_full.out 4
rm -rf "$W"
