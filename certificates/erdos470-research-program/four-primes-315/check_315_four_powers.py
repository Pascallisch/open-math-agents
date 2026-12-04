"""Exact exponent boxes for 315 times four distinct originally fresh odd primes."""
from bisect import bisect_right
from collections import Counter
from math import prod
from check_315_four_support import triples,primes_up_to
from audit_duet_0920 import divs,bits

CORE=divs(315)
BASEBITS=bits(CORE)
counts=Counter(); maximum=[0,0,0]; bad=[]; hist=Counter()


def represented(ps,es,E):
    n=315*prod(p**e for p,e in zip(ps,es))
    assert E<n
    if E==0:return 'perfect'
    values=[1]
    for p,e in zip(ps,es):
        block=[];u=1
        for _ in range(e+1):
            if u>E:break
            block.extend(v*u for v in values if v*u<=E)
            u*=p
        values=block
    # Full 315 row is a proper divisor family of every completion.
    other=sorted((v*d for v in values if v>1 for d in CORE if v*d<=E and v*d<n),reverse=True)
    rem=E
    for d in other:
        if d<=rem:rem-=d
    if (BASEBITS>>rem)&1:return 'base greedy'
    for cap in (2000,5000,12000,30000,90000):
        low=bits(CORE+[d for d in other if d<=cap])
        large=[d for d in other if d>cap]
        for floor in (0,10,100,500,low.bit_length()//2):
            rem=E
            for d in large:
                if d<=rem-floor:rem-=d
            if rem<low.bit_length() and (low>>rem)&1:return 'reserved greedy'
    return None


def visit(ps,es,free):
    counts['boxes']+=1
    if ps[:3]==(311,313,317) and sum(e>1 for e in es[:3])>=2:
        counts['known triple']+=1
        return
    powers=[p**e for p,e in zip(ps,es)]
    blocks=[(p*v-1)//(p-1) for p,v in zip(ps,powers)]
    E=624*prod(blocks)-630*prod(powers)
    if E>=0:
        kind=represented(ps,es,E)
        if kind is None:bad.append((ps,es,E))
        else:counts[kind]+=1
        hist[max(es)]+=1; maximum[0]=max(maximum[0],max(es));maximum[1]=max(maximum[1],sum(es));maximum[2]=max(maximum[2],E)
        return
    if not free:counts['deficient']+=1;return
    num=624*prod(ps[i] if i in free else blocks[i] for i in range(4))
    den=630*prod(ps[i]-1 if i in free else powers[i] for i in range(4))
    if num<=den:counts['deficient']+=1;return
    i=min(free,key=lambda j:powers[j]*ps[j])
    visit(ps,es,free-{i})
    larger=list(es);larger[i]+=1
    visit(ps,tuple(larger),free)


def main():
    rows,_,ma=triples(); primes=primes_up_to(ma)
    for p,q,r,top in rows:
        for t in primes[bisect_right(primes,r):bisect_right(primes,top)]:
            counts['supports']+=1
            visit((p,q,r,t),(1,1,1,1),set(range(4)))
    print("decisions",dict(counts));print("lower corners by largest exponent",dict(sorted(hist.items())))
    print("max individual exponent, exponent sum, integer excess",maximum)
    print("unresolved",len(bad),bad[:20])
    assert not bad

if __name__=='__main__':main()
