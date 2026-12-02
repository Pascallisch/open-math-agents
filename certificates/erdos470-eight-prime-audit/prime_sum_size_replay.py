"""Disprove sizes outside the announced interval by boxing the sum and gap of x,y."""
from math import prod

CORE = 815_634_435
LOWER = 68 * 10**53
UPPER = 106 * 10**53
FIRST = CORE + 100_001
LAST_X = 864_422_822
LAST_Y = 917_238_237
TOP_EXCESS = 2_544_896_778


def block_bound(total, gap):
    q, qend = total
    delta, dend = gap
    xmin = max(FIRST, (q - dend + 1) // 2, (CORE + q - 5) // 3 + 1)
    xmax = min(LAST_X, (qend - delta) // 2)
    ymin, ymax = (q + delta + 1) // 2, min(LAST_Y, (qend + dend) // 2)
    if xmin > xmax or ymin > ymax:
        return True
    small = (xmin, ymin, q - 7)
    large = (xmax, ymax, qend + 7)
    v = CORE * prod(small)
    w = CORE * prod(large)
    A = (2*CORE-6) * prod(i+1 for i in small)
    B = (2*CORE-6) * prod(i+1 for i in large)
    tmin = CORE + q - 4
    if (2*v-A)*tmin <= A or 2*w <= B:
        return False
    # For H=tw, use bounds on the product directly at either target size.
    upper_impossible = UPPER * ((2*v-A)*tmin-A) >= w*A*tmin*(tmin+1)
    lower_impossible = (LOWER * (2*w-B)**2 <= 4*v*B*B
                        or LOWER < v*tmin*(tmin+2))
    # Remove boxes that fail abundance with the smallest possible t,w.
    deficient = A*(tmin+1)*(tmin+3) <= 2*v*tmin*(tmin+2)
    return deficient or (upper_impossible and lower_impossible)


def partition(span):
    lo, hi = span
    middle = (lo + hi) // 2
    return (lo, middle), (middle+1, hi)


def verify():
    pending = [((2*FIRST+2, TOP_EXCESS-CORE+5), (2, LAST_Y-FIRST))]
    checked = 0
    while pending:
        total, gap = pending.pop()
        checked += 1
        if block_bound(total, gap):
            continue
        if total[1]-total[0] >= gap[1]-gap[0]:
            assert total[0] < total[1]
            pending.extend((part, gap) for part in partition(total))
        else:
            assert gap[0] < gap[1]
            pending.extend((total, part) for part in partition(gap))
    print("sum-gap boxes",checked,"strict size bounds",LOWER,UPPER)


if __name__ == "__main__":
    verify()
