"""Independent finite cover for up to three odd prime divisors of sigma(N)."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import isqrt, prod


BOUND = 400_000
SCALE = 10**14
TRIPLES = ((3,7,19),(3,13,19))


def prime(n):
    return n >= 2 and all(n % h for h in range(2,isqrt(n)+1))


def groups():
    small = [p for p in range(3,127,2) if prime(p)]
    scales = defaultdict(int)
    indices = defaultdict(list)
    for m in range(2,BOUND+1,2):
        odd = m // (m & -m)
        support = []
        for p in small:
            if odd % p == 0:
                support.append(p)
                while odd % p == 0:
                    odd //= p
            if odd == 1 or len(support) > 3:
                break
        if odd != 1 or len(support)>3:
            continue
        key = tuple(support)
        scales[key] += SCALE//m
        if prime(m-1):
            indices[key].append(m-1)
    return scales, indices


def classify():
    scales, indices = groups()
    @cache
    def data(s):
        keys = [t for k in range(len(s)+1) for t in combinations(s,k)]
        known = F(sum(scales[t] for t in keys), SCALE)
        primes = [p for t in keys for p in indices[t] if p not in s]
        base = F(prod(p+1 for p in primes),prod(primes))
        mass = prod((F(p,p-1) for p in s),start=F(1))
        return known, base, mass

    def upper(prefix, least=2, left=0, omit=()):
        known, base, mass = data(prefix)
        # An omitted base is present in the product exactly once.
        for p in omit:
            assert prime(p) and p not in prefix and p+1 <= BOUND
            h=p+1
            for r in (2,)+prefix:
                while h%r==0:
                    h//=r
            assert h==1
            base *= F(p,p+1)
        unseen = mass*F(least,least-1)**left - known
        assert 0 <= unseen < 1
        return base/(1-unseen)

    ps = [q for q in range(3,127,2) if prime(q)]
    assert upper(())<2 and upper((),17,3)<2
    finite = [0,0,0]
    possible = []
    for r in ps:
        if r>=17:break
        assert upper((r,))<2 and upper((r,),53,2)<2
        finite[0]+=1
        for s in ps:
            if not r<s<53:continue
            assert upper((r,s))<2 and upper((r,s),127,1)<2
            finite[1]+=1
            for t in ps:
                if t<=s:continue
                finite[2]+=1
                if upper((r,s,t))>=2:
                    assert data((r,s,t))[1]>2
                    possible.append((r,s,t))
    assert tuple(possible)==TRIPLES
    for s, forced in ((TRIPLES[0], (5,11,31,41,71)),(TRIPLES[1],(5,11,31,71))):
        assert all(upper(s,omit=(p,))<2 for p in forced)
    last=upper(TRIPLES[1],omit=(151,191))
    assert last < F(1999,1000)
    print('independent cover widths',*finite,'surviving alphabets',possible)
    print('joint-omission upper index below', (last.numerator*100000//last.denominator+1)/100000)


def characters():
    for qs, test in ((TRIPLES[0],(11,31,41,71)),(TRIPLES[1],(11,31,71,151)),
                     (TRIPLES[1],(11,31,71,191))):
        bases=(2,)+qs
        survive=[]
        for exps in product(range(5),repeat=4):
            n=prod(b**f for b,f in zip(bases,exps))
            if all(pow(n,(p-1)//5,p)==1 for p in test):
                survive.append(exps)
        assert survive==[(0,0,0,0)]
        print('character tests',test,'only the zero residue vector survives')
    for x in range(1,10000,5):
        assert (x**5-1)%25==0


if __name__=='__main__':
    classify()
    characters()
