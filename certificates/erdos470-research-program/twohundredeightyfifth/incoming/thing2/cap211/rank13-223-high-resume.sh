#!/bin/bash
f=rank13-223-high-$1-$2-$3-$4-$5-$6
[[ $(cat "$f.done" 2>/dev/null) == 0 ]] && exit
node rank13-high-box-dominant-compact128.cjs "rank13-223-high-$1-$2-$3-refined.json" refined "$4" "$5" "$6" >"$f.out" 2>"$f.err"
echo $? >"$f.done"
