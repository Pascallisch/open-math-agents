#!/bin/bash
# usage: zero_drive.sh part nparts ; runs zero_all.py over all 256 vectors (4 offsets, heights 1..4), one slice
part=$1; np=$2; i=0
for o in 2,4,8 -2,2,4 -2,2,8 -2,4,8; do for a in 1 2 3 4; do for b in 1 2 3 4; do for c in 1 2 3 4; do
  if [ $((i % np)) -eq $part ]; then
    out=$(timeout 3000 python3 zero_all.py $o $a$b$c 2>&1)
    echo "$out" >> zdrive_full_$part.log
    res=$(echo "$out" | grep -oE "(PASS|FAIL)-[1-4]" | tr '\n' ' ')
    echo "$o $a$b$c : $res" >> zdrive_$part.out
  fi
  i=$((i+1))
done; done; done; done
echo DONE >> zdrive_$part.out
