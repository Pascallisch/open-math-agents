"""Check the disjoint divisor families by exact truncated subset sums."""
from itertools import combinations
from math import prod
from sympy import factorint, divisors

def mask(values, limit):
    allowed = (1 << (limit + 1)) - 1
    reachable = 1
    for value in values:
        if value <= limit:
            reachable |= (reachable << value) & allowed
    return reachable

def verify(n, outside):
    factors = factorint(n)
    body = n // prod(p ** factors[p] for p in outside)
    rows = list(divisors(body))
    for p in outside:
        rows.extend(p * d for d in divisors(body * p ** (factors[p] - 1)))
    bound = min(a*b for a,b in combinations(outside,2))
    actual = divisors(n)[:-1]
    assert len(set(rows)) == len(rows) and set(rows) <= set(actual)
    assert mask(rows,bound-1) == mask(actual,bound-1)
    return len(outside), sum(factors[p]>1 for p in outside), bound, mask(rows,bound), mask(actual,bound)

def main():
    counts = {}
    for n in range(3,10001,2):
        support = tuple(factorint(n))
        for k in range(2,len(support)+1):
            for outside in combinations(support,k):
                _,rep,_,_,_ = verify(n,outside)
                counts[k,rep] = counts.get((k,rep),0)+1
    print('Odd N through 10000 by (selected bases, repeated selected bases):',sorted(counts.items()))
    _,_,b,thin,full = verify(1225,(5,7))
    assert b==35 and not (thin>>b)&1 and (full>>b)&1
    print('N=1225, (5,7): 35 is the first discrepancy.')
    _,_,b,thin,full = verify(70,(2,5))
    assert b==10 and not(thin>>4)&1 and not(full>>4)&1
    print('N=70: true weird control at excess 4.')
    omitted=(5,9,15,45)
    assert sum(omitted)==sum(divisors(1575))-3150==74 and all(1575%d==0 for d in omitted)
    print('N=1575: excess 74 represented by',omitted)
if __name__=='__main__':
    main()
