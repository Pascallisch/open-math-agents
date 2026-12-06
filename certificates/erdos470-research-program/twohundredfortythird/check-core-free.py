"""Finite no-core supplier-free abundant control, exact semiperfection certificate."""
from itertools import combinations
from math import gcd,isqrt,prod
import sys

sys.set_int_max_str_digits(20000)  # This script prints only the computed digit count.
x=31
assert 20*49**51>7*50**51  # the asymptotic proof's margin >.7
ps=[q for q in range(x,x**3+1,2) if all(q%d for d in range(2,isqrt(q)+1))]
colors={};groups=[[],[],[]]
for q in ps:
    occupied={c for r,c in colors.items() if (q+1)%r==0}
    assert len(occupied)<3
    c=min(set(range(3))-occupied);colors[q]=c;groups[c].append(q)
chosen=[]; N=S=1
for q in groups[0]:
    chosen.append(q); prevN,prevS=N,S; N*=q;S*=q+1
    if S>2*N:break
else:raise AssertionError('no crossing')
E=S-2*N
assert len(chosen)==1299 and chosen[-1]==27539 and prevS<2*prevN
assert all(S//(q+1)<2*(N//q) for q in chosen)
assert gcd(N,S)==1 and E>0

initial=chosen[:10];P0=prod(initial)
proper=sorted(prod(Q) for j in range(len(initial)) for Q in combinations(initial,j))
s0=sum(proper);assert s0==prod(q+1 for q in initial)-P0
G=[d for d in proper if d<=2000]
bits=1
for d in G:bits|=bits<<d
g,U=2511,17196
assert (bits>>g)&((1<<(U-g+1))-1)==(1<<(U-g+1))-1
for d in proper[len(G):]:
    assert d<=U-g+1;U+=d
assert U>=s0-g
U=s0-g
for q in chosen[10:]:
    assert U-g>=q*g-1;U*=q+1
assert g<=E<=U
print(f'{len(ps)} primes colored; core-free crossing uses {len(chosen)} exterior primes from {chosen[0]} through {chosen[-1]}, strict primitive checks passed')
print(f'gcd(N,sigma(N))={gcd(N,S)}, E has {len(str(E))} digits; exact proper center [g,U] contains E, so this example is semiperfect')
