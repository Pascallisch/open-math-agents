#!/bin/bash
# run one shard: ID ARM LO HI ; resumable via done/ID.done
cd /workspace/erdos470-grok-scratch/p13r14a2/sweep
id=$1; arm=$2; lo=$3; hi=$4
[ -f done/$id.done ] && exit 0
nice -n 19 ../p13arm2 ../tab_$arm.txt $lo $hi > logs/$id.log 2>&1
rc=$?
if [ $rc -eq 0 ] && grep -q "^SHARD arm=$arm lo=$lo hi=$hi " logs/$id.log; then
  grep -q '^HIT' logs/$id.log && cp logs/$id.log WITNESS_$id.log
  cp logs/$id.log done/$id.done
else
  echo "FAIL rc=$rc" >> logs/$id.log
fi
