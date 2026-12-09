#!/bin/bash
# two-digit heights (comma-separated), rerun of the cases bridge_run.sh mis-parsed
for spec in "2,4,8 711 12,1,1" "2,4,8 372 3,10,2" "-2,2,4 717 11,1,9" "-2,2,8 177 1,9,10" "-2,4,8 527 5,2,12"; do
  set -- $spec
  echo "== $1 class $2 member $3"
  timeout 3000 nice -n 4 python3 bridge_check.py $1 $2 $3 > /tmp/bc2.out 2>&1
  grep "F_member =" /tmp/bc2.out | sed 's/.*F_member = /  identity residue: /' | cut -c1-80
  grep -E "Z data|BRIDGE|Error" /tmp/bc2.out | head -3
done
