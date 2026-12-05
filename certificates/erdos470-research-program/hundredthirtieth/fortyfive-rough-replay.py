"""Exact all-exponent first-support-rank exclusion on the odd seed 45."""
from fractions import Fraction as F
from itertools import islice,count
from hashlib import sha256
from math import prod,ceil,isqrt

I=F(15,13)
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def rough(low):
    return (p for p in count(low+1+(low%2),2) if prime(p))
def sat(q):
    return F(q,q-1)
def supports(lower,rank,q_limit):
    ps=tuple(q for q in range(lower+1,ceil(q_limit),2) if prime(q))
    S=tuple(map(sat,ps))
    def rec(i,j,R,used):
        if j==0:
            yield used,R
            return
        for k in range(i,len(ps)-j+1):
            if R*prod(S[k:k+j])<=I:
                break
            yield from rec(k+1,j-1,R*S[k],used+(ps[k],))
    return rec(0,rank,F(1),())
def abundant_cover(qs,R):
    bset=set()
    visited=set()
    ceiling_used=0
    def rec(es,ceiling):
        nonlocal ceiling_used
        if ceiling<=I or es in visited:
            return
        visited.add(es)
        free=[i for i,e in enumerate(es) if not e]
        def adj(i,e):return 1-F(1,qs[i]**(e+1))
        for b in count(1):
            if ceiling*prod(adj(i,b) for i in free)>I:
                break
        if free:
            ceiling_used=max(ceiling_used,b)
        bset.add(tuple(e or b for e in es))
        for i in free:
            for e in range(1,b):
                rec(es[:i]+(e,)+es[i+1:],ceiling*adj(i,e))
    rec((0,)*len(qs),R)
    return sorted(bset),ceiling_used

for lower,shifts,expect_n,rank in ((36,{6},26,7),(42,{6,7},750,9)):
    Rs=prod(map(sat,islice(rough(lower),rank-1)))
    assert Rs<I<prod(map(sat,islice(rough(lower),rank)))
    q_bound=I/(I-Rs)
    supports_checked=vectors_checked=largest_used=0
    digest=sha256()
    for qs,R in supports(lower,rank,q_bound):
        supports_checked+=1
        vectors,b=abundant_cover(qs,R)
        largest_used=max(largest_used,b)
        for es in vectors:
            x=prod(q**e for q,e in zip(qs,es))
            s=prod((q**(e+1)-1)//(q-1) for q,e in zip(qs,es))
            z=13*s-15*x
            assert z>0 and z not in shifts,(lower,qs,es,z)
            vectors_checked+=1
            digest.update((','.join(map(str,(*qs,*es,z)))+'\n').encode())
    assert supports_checked==expect_n
    print("rough floor",lower,"rank",rank,"last-prime bound",q_bound,"shifts",sorted(shifts),
          "supports",supports_checked,"covered corners",vectors_checked,"max shell exponent",largest_used,
          "sha256",digest.hexdigest(),flush=True)
# A squarefree exact-42 tail has q=1 mod 3 and q+1 a unit mod 5 and 7.
qs=tuple(islice((q for q in rough(42) if q%3==1 and q%5!=4 and q%7!=6),20))
assert prod(F(q+1,q) for q in qs[:19])<I<prod(F(q+1,q) for q in qs)
print("squarefree first 20 eligible primes",qs,"19-index",prod(F(q+1,q) for q in qs[:19]))
