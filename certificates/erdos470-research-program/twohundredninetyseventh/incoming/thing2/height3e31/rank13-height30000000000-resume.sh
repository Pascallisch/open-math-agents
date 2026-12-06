#!/bin/bash
f=rank13-height30000000000-$1-$2-$3-$4-$5-$6
[[ $(cat "$f.done" 2>/dev/null) == 0 ]] && exit
node rank13-height30000000000-driver.cjs "$@" >"$f.out" 2>"$f.err"
echo $? >"$f.done"
