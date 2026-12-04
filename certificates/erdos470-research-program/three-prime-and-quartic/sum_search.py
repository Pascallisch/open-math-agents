"""Independent excess-two audit by a cutoff on q and a congruence for p+q."""
import json
import sys
from math import gcd, isqrt


def sieve(limit):
    table = bytearray(b'\x01') * (limit + 1)
    table[:2] = bytes(2)
    for n in range(2, isqrt(limit)+1):
        if table[n]:
            first = n*n
            table[first::n] = bytes((limit-first)//n + 1)
    return table


def audit_pair(h, sigma, target, r):
    gap = 2*h - sigma
    divisor = gcd(gap, sigma)
    if target % divisor:
        return [], 0, 0
    # The choice of Q affects cost only. Every solution lies on one side of Q.
    big = max(2 + 2*sigma//gap, (sigma * (isqrt(gap)+1))//gap + 1)
    minp = max(r+1, sigma//gap+1)
    def quotient(x):
        return (sigma*(x+1)-target)//(gap*x-sigma)
    if quotient(minp) <= r:
        return [], 0, 0
    solutions = []
    maxp = quotient(big)
    trials = 0
    for p in range(minp, maxp+1):
        trials += 1
        linear = gap*p-sigma
        numer = sigma*(p+1)-target
        q, rem = divmod(numer, linear)
        if rem == 0 and q > big and q > p:
            solutions.append((p,q))
    mod = gap//divisor
    residue = (target//divisor)*pow(sigma//divisor, -1, mod)-1
    start = 2*minp+1
    start += (residue - start) % mod
    end = 2*min(big, quotient(minp))
    tested = 0
    for total in range(start, end+1, mod):
        tested += 1
        product = (sigma*(total+1)-target)//gap
        disc = total*total - 4*product
        if disc <= 0:
            continue
        root = isqrt(disc)
        if root*root != disc or (total-root)%2:
            continue
        p, q = (total-root)//2, (total+root)//2
        if r < p < q <= big:
            assert sigma*(1+p)*(1+q) == 2*h*p*q+target
            solutions.append((p,q))
    return solutions, trials, tested


def audit(prime_powers):
    h=s=1
    for p,e in prime_powers:
        h *= p**e
        s *= (p**(e+1)-1)//(p-1)
    d = 2*h-s
    assert h%2 and s>2 and d>0
    # r≥48 gives (1+1/r)^3 < 1+4/r. This intentionally looser
    # bound makes the outer exhaustion independent of cubic root-finding.
    limit = 4*s//d
    prime = sieve(limit)
    eligible=trials=totals=integer_pairs=0
    from sympy import isprime
    for r in range(max(48,max(p for p,e in prime_powers)+1),limit+1):
        if not prime[r]:
            continue
        sh = s*(r+1)
        if 2*h*r<=sh or gcd(h*r, sh//2)>1:
            continue
        eligible += 1
        pairs, t, u = audit_pair(h*r, sh, 2, r)
        totals+=u
        trials+=t
        for p,q in pairs:
            integer_pairs+=1
            if isprime(p) and isprime(q):
                print('HIT', h,r,p,q, flush=True)
                raise RuntimeError('Candidate requires referee review')
    print(json.dumps(dict(core=h,prime_sieve_limit=limit,
          coprime_deficient_prefixes=eligible,near_p=trials,sums=totals,
          integer_pairs=integer_pairs,solutions=0)),flush=True)


if __name__=='__main__':
    assert (107,3739) in audit_pair(315,624,90,47)[0]
    for specification in sys.argv[1:]:
        audit([tuple(map(int,f.split('^'))) for f in specification.split(',')])
