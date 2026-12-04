"""Exact arithmetic checks for the director's rigorous mean and width filters."""
from fractions import Fraction
from itertools import product
from math import comb

B=271878144
for k in range(7,15):
    raw=sum((k-j)*(3*j*j-4*j+1) for j in range(1,k))/Fraction(k)
    assert raw==Fraction((k-2)*(k-1)*(3*k+1),12)
    # Translate the narrowest possible odd base array to arbitrary origin.
    # Its upper-minus-lower cut is least among all legal odd arrays.
    for shifts in product((0,1),repeat=k):
        values=[2*i-e for i,e in enumerate(shifts)]
        total=sum(values)
        for a in range(1,k):
            diff=Fraction(total-sum(values[:a]),k-a)-Fraction(sum(values[:a]),a)
            assert diff>=k-1
for w in (32974,32975,32976,32977,32978,32979,32980):
    D=w+1;k=7
    rad=4*(k*B-D)**3-k*D**2*(k*B)*(k*B+1)
    refined=Fraction(D*D,4)-Fraction(13*D-45,7)
    R=refined*B*(B+Fraction(1,k))/(B-Fraction(D,k))**3
    print('width',w,'unrefined margin',rad,'refined bound < 1?',R<1)
assert (Fraction(7,1)/Fraction(102,100)**3-Fraction(2,1)/Fraction(99,100)**3)>4
print('All matched-mean cuts passed at k=7 to 14 over all termwise shift patterns.')
