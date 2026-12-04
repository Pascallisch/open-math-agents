"""Exact ordinary equation at rank <=57 when every repeated base exceeds B."""
from functools import lru_cache
from math import prod, isqrt
import sys
B=int(sys.argv[1])
K=57
assert B>=1200
# Threshold comparisons on l small singletons allow unlimited exponent-size at every other base.
pool=tuple(p for p in range(7,B+1,6) if all(p%d for d in range(2,isqrt(p)+1)))
def incompatible(p,q):
    return (p+1)%q==0 or (q+1)%p==0

def above(l,ban=0):
    x=2*(B+1)**(K-l)
    y=3*B**(K-l)
    @lru_cache(None)
    def search(allowed):
        if len(allowed)<l:return False
        top=allowed[:l]
        if x*prod(p+1 for p in top)<=y*prod(top):return False
        for i,a in enumerate(top):
            for b in top[i+1:]:
                if incompatible(a,b):
                    return search(tuple(p for p in allowed if p!=a)) or search(tuple(p for p in allowed if p!=b))
        return True
    return search(tuple(p for p in pool if p!=ban))
qual=[j for j in range(57) if above(j)]
print('B',B,'small-singleton counts reaching the relaxed threshold',qual,flush=True)
if qual!=[56]:raise SystemExit(1)
greedy=[]
for p in pool:
    if all(not incompatible(p,c) for c in greedy):greedy.append(p)
    if len(greedy)==56:break
assert 2*(B+1)*prod(p+1 for p in greedy)>3*B*prod(greedy)
core=tuple(p for p in greedy if not above(56,p))
opt=tuple(p for p in pool if p not in core and all(not incompatible(p,c) for c in core))
print('forced', len(core),*core,'optional',len(opt),flush=True)
n=56-len(core)
products={(i,k):(prod(p+1 for p in opt[i:i+k]),prod(opt[i:i+k])) for k in range(1,n+1) for i in range(len(opt)-k+1)}
nodes=leaves=positive=integer=power=0
hits=[]
def visit(i,k,z,s,chosen):
    global nodes,leaves,positive,integer,power
    nodes+=1
    if k==0:
        leaves+=1
        d=3*z-2*s
        if d<=0:return
        positive+=1
        q,rem=divmod(3*z,d)
        if rem==0 or q<=B or q%6!=1:return
        v,r=divmod(2*s+q-1,rem)
        if r:return
        integer+=1
        e=0
        while v>1 and v%q==0:v//=q;e+=1
        if v==1 and e>=2 and e%3==1:
            power+=1
            hits.append((q,e,z))
        return
    for j in range(i,len(opt)-k+1):
        p=opt[j]
        num,den=products[j,k]
        if 2*s*num*(B+1)<=3*z*den*B:break
        if any((p+1)%q==0 for q in chosen):continue
        visit(j+1,k-1,z*p,s*(p+1),chosen+(p,))
visit(0,n,prod(core),prod(p+1 for p in core),())
print('nodes',nodes,'leaves',leaves,'below ratio',positive,'integral terminal quotients',integer,'possible powers',power,flush=True)
if hits:
    from pathlib import Path
    Path(__file__).with_name('ALERT-high-repeats.txt').write_text(str(hits))
    raise RuntimeError('Inspect potential witness inputs')
