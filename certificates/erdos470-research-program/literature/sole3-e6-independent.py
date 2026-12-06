"""Independent exact shifted-smooth Euler products and quartic congruences."""
from fractions import Fraction
from math import gcd
A,B=42,30
U=min(2**(A+1),2*3**(B+1))
tail=Fraction(U,U-1)*(Fraction(3,2**(A+1))+Fraction(2**A-1,2**(A+1)*3**B))
assert tail<1

def check(excluded, ban5mod8, threshold, expected):
    pset=[]
    for a in range(1,A+1):
        for b in range(B+1):
            p=2**a*3**b-1
            if p<5 or p in excluded or (ban5mod8 and p%8==5):continue
            if pow(2,p-1,p)==1: pset.append(p)
    f=Fraction(4,3)
    for p in pset:f*=Fraction(p+1,p)
    assert len(pset)==expected and f/(1-tail)<threshold
    return len(pset)

print('omit 5,17:  I < 49/25:',check({5,17},False,Fraction(49,25),131))
print('omit 31, exclude 5 mod 8: I < 2:',check({31},True,Fraction(2),127))
for p in (7,11,17):
    assert check({5,p},False,Fraction(2),131 if p==17 else (131 if p in (7,11) else 0))==131
matches=0
for i in range(20):
    for j in range(60):
        if (4*pow(2,4*i,11)*pow(3,4*j,11)-1)%11==0 and (4*pow(2,4*i,31)*pow(3,4*j,31)-1)%31==0 and (4*pow(2,4*i,17)*pow(3,4*j,17)-1)%17==0:
            matches+=1
            assert i%5==2 and j%2==1
            assert (4*pow(2,4*i,41)*pow(3,4*j,41)-1)%41==0
assert matches>0
print('quartic residue contradiction: verified; residue controls:',matches)
