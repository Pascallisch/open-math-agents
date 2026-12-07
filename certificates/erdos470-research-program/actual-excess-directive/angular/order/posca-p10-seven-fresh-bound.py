"""Director's independent bound for Posca's 631-free seven-fresh-prime case."""
from fractions import Fraction
from math import prod

seed = 317**4
B = 104 * sum(317**i for i in range(5))
C = 105 * seed
L = prod(Fraction(p, p-1) for p in (947,953,967,971,977))
for shift in (157,-1):
    # Five removed blocks have index strictly below L. M >= 947^7.
    floor_index = Fraction(C,B) + min(0,Fraction(shift,B*947**7))
    delta = floor_index/L - 1
    assert delta > 0
    first_excluded = next(p for p in range(2,2000) if Fraction(p,p-1)**2 <= 1+delta)
    assert first_excluded == 1648
    p_min=983
    upper = 1 + Fraction(p_min,1)/(delta*(p_min-1)-1)
    assert 5087 < upper < 5088
    print('shift',shift,'smaller terminal prime <',first_excluded,'larger terminal prime <',upper)
