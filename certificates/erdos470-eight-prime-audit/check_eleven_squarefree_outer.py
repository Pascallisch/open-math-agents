"""Certify one repeated large prime at the deficit-six prefix 815634435."""
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

certificates = Path(__file__).resolve().parent
sys.path.insert(0, str(certificates))
from check_ten_outer_close import check_scalar_bounds, tight_triples
# This import runs the original core profile, lower-prime and wide-interval scalar checks.
import check_ten_outer_wide

m = 815634435
T, sigma = m-6, 2*m-6
xmin, ymin = m-4, m+26
xmax, ymax, zmax = 4*m//3, 3*m//2, 2*m-20


def cannot_be_abundant(lower):
    p = min(lower)
    return (sigma*prod(a+1 for a in lower)*(p*p+p+1)
            <= 2*m*prod(lower)*p*(p+1))


def verify_outer():
    check_scalar_bounds()
    assert cannot_be_abundant([xmax+1]*4)
    assert cannot_be_abundant([xmin]+[ymax+1]*3)
    assert cannot_be_abundant([xmin, ymin, zmax+1, zmax+1])
    assert cannot_be_abundant([xmin, ymin, ymin, m*m])
    assert zmax < m+xmin and zmax-m <= m-11
    assert T*xmin-2*zmax >= 10*m
    assert 3*T*(3*xmin*(xmin+1)-m) >= 8*m*xmin*(xmin+1)
    print('one-square upper bounds for x, y, z, w', xmax, ymax, zmax, m*m-1)
    threshold = 3*m*m
    assert (xmin+1)*T >= sigma+1 and (1+xmin)**3 > threshold

    counts = [0]*4
    best = [None]*4
    triples = 0
    for x, y, z in tight_triples():
        triples += 1
        assert 6 <= z-x <= 10
        v = m*x*y*z
        sv = sigma*(x+1)*(y+1)*(z+1)
        deficit = 2*v-sv
        assert deficit > 0
        for i, p in enumerate((x, y, z)):
            sw = sv//(p+1)*(p*p+p+1)
            dw = 2*v*p-sw
            assert dw > 0
            w = (sw-1)//dw
            if w > z:
                excess = sw-dw*w
                assert excess > threshold, (i,x,y,z,w,excess)
                counts[i] += 1
                witness = (excess,x,y,z,w)
                if best[i] is None or witness < best[i]:
                    best[i] = witness

        # Upon adjoining w^2, deficiency at vw and abundance at vw^2
        # leave at most one candidate integer, identical to the terminal-square rule.
        w = sv//deficit+1
        excess = sv*(w+1)-deficit*w*w
        if w > z and excess > 0:
            assert excess > threshold, (3,x,y,z,w,excess)
            counts[3] += 1
            witness = (excess,x,y,z,w)
            if best[3] is None or witness < best[3]:
                best[3] = witness

    assert triples == 616331 and counts == [triples]*4
    assert [b[0] for b in best] == [
        62383411946918364690720659940, 34078045304810541091108806636,
        372853627714923559718813376, 405163514465381584955091511560]
    print('triples', triples, 'active counts', counts, 'minimum positive excess witnesses', best)


if __name__ == '__main__':
    verify_outer()
