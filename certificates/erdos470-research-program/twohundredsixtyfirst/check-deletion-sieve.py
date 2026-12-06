"""Small independent integer controls for the necessary square test after one deletion."""
from fractions import Fraction
from math import isqrt

C=[125,1350,6235,16107,25270,24135,12955,3025]
def H(t):
    value=0
    for a in C:
        value=value*t+a
    v=value/25
    assert v.denominator==1
    return v.numerator

primes=(7,11,13,17,19,23,29,31,37,41,43,47,53,59,61)
residues={r:{a*a%r for a in range(r)} for r in primes}
for c in (Fraction(10),Fraction(7,5),Fraction(107,5)):
    possible=0
    square=[]
    for i in range(256):
        h=H(c+25*i)
        for d in range(1,65):
            f=8*d*h+(10-d)**2
            passes=all(f%r in residues[r] for r in primes)
            is_square=isqrt(f)**2==f
            assert not is_square or passes
            possible+=passes
            if is_square: square.append((i,d,isqrt(f)))
    print('lattice',c,'pairs',256*64,'residue survivors',possible,'direct exact squares',square)
