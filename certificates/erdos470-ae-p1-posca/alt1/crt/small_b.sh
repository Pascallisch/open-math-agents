P=/workspace/erdos470-grok-scratch/venv/bin/python
for x in "4 2,3" "4 3,2" "4 9,2" "6 2,7" "6 7,2" "9 3,7" "9 3,10" "9 13,2" "10 2,9" "10 3,8" "10 9,2"; do $P run_fast.py $x left:40; done
