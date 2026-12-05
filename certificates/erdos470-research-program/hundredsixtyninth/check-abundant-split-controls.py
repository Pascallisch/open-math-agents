"""Exact positive-excess controls meeting the E14 output character. Not witnesses."""
from fractions import Fraction
from collections import Counter
from math import gcd,isqrt,prod

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def factor(n):
    p=2;res=Counter()
    while p*p<=n:
        while n%p==0:res[p]+=1;n//=p
        p+=1
    if n>1:res[n]+=1
    return res
def block(p,e):return sum(p**i for i in range(e+1))
rows=[(2399,286243,1333729302106508525786058638),
      (2579,16603,3973962824244177013238191118),
      (2687,16603,1934364647224426230025362206),
      (2693,16603,1815856085539993670640996494),
      (2729,16603,1093315390291288717844621918)]
for s,q,target in rows:
    fs=[(3,1),(5,2),(7,4),(89,2),(97,4),(71,2),(s,2),(q,1)]
    assert len({p for p,e in fs})==len(fs) and all(prime(p) and p not in (11,13) for p,e in fs)
    N=prod(p**e for p,e in fs)
    T=prod(block(p,e) for p,e in fs)
    outputs=sum((factor(block(p,e)) for p,e in fs),Counter())
    assert prod(p**e for p,e in outputs.items())==T
    assert outputs[7]==1 and (q+1)%7==0 and (q+1)%49!=0 and gcd(N,T)==7
    assert q%24==19 and q%7==6 and q%5!=4 and q>=7027
    assert all(pow((-21*q)%p,(p-1)//2,p)==1 for p in outputs if p not in (2,7))
    assert T-2*N==target>14
    print('s,q,N,excess:',s,q,N,target,'odd output factors:',[(p,e) for p,e in sorted(outputs.items()) if p!=2],
          'relative excess:',float(Fraction(target,N)))
