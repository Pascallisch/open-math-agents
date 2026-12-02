"""All cases of the prime-sum family where its last three primes are at most E."""
from collections import Counter
from itertools import combinations
from math import isqrt, prod
from sys import argv


M = 815634435
S = 2*M-6
H = (-8,-4,-2,2)


def odd_factors(high):
    marks = bytearray(b'\1')*(high+1)
    for p in range(2,isqrt(high)+1):
        if marks[p]:
            marks[p*p::p] = bytes((high-p*p)//p+1)
    return [p for p in range(3,high+1,2) if marks[p]]


def odd_block(low, size, factors):
    high = low+2*size-2
    primes = bytearray(b'\1')*size
    for p in factors:
        start = max(p*p,low+(-low)%p)
        if start % 2 == 0:
            start += p
        if start <= high:
            i = (start-low)//2
            primes[i::p] = bytes((size-1-i)//p+1)
    return int.from_bytes(primes,'little')


def check(full=True):
    low = 2*M+17
    high = 3*991200103-1-M
    if not full:
        high = low+5_000_000
    # a=E-M and z,t,w drawn from a+{-2,2,4,8}. Generate prime triples
    # through all shifted starting points using segmented byte lanes.
    offsets = tuple(sorted(-h for h in H))
    counts = Counter()
    factors = odd_factors(isqrt(high+8))
    block = 1<<18
    for begin in range(low,high+1,2*block):
        count = min(block,(high-begin)//2+1)
        primes = odd_block(begin-2,count+5,factors)
        lanes = {d:primes>>(4*(d+2)) for d in offsets}
        for triple in combinations(offsets,3):
            active = lanes[triple[0]] & lanes[triple[1]] & lanes[triple[2]]
            data = active.to_bytes(count+5,'little')
            index = data.find(b'\1',0,count)
            while index >= 0:
                a = begin+2*index
                if (M+a)%36 in (6,30):
                    counts['prime_clusters'] += 1
                    u = M*prod(a+d for d in triple)
                    total = S*prod(a+d+1 for d in triple)
                    deficit = 2*u-total
                    assert deficit > 0
                    for k in (-5,-3,-1):
                        q = a-k  # sum x+y, using E=M+x+y+k
                        p,rem = divmod(total*(q+1)-(a+M),deficit)
                        counts['integer_products_tested'] += 1
                        if rem:
                            continue
                        counts['integral_products'] += 1
                        disc = q*q-4*p
                        if disc>=0 and isqrt(disc)**2==disc:
                            raise AssertionError((a,triple,k,p,disc))
                index = data.find(b'\1',index+1,count)
    print('a range:',low,high, 'counts:',dict(counts),flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(len(argv)==1)
