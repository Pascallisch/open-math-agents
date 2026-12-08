import sys, json
sys.path.insert(0,'../p27')
from gmpy2 import next_prime
from p29 import solve2
from core1 import A_of
A,s,D=A_of(1); T=s//D
for f in (1.5,2.0,2.9):
    p=next_prime(int(T*f))
    while p%3!=1: p=next_prime(p)
    r=solve2(A*p,s*(p+1)); r.update(b=1,p=int(p),pos=f)
    print(json.dumps(r),flush=True); open('cost.jsonl','a').write(json.dumps(r)+'\n')
