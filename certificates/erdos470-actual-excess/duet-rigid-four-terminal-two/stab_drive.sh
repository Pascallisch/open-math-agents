#!/bin/bash
# $1 = offset ; survey heights 5..8 at each single position and the diagonal
o=$1; out=stab_$(echo $o | tr ',' '_').out; : > $out
for v in 5.1.1 6.1.1 7.1.1 8.1.1 1.5.1 1.6.1 1.7.1 1.8.1 1.1.5 1.1.6 1.1.7 1.1.8 5.5.5 6.6.6 7.7.7 8.8.8; do
  echo "$v: $(timeout 1800 python3 stab.py $o $v 2>&1 | tail -1)" >> $out
done
for v in 611 711 811 161 171 181 116 117 118; do
  r1=$(timeout 900 python3 b23fast.py $o $v 30 2>&1 | grep -E "c\^3|Error" | head -1)
  r2=$(timeout 1800 python3 b23j.py $o $v 30 12 2>&1 | grep -E "^R =|limit|rho1" | head -3 | tr '\n' ' ' | cut -c1-600)
  echo "B $v: $r1 | $r2" >> $out
done
echo DONE >> $out
