"""Periodic ALL-EXPONENT local sieve, NOT an e range search."""
from functools import lru_cache
from sympy import primerange,jacobi_symbol
import sys
period=int(sys.argv[1]) if len(sys.argv)>1 else 27720
assert period%462==0
rows=[]
for p in primerange(5,100001):
    if p==7 or pow(7,period,p)!=1:continue
    xs=[1];x=7%p
    while x!=1:
        xs.append(x);x=x*7%p
    assert period%len(xs)==0
    rows.append((len(xs),p,xs,int(jacobi_symbol(14,p))==-1,pow(168,-1,p)))
rows.sort()
print('period',period,'prime moduli',len(rows),'max',max(p for _,p,*_ in rows),flush=True)
for j in range(6,1176,16):
    if j%3==0 or j%7==0:continue
    m=(0 if j%3==1 else 4)
    es=[e for e in range(m,period,6) if (e+1)%7 and (e+1)%11]
    for d,p,xs,inert,iv in rows:
        if not es:break
        @lru_cache(None)
        def good(i):
            x=xs[i]; ff=(7*x-1)%p  # 6F modulo p
            if inert and ff==0:return False
            y=((8232-7*j)*x*x+(2352+j)*x+84)*iv%p
            if y==0:return ff not in (0,2)
            if ff==1 and y==1:return False  # roots +/-1 force r=0 or 2
            return pow(y,(p-1)//2,p)==1
        es=[e for e in es if good(e%d)]
    if es:print('survives',j,len(es),es[:16],flush=True)
print('done')
