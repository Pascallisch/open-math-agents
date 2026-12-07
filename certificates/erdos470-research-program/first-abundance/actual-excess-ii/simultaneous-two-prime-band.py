#!/usr/bin/env python3
"""Four physical mask rows; two marked primes have repeated blocks."""
from math import prod

def divisors(fs):
    out=[1]
    for p,e in fs: out=[d*p**j for d in out for j in range(e+1)]
    return sorted(out)
def sums(ds):
    out={0}
    for d in ds:out|={d+x for x in out}
    return out
fs=[(3,2),(5,2),(17,1),(19,1),(277,1)]
D=divisors(fs);N=max(D);E=sum(D)-2*N
assert (N,E)==(20130975,70290)
for p,e in fs: assert sum(d for d in D if (N//p)%d==0)<2*(N//p)
K=17*19*277; core=divisors([(17,1),(19,1),(277,1)]);U=sums(core)
L=[340,4726,10266,294];w=3; masks=[1,3,5,15]
for l in L: assert all(l+i in U for i in range(w+1))
assert w>=3-1 and w*(1+3)>=5-1 and w*(1+3+5)>=15-1
low=sum(m*l for m,l in zip(masks,L));high=low+w*sum(masks)
assert (low,high)==(70258,70330) and low<=E<=high
witness=[323,19,3*4709,3*17,5*5263,5*4709,5*277,5*17,15*277,15*19]
assert len(set(witness))==len(witness) and sum(witness)==E
assert all(d<N and N%d==0 and d%9!=0 and d%25!=0 for d in witness)
print('N',N,'E',E,'core',K,'band',low,high,'physical witness',witness)
# Distinct physical control: missing interval hypothesis does not prevent a hit.
N=1575;E=74;K=7
Ds=divisors([(3,2),(5,2),(7,1)])
assert sum(Ds)-2*N==E
for r in (3,5,7): assert sum(d for d in Ds if (N//r)%d==0)<2*(N//r)
assert max(len(set(range(x,x+3)) & sums([1,7])) for x in range(9))<3
witness=[35,21,15,3]
assert sum(witness)==E and len(set(witness))==4
assert all(N%d==0 and d%9!=0 and d%25!=0 for d in witness)
print('control N',N,'E',E,'core U',sorted(sums([1,7])),'witness',witness)
