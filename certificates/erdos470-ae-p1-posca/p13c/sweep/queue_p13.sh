#!/bin/bash
# Chained after the P8 waiter (PID 19561, which itself waits on rank ten PID 7652 then runs P8 c=157 then c=-1).
cd /workspace/erdos470-grok-scratch/p13c/sweep
while [ -d /proc/19561 ] && grep -q queue_p8 /proc/19561/cmdline 2>/dev/null; do sleep 60; done
while kill -0 7652 2>/dev/null; do sleep 60; done   # belt and braces: never overlap rank ten
echo "P8 waiter gone at $(date); p8.done present: $([ -f /workspace/erdos470-grok-scratch/ae8/p8.done ] && echo yes || echo NO)"
./run_sweep.sh
