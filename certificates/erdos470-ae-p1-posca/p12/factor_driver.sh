#!/bin/bash
# one core, nice 19, wall-clock budget per number ~13 min total
cd /workspace/erdos470-grok-scratch/p12
for name in trap square_seed; do
  start=$(date +%s)
  for bits in 32 48 64 80 96 112 128; do
    left=$(( 780 - ($(date +%s) - start) )); [ $left -le 10 ] && { echo "$name budget exhausted before bits=$bits"; break; }
    timeout $left nice -n 19 ../venv/bin/python factor_run.py $name $bits || { echo "$name bits=$bits TIMEOUT after ${left}s"; break; }
  done
done
echo FACTOR_DRIVER_DONE
