#!/bin/bash
f=rank13-gmp-223-s-$1-$2-$3-$4-$5-$6
[[ $(cat "$f.done" 2>/dev/null) == 0 ]] && exit
./census-rank13-fourth 223 "$@" >"$f.out" 2>"$f.err"
echo $? >"$f.done"
