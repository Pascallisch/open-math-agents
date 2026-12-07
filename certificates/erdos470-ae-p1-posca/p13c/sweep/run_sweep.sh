#!/bin/bash
# AE-P13 a=3 trap sweep driver: 40 contiguous shards (r-arm 8, t-arm 32), 4 workers, resumable.
cd /workspace/erdos470-grok-scratch/p13c/sweep
echo "sweep start $(date)"
xargs -P4 -L1 ./run_shard.sh < shards.txt
n=$(ls done/*.done 2>/dev/null | wc -l)
cat done/*.done > summary.txt 2>/dev/null
echo "sweep end $(date): $n/$(wc -l < shards.txt) shards done; hits=$(grep -h '^HIT' logs/*.log | wc -l)"
[ "$n" -eq "$(wc -l < shards.txt)" ] && echo P13_SWEEP_DONE > p13.done
