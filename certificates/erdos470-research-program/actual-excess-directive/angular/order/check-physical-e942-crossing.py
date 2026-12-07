"""Independent read-only verification of the Team Existence divisor list."""
from math import prod
from pathlib import Path
from sympy import isprime

small = [(3,2),(5,1),(7,1),(317,4),(631,1),(1319,2),(1423,1),(1447,1),
         (1453,1),(1471,1),(1531,1),(1543,1),(163417,1),(17751121,1)]
squares = [(10**16+79,2),(10**17+19,2),(10**18+79,2)]
positive_terminal = 359683477262617
negative_terminal = 359683477262947
source = Path(__file__).resolve().parents[3] / 'existence' / 'e942-20261207' / 'terra-three-square-semiperfect-divisors.txt'
omitted = list(map(int, source.read_text().split()))
for prime, expected_sign in [(positive_terminal,1),(negative_terminal,-1)]:
    factors = small + squares + [(prime,1)]
    assert len({p for p,e in factors}) == len(factors) == 18
    # SymPy's isprime is deterministic throughout the 64-bit interval used here.
    assert all(1 < p < 2**64 and isprime(p) for p,e in factors)
    N = prod(p**e for p,e in factors)
    sigma = prod(sum(p**i for i in range(e+1)) for p,e in factors)
    E = sigma-2*N
    assert expected_sign*(E-942)>0 and expected_sign*E>0
    if expected_sign>0:
        for d in omitted:
            assert 0<d<N and N%d==0
        assert len(set(omitted))==len(omitted)==328
        assert sum(omitted)==E and sigma-N-sum(omitted)==N
        print('N digits',len(str(N)),'N prime bases',len(factors),'Q prime bases',len(factors)-3)
        print('true E digits',len(str(E)),'true E',E)
        print('distinct proper divisors omitted',len(omitted),'complement exactly N',True)
    else:
        print('negative-terminal N is deficient',True)
