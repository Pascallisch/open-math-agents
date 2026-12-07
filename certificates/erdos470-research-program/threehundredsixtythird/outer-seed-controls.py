from pathlib import Path
from runpy import run_path
from math import isqrt,prod
R=run_path(str(Path(__file__).resolve().parents[1]/'threehundredsixtyfirst'/'carry_lattice.py'))
D,E=R['divisors'],R['sums']
prime=lambda n:n>1 and all(n%d for d in range(2,isqrt(n)+1))
cases=0
kinds=set()
for A in (315,1155):
    T=A-6; M=2*A-6
    old=D(A)
    P=E(old[:-1])
    assert P==((1<<(T+1))-1)^((1<<2)|(1<<(T-2)))
    Y=P|(P<<A)
    bases=[p for p in range(A-2,A+75,2) if prime(p) and A%p]
    for i,p in enumerate(bases[:7]):
        for q in bases[i+1:i+6]:
            if 3*p>=4*A or 2*q>=3*A:continue
            d=q-p
            k=6 if d==2 else 3 if d<12 else 1
            g=M+3*p+k*q
            assert g<15*A
            got={x%p for x in range(M+1) if (Y>>x)&1}
            assert all(r in got or (r-k*q)%p in got for r in range(p))
            S=M+T*(p+q)
            z=E(old+[p*a for a in old[:-1]]+[q*a for a in old[:-1]])
            cover=((1<<(S-2*g+1))-1)<<g
            assert z&cover==cover
            cases+=1;kinds.add(k)
print('actual literal seed intervals',cases,'shift coefficients',sorted(kinds))
assert kinds=={1,3,6}
