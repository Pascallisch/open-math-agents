"""Deterministic coloring, actual primitive crossing, and exact semiperfection check."""
from itertools import combinations
from math import gcd,isqrt,prod

x=31;B=3;H=9;sigH=13
ps=[q for q in range(x,x**B+1,2) if all(q%d for d in range(2,isqrt(q)+1))]
colors={};classes=[[] for _ in range(B)]
for q in ps:
    used={c for r,c in colors.items() if (q+1)%r==0}
    assert len(used)<B
    c=min(set(range(B))-used);colors[q]=c;classes[c].append(q)
scale=10**14
picked=max(classes,key=lambda cls:sum(scale//q for q in cls))
P=S=1
for i,q in enumerate(picked):
    oldP,oldS=P,S;P*=q;S*=q+1
    if sigH*S>2*H*P:break
else:raise AssertionError('no crossing')
chosen=picked[:i+1]
assert len(chosen)==24 and chosen[-1]==151
N=H*P;sigN=sigH*S;E=sigN-2*N
assert sigH*oldS<2*H*oldP
assert all(sigH*(S//(q+1))<2*(N//q) for q in chosen)
assert 4*S<2*(N//3)
assert gcd(N,sigN)==9 and gcd(P,sigN)==1

# A separate small exact subset sum supplies a center in the first ten factors.
initial=chosen[:10];P0=prod(initial)
proper=sorted(prod(A) for n in range(len(initial)) for A in combinations(initial,n))
s0=sum(proper);seed=[d for d in proper if d<=2000]
bits=1
for d in seed:bits|=bits<<d
g,U=2511,17196
assert (bits>>g)&((1<<(U-g+1))-1)==(1<<(U-g+1))-1
for d in proper[len(seed):]:
    assert d<=U-g+1;U+=d
assert U>=s0-g
U=s0-g
for q in chosen[10:]:
    assert U-g>=q*g-1;U*=q+1
assert g<=E<=U
print(f'B={B}, x={x}, H={H}: {len(ps)} primes colored, {len(chosen)} exterior primes at first crossing, last={chosen[-1]}')
print(f'Strict primitive abundant; gcd(N,sigma(N))={gcd(N,sigN)}; E has {len(str(E))} digits; exact interval [{g}, U] contains E, so semiperfect')
