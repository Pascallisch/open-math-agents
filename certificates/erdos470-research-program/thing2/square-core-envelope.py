"""Thing 2: independent exact-arithmetic 31-smooth square envelope."""
from collections import deque
from fractions import Fraction
from math import isqrt, prod

BASES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)

def index(p, e):
    return Fraction(sum(p**j for j in range(e+1)), p**e)

def envelope(Q):
    target = 2*Fraction(Q-1, Q)**2
    work = deque([(Fraction(1), tuple((p,0) for p in BASES))])
    visited = 0
    while work:
        fixed, tails = work.popleft()
        visited += 1
        lo = fixed*prod(index(p,e) for p,e in tails)
        if lo >= 2:
            continue
        hi = fixed*prod(Fraction(p,p-1) for p,e in tails)
        if hi <= target:
            continue
        # This floor is itself an explicit deficient square above the target.
        if lo > target:
            return visited, lo
        assert tails
        (p,e), rest = tails[0], tails[1:]
        work.append((fixed*index(p,e), rest))
        work.append((fixed, rest+((p,e+2),)))
    return visited, None

def is_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

if __name__ == '__main__':
    Q=1039062
    for k in (1048576,Q,Q-1):
        visited, witness = envelope(k)
        assert (witness is None) == (k >= Q)
        print(f'Q={k}: {visited} boxes, violating index={witness}')
    p0 = next(p for p in range(524288,525000) if is_prime(p))
    assert p0 == 524309
    assert Fraction(Q*Q,2*Q-1)+1 < p0
    num = Q*Q*(p0-1)
    den = (2*Q-1)*p0-Q*Q
    assert den>0 and (num-1)//den == 57013110
    print(f'p0={p0}; q <= {(num-1)//den} from q < {Fraction(num,den)}')
