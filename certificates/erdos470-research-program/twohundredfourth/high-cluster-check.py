"""Literal huge-height additive controls and exact combinatorial inequalities."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, prod

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def divisors(fs):
    ds=[1]
    for p,e in fs:
        ds=[d*p**j for d in ds for j in range(e+1)]
    assert len(ds)==len(set(ds))
    return sorted(ds)

def literal(ds):
    union=[(0,0)]
    peak=1
    for d in ds:
        new=[]
        for x,y in sorted(union+[(a+d,b+d) for a,b in union]):
            if new and x<=new[-1][1]+1:new[-1]=(new[-1][0],max(new[-1][1],y))
            else:new.append((x,y))
        union=new
        peak=max(peak,len(union))
        assert peak<100000
    return union,peak

def has(intervals,a,b):
    return any(x<=a<=b<=y for x,y in intervals)

Kfs=[(3,2),(5,1),(7,1)]
K=prod(p**e for p,e in Kfs)
Kds=divisors(Kfs)
s=sum(Kds[:-1])
old,_=literal(Kds[:-1])
g,delta=3,2
assert has(old,g,s-g)
assert max(a1-b0 for (_,b0),(a1,_) in zip(old,old[1:]))==delta
W=s-2*g+1
# Genuine exact control: every new prime exceeds even the entire
# unscaled divisor total, so a near-zero center is impossible.
ps=[631,641,643,653,659,661,673,751]
m=len(ps)
b,M=min(ps),max(ps)
assert b>sum(Kds)+1 and all(map(prime,ps))
p,q=b,M
d=q-p
R=max(0,(q-W+d-1)//d)
a=p*(2*g+R)+d*g+g
P=prod(ps)
assert 0<d<=W and R<=s-2*g
assert 2*a<=s*b and s*b>=delta*M and (m-1)*s*b>=delta*M*M
assert s*b>=K
seed,_=literal([i*j for i in (1,p,q) for j in Kds[:-1]])
assert has(seed,a,(1+p+q)*s-a)
ds=divisors(Kfs+[(x,1) for x in ps])[:-1]
actual,peak=literal(ds)
assert has(actual,a,sum(ds)-a)
assert not has(actual,sum(Kds)+1,sum(Kds)+1)
print('high cluster control: N =',K*P,'rank =',len(Kfs)+len(ps),'length =',sum(ds)-2*a+1)
print('initial fringe a =',a,'genuine missing low target =',sum(Kds)+1,'literal maximum components =',peak)

# Independent indexing and size comparison by literal product sets
# for every degree, not the proof's closed-form multiplicity alone.
for j in range(2,m+1):
    prev={J:prod(ps[i] for i in J) for J in combinations(range(m),j-1)}
    for Js in combinations(range(m),j):
        J=set(Js)
        w=prod(ps[i] for i in J)
        immediate={tuple(sorted(J-{i})) for i in J}
        swaps={tuple(sorted((J-{i,k})|{u})) for i,k in combinations(J,2) for u in range(m) if u not in J}
        assert not immediate&swaps
        assert len(immediate)==j and len(swaps)==comb(j,2)*(m-j)
        assert sum(prev[t] for t in immediate|swaps)*M*M>=m*b*w
    e=sum(prev.values())
    assert e>=m*b
    assert s*e+1-2*a>=delta*prod(ps[-j:])
print('all degrees matched the swap certificate')

gamma=F(499,500)
assert 10*(1+1/gamma)<21 and 20*gamma>12 and F(21,9)*gamma>2
minK=55335
assert minK**4>48**5 # b^(4/5)>48
smin=gamma*minK
assert F(15,16)*smin>2*26+1
assert F(3,4)*smin>10*26+4+F(2*26,minK)
print('all rational constant comparisons matched')
