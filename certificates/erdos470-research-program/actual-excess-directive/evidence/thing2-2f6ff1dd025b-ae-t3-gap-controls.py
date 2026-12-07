"""Literal polynomial bitsets and divisor arithmetic for AE-T3."""
from math import gcd,prod
from sympy import divisors,divisor_sigma,factorint
from itertools import combinations
sg=lambda x:int(divisor_sigma(x))
div=lambda x:list(map(int,divisors(x)))
def S(ds,cap=None):
    b=1
    for d in ds:b|=b<<d
    return {i for i in range((b.bit_length() if cap is None else min(cap+1,b.bit_length()))) if b>>i&1}
def G(ds):
    r=0;g=0
    for d in ds:g=max(g,d-r);r+=d
    return g
def verify(N,E,w):
    assert sg(N)-2*N==E
    fact=factorint(N)
    de=[2*(N//p)-sg(N//p) for p in fact]
    assert min(de)>0
    assert len(set(w))==len(w) and all(0<d<N and N%d==0 for d in w) and sum(w)==E
    print(N,E,fact,de,'physical witness',w)
a=0
for m in range(1,351,2):
    D=div(m);A=S(D)
    assert G(D)==max(v-u for u,v in zip(sorted(A),sorted(A)[1:]))
    for U in D:
        d=[x for x in D if x<=U];B=S(d)
        assert G(d)==max(v-u for u,v in zip(sorted(B),sorted(B)[1:]))
        a+=1
print('literal max-gap checks:',a)
for seed,p,v in [(45,7,2),(45,13,1),(15,7,2),(21,5,3),(9,3,2)]:
    if gcd(seed,p)>1:continue
    G0=G(div(seed))
    if (p-1)*G0<=sg(seed):assert G(div(seed*p**v))<=G0
verify(442365,6,(1,5))
assert 6<3+5
verify(8415,18,(1,17))
K=9;T=8415//K;A=S(div(K))
poss=[]
for x,y in combinations(div(T)[1:-1],2):
 for h in set(div(T))-{1,T,x,y}:
  for b in A-{0}:
   for k in A:
    if 18-(x+y)*b-h*k in A:poss.append((x,y,h,b,k))
assert not poss and A=={0,1,3,4,9,10,12,13}
verify(6435,234,(39,195))
# K=9, n=1, x=5, y=13, h=11, k=3, unit digits 3 and 4.
assert ((234-11*3-4+17)//18,(234-11*3-3)//18)==(11,11)
D=[d for d in div(9) if d<=11]
assert sum(D)==13 and 11 not in S(D)
print('6435: nonempty unit window [11,11], mass 13, exact miss, max gap',G(D))
# K=45, T=13*17*79, n=g=3, k=1, normalized unit interval [0,11].
N=785655;K=45;E=1170;e=E//3;W=10
assert set(range(0,34,3)).issubset(S(div(K))) and 36 not in S(div(K))
L=(e-79-11+W-1)//W;U=(e-79)//W
D=[d for d in div(K) if d<=U]
assert (L,U,G(D),sum(D))==(30,31,2,33)
assert U-L+1==G(D) and U<2*L-2
P=(1,5,9,15)
w=(1,3,5,9,15,3*79)+tuple(x*d for x in (13,17) for d in P)
verify(N,E,w)
print('785655: [30,31] meets size-2 gap bound; normalized unit digits x=1 or 11 available.')
