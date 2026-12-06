#!/bin/bash
f=rank13-alternate-223-$1-$2-$3-$4-$5-$6
[[ $(cat "$f.done" 2>/dev/null) == 0 ]] && exit
SKIP_227_HIGH=0 SECOND_LO="$1" SECOND_HI="$2" THIRD_LO="$3" THIRD_HI="$4" FOURTH_LO="$5" FOURTH_HI="$6" node rank13-upper-census-fourth-227.cjs 223 223 --alternate >"$f.out" 2>"$f.err"
echo $? >"$f.done"
