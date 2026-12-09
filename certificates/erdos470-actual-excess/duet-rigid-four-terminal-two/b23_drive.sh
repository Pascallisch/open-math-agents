#!/bin/bash
part=$1; np=$2; i=0
for o in 2,4,8 -2,2,4 -2,2,8 -2,4,8; do for a in 1 2 3 4; do for b in 1 2 3 4; do for c in 1 2 3 4; do
  if [ $((i % np)) -eq $part ]; then
    r1=$(timeout 900 python3 b23fast.py $o $a$b$c 30 2>&1 | grep -E "c\^3|Error" | head -1)
    r2=$(timeout 1200 python3 b23j.py $o $a$b$c 30 12 2>&1 | grep -E "FOUND|^R =|no nullspace|Error" | cut -c1-300 | tr '\n' ' ')
    echo "$o $a$b$c : $r1 | $r2" >> b23_sweep_$part.out
  fi
  i=$((i+1))
done; done; done; done
echo DONE >> b23_sweep_$part.out
