from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

H=315
old=[d for d in range(1,H) if H%d==0]
s=sum(old);g=3;B=s-2*g;p=1009
assert s==309 and prime(p)
oldsum={0}
for d in old:oldsum|={v+d for v in oldsum}
assert set(range(g,s-g+1))<=oldsum
ordered=sorted(oldsum)
delta=max(b-a for a,b in zip(ordered,ordered[1:]))
assert delta==2

pool=[q for q in range(p+2,2*p,2) if prime(q)]
chosen=pool[:30]+pool[-30:]
n=len(chosen)
assert len(pool)==137 and n==len(set(chosen))==60
assert max(b-a for a,b in zip(chosen,chosen[1:]))==570>B+1
assert all(gcd(q,H)==1 for q in [p,*chosen])
k=next(k for k in range(1,n+1) if k*(n-k)+B+1>=p)
assert k==17
L,U=sum(chosen[:k]),sum(chosen[-k:])
anchor=(1+p)*g;lo,hi=anchor+U,anchor+L+(p+1)*B
width=hi-lo+1
assert (lo,hi,width)==(36363,327089,290727)
assert width>=2*p*(delta+1)
assert s>=Fraction(H,p)

# Fixed-cardinality bitset for the literal prime subset sums; anchor and
# unscaled proper H intervals then permit the indicated coefficient windows.
bits=[1]+[0]*k
for q in chosen:
    for j in range(k,0,-1):
        bits[j]|=bits[j-1]<<q
bare=bits[k]
unscaled=0
for i in range(B+1):
    unscaled|=bare<<i
normalized=0
for i in range(B+1):
    normalized|=unscaled<<(i*p)
assert (normalized>>U)&((1<<width)-1)==(1<<width)-1
print("H=315, selected gap 570 > old width 304, k=17, verified startup [36363,327089]")

def margins(rows):
    assert (s-1)*sum(Fraction(1,q) for q in rows)>=2*delta
    v=prod(rows);N=H*v
    E=(H+s)*prod(q+1 for q in rows)-2*N
    assert E>=lo
    assert (p+1)*s+sum(chosen)<=N
    return len(str(E))
print("Single-shell exact excess digits:", margins([p,*chosen]))

extra=[3001,5003,9001,16001,31013,60013,120011]
allrows=[p,*chosen,*extra]
assert all(prime(q) and gcd(q,H)==1 for q in extra)
assert all(b<=2*a for a,b in zip(allrows,allrows[1:]))
assert allrows[-1]>100*p
assert width>=(delta+1)*allrows[1] and s-1>=delta+1
print("Extended-span exact excess digits:", margins(allrows), "last base",allrows[-1])

# Verify the inequality used for each cross-degree step on exact small
# bounded-capacity divisors, including non-squarefree tails.
for n in range(2,5):
    q=(7,11,13,17)[:n]
    tau=sum(Fraction(1,r) for r in q)
    for caps in product(range(1,4),repeat=n):
        rows=[[] for _ in range(sum(caps)+1)]
        for e in product(*(range(c+1) for c in caps)):
            rows[sum(e)].append(prod(r**a for r,a in zip(q,e)))
        for j in range(2,len(rows)):
            assert sum(rows[j-1])>=min(rows[j])*tau
print("Cross-degree exact bounded-capacity controls passed")
