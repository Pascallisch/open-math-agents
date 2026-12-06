# Profile (2,2,1) of the minimum-deficiency near triple: C odd, sigma(C)=2C-6,
# fresh primes p=C-4, q=C-2, r=C+2, N=C p^2 q^2 r.  Any subset sum of divisors of N
# is sum over rows p^i q^j r^k of d_row*row with d_row in Y(C) (subset sums of divisors of C).
import sympy as sp
from itertools import product
C=sp.symbols('C')
p,q,r=C-4,C-2,C+2
def sig(x,e): return sum(x**i for i in range(e+1))
for prof in [(2,2,1),(2,1,2),(1,2,2)]:
    E=sp.expand((2*C-6)*sig(p,prof[0])*sig(q,prof[1])*sig(r,prof[2])-2*C*p**prof[0]*q**prof[1]*r**prof[2])
    rows={}
    for i,j,k in product(range(prof[0]+1),range(prof[1]+1),range(prof[2]+1)):
        rows.setdefault(i+j+k,[]).append(sp.expand(p**i*q**j*r**k))
    lead=sp.Poly(E,C).LC(); n3=len(rows[3]); n2=len(rows[2])
    print(prof,'E =',E,'| rows deg3',n3,'deg2',n2,'| leading',lead,'vs max with digits<=4 on deg3:',4*n3+2*n2)
    if prof!=(2,2,1): continue
    # (a) any degree>=4 row exceeds E; (b) digit >=45 on a degree-3 row exceeds E
    bad=[]
    for deg in rows:
        if deg>=4:
            for w in rows[deg]: bad.append(sp.expand(w-E))
    for w in rows[3]: bad.append(sp.expand(45*w-E))
    # (c) with degree-3 digits <=4 and all lower digits <= sigma(C)=2C-6, the total is below E
    U=sp.expand(4*sum(rows[3])+(2*C-6)*(sum(rows[2])+sum(rows[1])+sum(rows[0])))
    bad.append(sp.expand(E-U))
    for f in bad:
        # find the largest real root; positivity beyond it
        rts=[float(x) for x in sp.Poly(f,C).real_roots()]
        assert sp.Poly(f,C).LC()>0
        print('  positive for C >',max(rts) if rts else '-inf', ' :', sp.Poly(f,C).all_coeffs()[:3],'...')
    print('  E - U =',E-U)
