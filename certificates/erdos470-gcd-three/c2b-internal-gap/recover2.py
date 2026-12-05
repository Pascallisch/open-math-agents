# After an escape q on deficient G core c, add fresh r>q. Report the hole set as low-end window:
# F = largest hole <= s/2; check holes are symmetric (h hole <=> s-h hole) and count holes in [0,F].
import sys
from sympy import divisors, primerange, divisor_sigma
def holes(n):
    D=divisors(n)[:-1]; s=sum(D); B=1
    for t in D: B|=B<<t
    miss=((1<<(s+1))-1)&~B; H=[]; x=miss
    while x: lb=x&-x; H.append(lb.bit_length()-1); x^=lb
    return s,H
c=int(sys.argv[1]); qs=[int(x) for x in sys.argv[2].split(',')]; rhi=int(sys.argv[3])
sc=int(divisor_sigma(c))-c; d=c-sc
s0,H0=holes(c); low0=[h for h in H0 if h<=s0//2]
print('c',c,'s',sc,'d',d,'low holes of c',low0,flush=True)
worst=0
for q in qs:
    s1,H1=holes(c*q); print(' q',q,'holes(cq)',len(H1),flush=True)
    for r in primerange(q+1,rhi):
        if c%r==0: continue
        n=c*q*r
        if 2*n<=int(divisor_sigma(n)): continue
        s,H=holes(n); low=[h for h in H if h<=s//2]
        F=max(low); sym=all((s-h) in set(H) for h in H)
        worst=max(worst,F-q)
        print('  r',r,'holes',len(H),'F',F,'F-q',F-q,'sym',sym,'low',low if len(low)<30 else len(low),flush=True)
print('max F-q',worst)
