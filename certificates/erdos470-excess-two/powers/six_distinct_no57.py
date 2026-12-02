"""No odd solution of sigma(n)=2n+2 with at most six distinct primes and 5,7 absent."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt, prod

SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def bases(lower, upper, superset):
    for q in range(max(3, lower | 1), upper+1, 2):
        if q in (5, 7):
            continue
        if superset:
            if q in SMALL or all(q % v for v in SMALL):
                yield q
        elif all(q % d for d in range(3, isqrt(q)+1, 2)):
            yield q


def run(superset=False, maximum_distinct=6):
    counts = Counter()
    answers = []

    def search(m, sigma, blocks, previous):
        counts['nodes'] += 1
        counts['maximum bits'] = max(counts['maximum bits'], m.bit_length())
        if sigma >= 2*m:
            if sigma == 2*m+2:
                answers.append((m, blocks))
            return

        # Subsequent prime powers must be larger than the preceding one.
        pending = [(p, x, s) for p, x, s in blocks if p*x > previous]
        fixed_sum = prod(s for p, x, s in blocks if p*x <= previous)
        if gcd(m, fixed_sum) > 1:
            return
        slots = maximum_distinct-len(blocks)
        arity = slots+len(pending)
        if arity == 0:
            return

        def can_reach_abundance(t):
            thresholds = [p*x for p,x,s in pending if p*x >= t]
            numerator = sigma*prod(thresholds)*t**slots
            denominator = m*prod(u-1 for u in thresholds)*(t-1)**slots
            return numerator > 2*denominator

        low = previous+1
        if not can_reach_abundance(low):
            return
        high = (2*m*arity-1)//(2*m-sigma)+1
        assert not can_reach_abundance(high)
        while low+1 < high:
            mid = (low+high)//2
            if can_reach_abundance(mid):
                low = mid
            else:
                high = mid

        for p,x,s in pending:
            if p*x <= low:
                updated = tuple((p,p*x,p*s+1) if base==p else (base,z,v)
                                for base,z,v in blocks)
                search(m*p, sigma//s*(p*s+1), updated, p*x)
        if slots:
            counts['largest new base tested'] = max(counts['largest new base tested'],low)
            for q in bases(previous+1, low, superset):
                if gcd(q,m) == 1 and fixed_sum % q:
                    search(m*q, sigma*(q+1), blocks+((q,q,q+1),), q)

    search(1,1,(),1)
    print('integer superset' if superset else 'prime bases', dict(counts),'answers',answers)
    if answers:
        raise RuntimeError('Inspect the reported tuple before claiming an exclusion')


if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--integer-superset',action='store_true')
    run(parser.parse_args().integer_superset)
