"""Enumerate the local residue implications with no factorization or CAS."""
from itertools import product

def symbol(a,p):
    u=pow(a%p,(p-1)//2,p)
    return -1 if u==p-1 else u

def power_sigma(p,e):
    return sum(p**i for i in range(e+1))

assert power_sigma(3,4)==121
assert power_sigma(7,5)==8*3*19*43
assert power_sigma(3,9)==4*11**2*61
assert power_sigma(23,3)==16*3*5*53
for c,d in product(range(2),repeat=2):
    y=3**4*7**5*17**2*23**c*31**d
    for ell,expected in ((11,1),(43,-1)):
        # Every coprime square z² gives one allowed T mod ell.
        vals={(-6*pow(2*y*z*z,-1,ell))%ell for z in range(1,ell)}
        assert len(vals)==(ell-1)//2 and {symbol(t,ell) for t in vals}=={expected}
    y=3**9*7**4*23**3*19**c*29**d
    for E in (6,18):
        mods8=[t for t in (1,3,5,7) if (2*y*t+E)%16==0]
        mods61={(-E*pow(2*y*z*z,-1,61))%61 for z in range(1,61)}
        s5={(-E*pow(2*y*z*z,-1,5))%5 for z in range(1,5)}
        assert len(mods8)==1 and len(mods61)==30 and len(s5)==2
        assert all((1 if mods8[0] in (1,3) else -1)*symbol(t,61)==-1 for t in mods61)
        assert {symbol(t,5) for t in s5}==({-1} if E==6 else {1})
print('All four parity choices and both excesses passed exact local-residue checks.')
