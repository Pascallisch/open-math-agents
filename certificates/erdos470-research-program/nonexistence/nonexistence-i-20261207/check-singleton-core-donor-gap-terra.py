"""Finite physical control for the conditional singleton donor inequality."""
from fractions import Fraction
H=315;r=13;N=H*r;S=309;D=6;E=546;g=3
proper=[d for d in range(1,H) if H%d==0]
assert sum(proper)==S and sum(proper)+H==624
sums={0}
for d in proper:sums|={x+d for x in tuple(sums)}
assert all(x in sums for x in range(g,S-g+1))
assert E==sum(d for d in range(1,N+1) if N%d==0)-2*N
k=E//r;u=max(x for x in sums if x<=k-1);L=k-1-u
assert (k,u,L)==(42,41,0)
assert Fraction((D+k-1)*S-2*H,624)-Fraction(g,r)==Fraction(4583,208)>0
w=[455,65,13,1,3,9]
assert sum(w)==E and len(w)==len(set(w)) and all(N%d==0 and d<N for d in w)
print('PASS: finite bank interval, same-E donor and row witness')
