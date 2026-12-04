#!/bin/bash
# Pipeline: k=7 parallel sanity, two 8-prime planted controls (on the plants' depth-4 branch 631,641,643,647), full k=8.
set -u
P=/workspace/erdos470-grok-scratch/venv/bin/python
O=${1:-/workspace/erdos470-grok-scratch/kernel-runs}
mkdir -p $O
nice $P -u kernel_par.py 7 3 3 $O/k7par;                                                       echo "k7par exit=$?" >> $O/status.txt
nice $P -u kernel_par.py 8 3 4 $O/ctrlA 104 105 2112477144917488419 630 --only=631,641,643,647; echo "ctrlA exit=$?" >> $O/status.txt
nice $P -u kernel_par.py 8 3 4 $O/ctrlB 104 105 3109694588528023965 630 --only=631,641,643,647; echo "ctrlB exit=$?" >> $O/status.txt
nice $P -u kernel_par.py 8 3 3 $O/k8;                                                          echo "k8 exit=$?" >> $O/status.txt
