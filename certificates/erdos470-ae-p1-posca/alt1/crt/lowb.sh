P=/workspace/erdos470-grok-scratch/venv/bin/python
for pr in $2; do $P run_fast.py $1 $pr left:36; done
