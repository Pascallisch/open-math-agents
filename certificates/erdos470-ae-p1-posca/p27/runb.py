import json,sys
from holes import bad_b
from core2 import solve
done=set()
try:
    for l in open('core2.jsonl'): done.add(json.loads(l)['b'])
except FileNotFoundError: pass
for b in range(1,int(sys.argv[1])+1):
    if b in done or bad_b(b): continue
    r=solve(b); open('core2.jsonl','a').write(json.dumps(r)+'\n')
    if r['solutions'] or r['divisor_hits']: print('HIT',r,flush=True)
print('done')
