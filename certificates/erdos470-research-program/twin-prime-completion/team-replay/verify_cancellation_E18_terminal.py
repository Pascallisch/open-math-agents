"""Verify the finite fringe, four disjoint divisor layers, and exterior controls."""
from fractions import Fraction
import json
from cancellation_E18_terminal_prefix import B, exact_controls


def run():
    small = [1,3,9,11,13]
    sums = {0}
    for t in small:
        sums.update({x+t for x in sums})
    assert 6 not in sums and 18 not in sums and {4,12,17,24} <= sums
    assert 28 == 1+27 and 30 == 3+27
    # In every small-shift case the large old cofactor gives V_A >= 0.89 A.
    assert Fraction(9,20)*(2-Fraction(24,B)) > Fraction(89,100)
    # A=6u+15. An actual twin pair has v=u+2=(A-3)/6.
    # The largest coefficient with nonzero delta is 2v+8 < 0.89A.
    assert B//6 > 36
    assert Fraction(2,6) + Fraction(8,B) < Fraction(89,100)
    assert 66 < Fraction(89,100)*B
    small_representations = {4:[1,3], 12:[3,9], 17:[1,3,13],
                             28:[1,27], 30:[3,27]}
    rows = []
    for d,t in ((-18,4),(-12,12),(-6,17),(6,30),(12,36),(18,42),(24,48)):
        r = d+24
        delta = r-t
        constant = r+18+2*delta
        for coefficient in (t,constant):
            assert coefficient >= 36 or sum(small_representations[coefficient]) == coefficient
        if delta == 0:
            assert r >= 36 or sum(small_representations[r]) == r
        else:
            assert (delta,r+delta) in ((2,8),(1,19))
        # Constant, linear and quadratic coefficients in u; v=u+2.
        assert [2*t+constant, 2*t+2*delta+r+delta+t, t+delta] == [3*r+18,4*r,r]
        rows.append(dict(shift=d,r=r,t=t,delta=delta,constant=constant))
    # Odd valuations in a further block would force four to divide sigma(A).
    assert B%2 and (2*B-24)%4 == 2
    return dict(divisors_through_18=small, missing_small_excesses=[6,18],
                twin_rows=rows, controls=exact_controls())


if __name__ == '__main__':
    print(json.dumps(run(),separators=(',',':')))
