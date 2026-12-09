#!/bin/bash
for o in 2,4,8 -2,2,4 -2,2,8 -2,4,8; do for a in 1 2 3 4 5; do for b in 1 2 3 4 5; do for c in 1 2 3 4 5; do
  timeout 1200 nice python3 uni3b.py $o $a$b$c 5 >> uni3_all.out 2>&1 || echo "$o $a$b$c ERROR/TIMEOUT" >> uni3_all.out
done; done; done; done
echo DONE >> uni3_all.out
