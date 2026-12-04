"""Audit the selected odd squarefree cores, using mixed layers at every positive excess."""
import gzip
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORE_DIGEST = 'a219742b95c114a84b0af7cecc631ca03724bc252e01006a88b411fce43c00e2'
FAC_DIGEST = '455fbbe3222ed2a2c9bef5d9580d56ece9756b7ea70c32526ed5a24276da3d2b'
SUBSETS_DIGEST = 'f71e91f8d43b5a2873826935fb09687c14d0a1037f30e95977cbca8c7d160b2a'
EXCESS_CAP = 1 << 20


@lru_cache(None)
def prime(p):
    return p == 2 or (p >= 3 and p%2 == 1 and all(p%i for i in range(3,isqrt(p)+1,2)))


def archive(name, digest):
    data = gzip.decompress((ROOT/name).read_bytes())
    assert sha256(data).hexdigest() == digest
    return data.splitlines()


def floor_sum(n,m,a,b):
    # Sum of floor((a*i+b)/m) for 0<=i<n.
    total = 0
    while n:
        quotient, a = divmod(a, m)
        whole, b = divmod(b, m)
        total += quotient*n*(n-1)//2 + whole*n
        y = a*n+b
        if y < m:
            break
        n, b = divmod(y,m)
        m,a = a,m
    return total


def residue_count(low,high,h,m,width):
    if high < low:
        return 0
    a = (-h)%m
    off = a*low + m-1
    n = high-low+1
    return floor_sum(n,m,a,off)-floor_sum(n,m,a,off-width)


def prove_seed(factors):
    coins = [1]
    for p in factors:
        coins += [p*x for x in coins]
    coins.sort()
    proper = coins[:-1]
    running = 0
    gap = 0
    for x in proper:
        gap = max(gap,x-running)
        running += x
    total = running
    # Use the longest initial sum of small weights that fits the exact bit vector.
    prefix_sum = 0
    exact = 1
    first_rest = 0
    while first_rest < len(proper):
        x = proper[first_rest]
        if prefix_sum+x > 850_000:
            break
        exact |= exact << x
        prefix_sum += x
        first_rest += 1
    if not prefix_sum:
        return None
    missing = (~exact) & ((1 << (prefix_sum//2+1))-1)
    g = max(1,missing.bit_length())
    if 2*g > prefix_sum:
        return None
    for x in proper[first_rest:]:
        if x > prefix_sum-2*g+1:
            return None
        prefix_sum += x
    assert prefix_sum == total
    # All integers from g-old to total-g-old are covered. Improve below that
    # interval with every small proper divisor, and reflect by complement.
    bits = 1
    lowmask = (1 << g)-1
    for x in proper:
        if x >= g:
            break
        bits = (bits | bits<<x) & lowmask
    return max(1,(lowmask & ~bits).bit_length()), gap


@lru_cache(None)
def interval(factors):
    """Return h, sigma(h), and certified (central margin, maximum gap)."""
    if not factors:
        return 1,1,None
    p = factors[-1]
    h,sig,previous = interval(factors[:-1])
    new_h,new_sig = h*p,sig*(p+1)
    if previous:
        g,gap = previous
        s = sig-h
        if p*gap <= s-2*g+1 and h <= (p+1)*s-2*g+1:
            return new_h,new_sig,previous
    if len(factors) <= 10:
        return new_h,new_sig,prove_seed(factors)
    return new_h,new_sig,None


def check_small(rows, certificates):
    remaining = {}
    for line in certificates:
        h,p,q,e,*subset = map(int,line.split())
        key = (h,p,q)
        assert key not in remaining
        n = h*p*(q or 1)
        assert len(set(subset)) == len(subset) and sum(subset) == e
        assert all(0 < d < n and n%d == 0 for d in subset)
        remaining[key] = e
    count = Counter()
    for h,s,f in rows:
        if h.bit_length() >= 50:
            break
        d = 2*h-s
        # 4h/d is larger than the exact upper endpoint.
        for p in range(3,4*h//d+1,2):
            if not prime(p) or h%p == 0:
                continue
            difference = d*p-s
            if difference <= 0:
                assert remaining.pop((h,p,0)) == -difference
                count['nondeficient prefixes'] += 1
            else:
                # E is even. An extra endpoint with E=0 is already semiperfect.
                upper = s*(p+1)//difference
                for q in range(p+2,upper+1,2):
                    if not prime(q) or h%q == 0:
                        continue
                    excess = s*(p+1)-difference*q
                    if excess > 0:
                        assert remaining.pop((h,p,q)) == excess
                        count['abundant pairs after deficient prefix'] += 1
        count['small cores'] += 1
    assert not remaining
    return count


def prove_large(h,s,f,stats):
    deficiency = 2*h-s
    L = max(3,s//deficiency+1)
    U = (s+isqrt(2*h*s))//deficiency
    Q = 0 if U < L else (s*(L+1)-2)//(deficiency*L-s)
    assert s//2 > EXCESS_CAP//2
    # Q is the uniform bound from the smallest permitted p. Taking the other
    # prime as large as U gives a safely wider product box than a convex fit.
    assert residue_count(L*(L+1), U*Q, h,s//2,EXCESS_CAP//2) == 0
    for dropped in (0,1):
        # The complementary multiplier is p*q, or f[0]*p*q; both deficient.
        t = (f[0] if dropped else 1)
        H, sig, bounds = interval(f[dropped:])
        if not bounds:
            continue
        g,gap = bounds
        B = sig-H
        if H < g or g > EXCESS_CAP:
            continue
        if dropped and t*gap > B-2*g+1:
            continue
        T = (1+t)*B if dropped else B
        if U*gap > T-2*g+1 or (U >= L and Q*gap > (L+1)*T-2*g+1):
            continue
        # Every abundant hp with larger excess is semiperfect by mixed layers.
        # At E'=0 it is perfect. Check any remaining extremely small E' directly.
        for p in range(max(3,(s-g)//deficiency+1),s//deficiency+1):
            e = s-deficiency*p
            if e<=0 or h%p == 0 or not prime(p):
                continue
            assert e < g
            divisors = [1]
            for q in (*f,p):
                divisors += [q*x for x in divisors if q*x <= e]
            available = 1
            mask = (1 << (e+1))-1
            for x in divisors:
                available = (available | available<<x) & mask
            assert available >> e
            stats['tiny represented first excesses'] += 1
        stats['full core' if not dropped else 'smallest prime removed'] += 1
        stats['largest margin'] = max(stats['largest margin'],g)
        return True
    return False


def main():
    assert [floor_sum(20,17,a,51+a) for a in range(19)] == [
        sum((a*i+51+a)//17 for i in range(20)) for a in range(19)]
    assert residue_count(17,97,19,31,8) == sum(0<(-19*t)%31<=8 for t in range(17,98))
    factor_lines = archive('selected-core-factors.txt.gz',FAC_DIGEST)
    canonical = sha256()
    rows = []
    previous = 0
    for line in factor_lines:
        h,s,*f = map(int,line.split())
        assert previous < h and 0 < s < 2*h and gcd(s,h)==1 and s%2==0
        assert f == sorted(set(f)) and all(p>2 and prime(p) for p in f)
        assert prod(f)==h and prod(p+1 for p in f)==s
        canonical.update(f'{h} {s}\n'.encode())
        rows.append((h,s,tuple(f)))
        previous = h
    assert canonical.hexdigest()==CORE_DIGEST and len(rows)==34462
    stats = check_small(rows,archive('small-all-excess-subsets.txt.gz',SUBSETS_DIGEST))
    print("small",dict(stats),flush=True)
    big=Counter()
    pending=[]
    for h,s,f in rows:
        if h.bit_length()>=50 and not prove_large(h,s,f,big):
            pending.append(h)
    print("large",dict(big),flush=True)
    print("uncovered count",len(pending),"first",pending[:2],flush=True)
    assert not pending
    assert big['full core']+big['smallest prime removed']==33351
    print("all 34462 selected inputs covered at every positive excess and all sizes of two fresh distinct primes")


if __name__=='__main__':
    main()
