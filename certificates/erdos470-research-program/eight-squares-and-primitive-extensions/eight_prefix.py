"""Generate terminal intervals from abundance deficits without logarithms."""
from math import prod,gcd
from pathlib import Path
from runpy import run_path
from bisect import bisect_right
here=Path(__file__).resolve().parent
helper=run_path(str(here/'exact_replay.py'))
primes=helper['primes'];eligible=helper['eligible'];limit=helper['LIMIT']

def make(c):
    K=142*sum(11**i for i in range(c+1));L=1875*11**(c-1)
    out=[]
    def visit(a,d,remaining,prev):
        lo=max(prev+1,a//d+1)
        hi=(remaining*(a+d)-1)//d
        if lo>hi:return
        if remaining==2:
            out.append((a,d,lo,hi))
            return
        if hi>limit:raise ValueError(('uncovered prefix',a,d,hi))
        for i in range(bisect_right(primes,lo-1),bisect_right(primes,hi)):
            x=primes[i]
            if x%3!=2 or a%x==0:continue
            s=x*x+x+1
            if gcd(s,L)!=1 or not eligible(x):continue
            delta=d*x*x-a*(x+1)
            if delta>0:visit(a*s,delta,remaining-1,x)
    visit(K,L-K,8,22)
    return out
for c in (2,6):
    data=make(c)
    dest=here/f'eight-prefix-{c}.txt'
    with dest.open('w') as f:
        for row in data: print(*row,file=f)
    print(c,len(data),max(hi for a,d,lo,hi in data),sum(hi-lo+1 for a,d,lo,hi in data))
