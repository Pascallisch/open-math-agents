#!/bin/bash
# sample of members for bridge_check.py: boundary height 7 and larger heights, every offset triple
for spec in "2,4,8 711 911" "2,4,8 711 1211" "2,4,8 372 3102" "-2,2,4 717 717" "-2,2,4 717 719" "-2,2,4 717 1119" "-2,2,8 177 178" "-2,2,8 177 1910" "-2,4,8 777 777" "-2,4,8 777 889" "-2,4,8 527 5212" "2,4,8 777 798"; do
  set -- $spec
  echo "== $1 class $2 member $3"
  timeout 3000 nice -n 4 python3 bridge_check.py $1 $2 $3 > /tmp/bc.out 2>&1
  grep "F_member =" /tmp/bc.out | sed 's/.*F_member = /  identity residue: /' | cut -c1-80
  grep -E "Z data|BRIDGE|Error" /tmp/bc.out | head -3
done
