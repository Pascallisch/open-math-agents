#!/bin/bash
# resumable: usage zero_drive2.sh part nparts ; skips vectors already recorded with all four results
part=$1; np=$2; i=0
for o in 2,4,8 -2,2,4 -2,2,8 -2,4,8; do for a in 1 2 3 4; do for b in 1 2 3 4; do for c in 1 2 3 4; do
  if [ $((i % np)) -eq $part ]; then
    if ! cat zdrive_*.out 2>/dev/null | grep -q "^$o $a$b$c : PASS-1 PASS-2 PASS-3 PASS-4"; then
      out=$(timeout 3000 python3 zero_all.py $o $a$b$c 2>&1)
      echo "$out" >> zdrive_full_r$part.log
      echo "$o $a$b$c : $(echo "$out" | grep -oE "(PASS|FAIL)-[1-4]" | tr '\n' ' ')" >> zdrive_r$part.out
    fi
  fi
  i=$((i+1))
done; done; done; done
echo DONE >> zdrive_r$part.out
