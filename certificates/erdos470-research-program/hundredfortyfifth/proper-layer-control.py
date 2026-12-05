from fractions import Fraction as F
from math import isqrt,prod

def isprime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

c=585
d=[x for x in range(1,c) if c%x==0]
s=sum(d)
a={0}
for x in d:a|={t+x for t in a}
av=sorted(a)
gap=max(y-x for x,y in zip(av,av[1:]))
seed=[p for p in range(437,874) if isprime(p)][:37]
qs=seed+[1327,1361]
assert all(isprime(q) and c%q for q in qs)
assert range(36,472)[-1]==471 and all(t in a for t in range(36,472))
assert (s,gap,seed[0],seed[-1])==(507,2,439,661)
oldL=471-36+1
assert max(y-x for x,y in zip(seed,seed[1:]))<=oldL
assert seed[0]+seed[1]-seed[-1]<=oldL
A=36+seed[0]
L0=s+sum(seed)-2*A+1
R=max(F(y,x) for x,y in zip(qs,qs[1:]))
recip=(s-1)*sum(F(1,q) for q in qs)
assert L0>=(gap+1)*min(qs) and 2<R<=1+F(s-1,gap+1) and recip>=gap
K=F(s+c,c)
sat=lambda P:prod(F(q,q-1) for q in P)
once=lambda P:prod(F(q+1,q) for q in P)
assert K*sat(seed)<2
assert (1+F(1,3))*sat(qs)<2
for q in qs[-2:]:
    assert K*once([r for r in qs if r!=q])<2
E=(s+c)*prod(q+1 for q in qs)-2*c*prod(qs)
assert E>A
print('q bases',qs)
print('anchor',A,'seed cardinality',L0,'max ratio',R,'gap',gap,
      'reciprocal condition', recip>gap)
print('both singleton removals deficient; minimum excess has',len(str(E)),'decimal digits')
