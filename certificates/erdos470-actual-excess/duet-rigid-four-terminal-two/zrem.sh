#!/bin/bash
p=$1
while read o h; do
  [ -z "$o" ] && continue
  out=$(timeout 3000 python3 zero_all.py $o $h 2>&1); echo "$out" >> zdrive_full_x$p.log
  echo "$o $h : $(echo "$out" | grep -oE "(PASS|FAIL)-[1-4]" | tr '\n' ' ')" >> zdrive_x$p.out
done < zrem_$p.lst
echo DONE >> zdrive_x$p.out
