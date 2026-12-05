"""Exhaust four specified two-prime completions. Python 3 with PARI/GP on PATH."""
import json
import math
import subprocess

SEED = {3: 16, 5: 2, 29: 4, 43: 4, 101: 6, 251: 6,
        3317808262416119010625765739397886303364409513289167467: 2}
ROWS = [(656741, 850679, 973277, 975217), (686353, 793493, 965519, 971561), (705919, 706201, 808307, 897329), (601297, 632557, 662539, 850679)]

def geom(p, e):
    return (p**(e+1) - 1) // (p-1)


def gp_lines(command):
    run = subprocess.run(['gp', '-fq'], input=command+'\n', capture_output=True,
                         check=True, text=True)
    if run.stderr.strip():
        raise RuntimeError(run.stderr)
    return [int(x) for x in run.stdout.splitlines()]


def check(pool):
    factors = dict(SEED)
    assert not set(factors).intersection(pool) and len(set(pool)) == 4
    factors.update(dict.fromkeys(pool, 12))
    assert gp_lines('print(vecmin(apply(isprime,'+str(list(factors))+')))') == [1]
    n = math.prod(p**e for p, e in factors.items())
    sigma = math.prod(geom(p, e) for p, e in factors.items())
    deficiency = 2*n-sigma
    assert deficiency > 0
    t = 2*n//deficiency
    divisor = next(i for i in range(2, math.isqrt(t)+1) if t%i == 0)
    assert t%2 and sigma*geom(t-2, 2) > 2*n*(t-2)**2
    lo, pmax = t+2, 4*n//deficiency
    qmax = 2*n*(lo-1)//(deficiency*lo-2*n)
    assert 3 < lo < pmax < qmax

    # For a small exponent bound the square root of the exterior factor by CRT.
    excess = 11
    limit = max(pmax**4*(sigma*geom(pmax, 4)+excess*(qmax-1)),
                qmax**4*(sigma*geom(qmax, 4)+excess*(pmax-1)))
    moduli = sorted((geom(p,e) for p,e in factors.items()), reverse=True)[:4]
    residues, product = [0], 1
    for prime in moduli:
        assert sigma%prime == 0 and math.gcd(2*n*product*excess, prime) == 1
        proven, root = gp_lines(f'print(isprime({prime}));print(lift(sqrt(Mod(-11,{prime})/({2*n}))));')
        assert proven == 1 and (2*n*root**2+excess)%prime == 0
        inv = pow(product, -1, prime)
        residues = [v+product*((r-v)*inv%prime)
                    for v in residues for r in (root,-root)]
        product *= prime
    assert min(residues)**2 > limit

    # For large exponents, every smaller odd base has at most one possible partner.
    power = lo**6
    numerator = sigma*(pmax+qmax)*power+excess*(pmax-1)*(qmax-1)
    kmax = numerator//power**2
    assert 0 <= kmax < deficiency*lo-2*n
    coarse = []
    checked = 0
    for p in range(lo, pmax+1, 2):
        checked += 1
        x = deficiency*p-2*n
        y = 2*n*(p-1)
        q = (y-1)//x
        if p < q <= qmax and q%2 and y-x*q <= kmax:
            coarse.append((p,q))
    remaining = [(p,q) for p,q in coarse if
                 (2*n*(p+q-1)-deficiency*p*q)*(p*q)**6
                 <= sigma*(p**7+q**7)+excess*(p-1)*(q-1)]
    return dict(pool=pool, composite=t, factor=divisor, lower=lo, upper_p=pmax,
                upper_q=qmax, certified_crt_primes=len(moduli),
                odd_bases_tested=checked, coarse_pairs=len(coarse), survivors=remaining)

if __name__ == '__main__':
    results = [check(row) for row in ROWS]
    print(json.dumps(results,indent=2))
    assert all(not row['survivors'] for row in results)
