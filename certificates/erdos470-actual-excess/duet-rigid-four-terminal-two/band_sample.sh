#!/bin/bash
# band_narrow.py on a sample of classes (13 pieces: w down to 1201/8192), one per line of output
for spec in "2,4,8 117" "2,4,8 777" "-2,2,4 717" "-2,2,4 171" "-2,2,8 177" "-2,2,8 773" "-2,4,8 777" "-2,4,8 527"; do
  set -- $spec
  timeout 3000 nice -n 4 python3 band_narrow.py $1 $2 13 2>&1 | grep -E "RESULT|FAIL|Error"
done
