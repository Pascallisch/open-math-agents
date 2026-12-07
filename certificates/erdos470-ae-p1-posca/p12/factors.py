"""Collect FLINT factor_smooth results, certify small primes, classify cofactors, generate and test divisors in the x window."""
import ast, gmpy2, cypari2
from params import cases, derived
pari = cypari2.Pari()
found = {}
for line in open('factor.log'):
    parts = line.split(' ', 3)
    if len(parts) == 4 and parts[0] in cases and parts[3].startswith('['):
        found[parts[0]] = (int(parts[1]), ast.literal_eval(parts[3].strip()))
for name in cases:
    D = derived(*cases[name]); L = D['L']; bits, fac = found[name]
    prod = 1
    for p, e in fac: prod *= p**e
    assert prod == L
    small = [(p, e) for p, e in fac if p < 2**bits]; cof = [p for p, e in fac if p >= 2**bits]
    print(f"[{name}] L digits {len(str(L))}; FLINT factor_smooth({bits}) completed (the {bits+16}-bit level timed out)")
    for p, e in small:
        cert = pari.isprime(p)        # PARI isprime is a proof (BPSW + APRCL/ECPP) for these sizes
        print(f"   factor {p} ^{e}  ({len(str(p))} digits)  PARI isprime (proven) = {bool(cert)}; mod 157: {p % 157}")
    for c in cof:
        print(f"   cofactor C of {len(str(c))} digits: BPSW probable prime = {bool(gmpy2.is_bpsw_prp(c))}; Fermat base 2 = {pow(2, c-1, c) == 1}")
    # divisors generated from the known factorization: products of small primes, and those times the cofactor
    xmin, xmax = D['xmin'], D['xmax']
    divs = [1]
    for p, e in small:
        divs = [v * p**k for v in divs for k in range(e+1)]
    allg = divs + [v * c for v in divs for c in cof] if len(cof) == 1 else divs
    inwin = [v for v in allg if xmin < v <= xmax]
    print(f"   generated divisors {len(allg)}; max small-part product {max(divs)} ({len(str(max(divs)))} digits); cofactor multiples min {len(str(min(cof)))} digits; in x window ({len(str(xmin))}..{len(str(xmax))} digits): {len(inwin)}")
    # any qualifying divisor test: r = -K T^-1 mod x, then exact quartic
    K, T, d, A = D['K'], D['T'], D['d'], D['A']
    for x in inwin:
        r = (-K * pow(T, -1, x)) % x
        print("   test", x, r, x == d*r**4 - A*(1+r+r*r+r**3))
