"""Nonunitary extensions of 906465: cores Y' = 3^a 5^b 7^c 89^d 97^e (all exponents >= 1)."""
from math import gcd, prod
from itertools import product
def divs_f(f):
    ds=[1]
    for p,a in f:ds=[d*p**i for d in ds for i in range(a+1)]
    return sorted(ds)
def sums(vals):
    a=1
    for v in vals:a|=a<<v
    return a
def info(f):
    n=prod(p**a for p,a in f);ds=divs_f(f);S=sum(ds);s=S-n
    A=sums(ds[:-1])
    if S>=2*n:return n,dict(status='abundant',E=S-2*n,E_in_P=bool(A>>(S-2*n)&1))
    hol=((1<<(s+1))-1)^A
    low=hol&((1<<(s//2+1))-1);F=low.bit_length()
    H=[h for h in range(F) if low>>h&1]
    cen=((1<<(s-2*F+1))-1)<<F
    g=gcd(2*n,S)
    lowE=[k for k in range(g,F,g) if k in H]
    return n,dict(status='deficient',s=s,D=2*n-S,g=g,F=F,H=H,adjacent_holes=bool(hol&(hol>>1)),
                  center=(A&cen)==cen,low_multiples_of_g_on_holes=lowE,chain_p1=(s-2*F+1)//2)
print('3^2 base',info([(3,2),(5,1),(7,1),(89,1),(97,1)]))
for b,c,d,e in product(range(1,4),range(1,4),range(1,3),range(1,3)):
    f=[(3,1),(5,b),(7,c),(89,d),(97,e)]
    if prod(p**a for p,a in f)>3*10**8:continue
    print((1,b,c,d,e),info(f),flush=True)
