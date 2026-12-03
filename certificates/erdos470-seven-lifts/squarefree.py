"""An independent interval-union proof for odd squarefree integers of rank at most seven."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from math import isqrt, prod
from pathlib import Path


@cache
def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % t for t in range(3,isqrt(n)+1,2))


@cache
def after(p):
    q = p + 2
    while not prime(q):
        q += 2
    return q


def prefixes(k, factors=(), m=1, sigma=1):
    remaining = k - len(factors)
    if remaining == 2:
        yield factors,m,sigma
        return
    p = after(factors[-1]) if factors else 3
    while True:
        smallest = [p]
        while len(smallest)<remaining:
            smallest.append(after(smallest[-1]))
        if sigma*prod(x+1 for x in smallest) <= 2*m*prod(smallest):
            return
        if sigma*(p+1) < 2*m*p:
            yield from prefixes(k,factors+(p,),m*p,sigma*(p+1))
        p = after(p)


def subset_intervals(factors):
    divisors = [1]
    for p in factors:
        divisors += [p*d for d in divisors]
    sums = [(0,0)]
    for d in sorted(divisors):
        # Either omit d, or add it exactly once to a previously possible sum.
        possible = sorted(sums + [(l+d,r+d) for l,r in sums])
        merged = []
        a,b = possible[0]
        for l,r in possible[1:]:
            if l > b+1:
                merged.append((a,b))
                a,b=l,r
            elif r>b:
                b=r
        merged.append((a,b))
        sums=merged
    return sums


def represented_with_q(intervals, q, target):
    for lo,hi in intervals:
        # target = x + q*y, with x in [lo,hi] and y in a second attainable interval.
        left = (target-hi+q-1)//q
        right = (target-lo)//q
        if left <= right and any(max(left,a)<=min(right,b) for a,b in intervals):
            return True
    return False


def load_reference(path):
    records={}
    for line in path.read_text().splitlines():
        assert line.startswith('DONE ')
        fields=dict(item.split('=',1) for item in line.split()[2:])
        ps=tuple(int(x) for x in fields.pop('prefix').strip(',').split(','))
        assert ps not in records
        records[ps]={k:int(v) for k,v in fields.items()}
    return records


def controls():
    # The known even weird number 70 tests the failure branch for excess 4.
    assert not represented_with_q(subset_intervals((2,5)),7,4)
    # Check exact membership in A(3*5*7) against a bitset on the actual divisors.
    m,q=15,7
    bits=1
    for d in range(1,m*q+1):
        if m*q%d==0:
            bits |= bits<<d
    intervals=subset_intervals((3,5))
    assert all(represented_with_q(intervals,q,t)==bool(bits>>t&1) for t in range(bits.bit_length()+1))


def check(k, reference=None):
    count = Counter()
    for small,m,s in prefixes(k):
        count['prefixes'] += 1
        initial_cores=count['cores']
        initial_rescued=count['final prime used']
        deficit=2*m-s
        assert deficit>0
        first=max(small[-1]+2 if small else 3,(s//deficit+1)|1)
        upper=(s+isqrt(s*(s+deficit)-1))//deficit
        for p in range(first,upper+1,2):
            if not prime(p):
                continue
            h=s*(p+1)
            d=2*m*p-h
            assert d>0
            intervals=subset_intervals(small+(p,))
            assert intervals[0][0]==0 and intervals[-1][1]==h
            count['cores']+=1
            for (_,end),(start,_) in zip(intervals,intervals[1:]):
                gap_low, gap_high=end+1,start-1
                qlo=max(p+1, (h-gap_high+d-1)//d)
                qhi=min((h-1)//d, (h-gap_low)//d)
                for q in range(qlo|1,qhi+1,2):
                    if not prime(q):
                        continue
                    e=h-d*q
                    assert 0<e<m*p*q and gap_low<=e<=gap_high
                    if not represented_with_q(intervals,q,e):
                        raise ArithmeticError(('exact odd weird candidate',small+(p,q),m*p*q,e))
                    count['final prime used']+=1
        if reference is not None:
            recorded=reference.pop(small)
            assert recorded['weird']==recorded['flagged']==0
            assert recorded['rescued']==recorded['primeq']==count['final prime used']-initial_rescued
            exact=count['cores']-initial_cores
            surplus=recorded['cores']-exact
            assert 0<=surplus<=sum(prime(x) for x in range(max(upper+1,first),upper+4))
    if reference is not None:
        assert not reference
    return count


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    # Two odd primes, including arbitrary positive powers, have index below 15/8.
    controls()
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--posca-transcript',type=Path,help='optional rank-seven C transcript')
    args=parser.parse_args()
    for k in range(3,8):
        reference=load_reference(args.posca_transcript) if k==7 and args.posca_transcript else None
        c=check(k,reference)
        print('rank',k,'prefixes',c['prefixes'],'cores',c['cores'],'final prime used',c['final prime used'],flush=True)
