from fractions import Fraction as F
from itertools import product
from math import prod
def primes(limit):
    return [n for n in range(3,limit+1,2) if all(n%p for p in range(3,int(n**0.5)+1,2))]
def h(p,a):
    return F(p**(a+1)-1, (p-1)*p**a) if a is not None else F(p,p-1)
def gaps(base,cap):
    H=[[h(p,a) for a in range(1,cap+1)] for p in base]
    B=[[x if j+1<cap else h(p,None) for j,x in enumerate(row)] for p,row in zip(base,H)]
    unproved=[]; maxh=F(0)
    for ix in product(range(cap),repeat=len(base)):
        lo=prod(H[i][j] for i,j in enumerate(ix))
        if lo>=2: continue
        hi=prod(B[i][j] for i,j in enumerate(ix))
        if hi>=2:
            unproved.append(tuple(j+1 for j in ix))
        else:
            maxh=max(maxh,hi)
    return unproved, maxh, F(2,2-maxh)
if __name__=='__main__':
    for p in [5,7]:
        for q in primes(37):
            if q<=p or h(3,None)*h(p,None)*h(q,None)**2<=2: continue
            base=(3,p,q)
            for cap in (4,8,12,20):
                hits,m,r=gaps(base,cap)
                if not hits: break
            print(base,cap,hits[:5],round(float(r),1),m,flush=True)
