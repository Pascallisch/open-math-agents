"""Exercise the CRT progression and both integral bounds on exact positive equations."""
from itertools import combinations
from math import gcd
from pathlib import Path
from runpy import run_path

folder = Path(__file__).resolve().parent
construct = run_path(str(folder / 'controls.py'))['solve']
production_progression = run_path(str(folder / 'shifted_crt.py'))['tail_progression']
PRIMES = (7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,127,251,503,1009)


def verify():
    checks = 0
    for power in (25, 125, 625, 3125):
        for p, q in combinations(PRIMES, 2):
            prefix = construct(power, (p,q))
            if prefix is None:
                continue
            v, s = prefix
            cofactor = v*p*q
            sigma = s*(p + 1)*(q + 1)
            if sigma % 8 or gcd(v, 5*power - 1) > 1 or gcd(v, s) > 1:
                continue
            L, remainder = divmod(cofactor + 25, 5*power - 1)
            assert not remainder and sigma == 8*(power*L - 5)
            A = (5*power - 1)*s
            B = 8*v*power
            D = B - A
            low_prime = max(7, A//D + 1) | 1
            max_successors = ((B*low_prime - 40)*(low_prime + 1)) // (D*low_prime - A)
            low = (v*low_prime*(low_prime + 2) + 25 + 5*power - 2) // (5*power - 1)
            high = (s*max_successors + 40) // (8*power)
            assert low <= L <= high
            g = gcd(2*power, s)
            assert 10 % g == 0
            modulus = s//g
            m_residue = (25*pow(5*power - 1, -1, v)) % v
            s_residue = ((10//g)*pow(2*power//g, -1, modulus)) % modulus if modulus > 1 else 0
            residue = m_residue
            if modulus > 1:
                residue += v*((s_residue - m_residue)*pow(v, -1, modulus) % modulus)
            step = v*modulus
            first = low + (residue - low) % step
            assert first <= L and (L-first) % step == 0
            assert production_progression(v,s,power,low_prime) == (first,high+1,step)
            checks += 1
    assert checks == 485
    print('Constructed prime pairs retained by both integral bounds and the production CRT progression:', checks)


if __name__ == '__main__':
    verify()
