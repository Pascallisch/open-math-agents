"""Exact controls for the U=9, excess congruent to 6 construction."""
import hashlib
import json
from math import gcd, prod
from pathlib import Path
from sympy import isprime, nextprime
from sympy.ntheory.modular import crt


def combine(away, at_three, other, power_three):
    if power_three == 1:
        return away % other
    if other == 1:
        return at_three % power_three
    return int(crt((other, power_three), (away, at_three))[0])


def first_progression_prime(residue, modulus, low, high, exclude=0):
    first = low + 1 + (residue - low - 1) % modulus
    for n in range(first, high + 1, modulus):
        if n != exclude and isprime(n):
            return n


def construct(modulus, floor):
    core, sigma = 9, 13
    used = []
    z = floor
    while True:
        z = int(nextprime(z))
        if z % 3 != 1 or gcd(z, modulus) != 1:
            continue
        if sigma * (z + 1) >= 2 * core * z:
            break
        used.append(z)
        core *= z
        sigma *= z + 1
    deficit = 2 * core - sigma
    assert 0 < deficit * z <= sigma
    power_three = 1
    while (modulus // power_three) % 3 == 0:
        power_three *= 3
    other = modulus // power_three
    x_three = 0
    if power_three > 1:
        x_three = (6 - 2*sigma) * pow(2*(sigma - core), -1, power_three)
    x = combine(-1, x_three, other, power_three)
    y = combine(3*pow(core, -1, other) if other > 1 else 0, 1, other, power_three)
    assert gcd(x*y,modulus)==1
    assert (sigma*(x+1)*(y+1)-2*core*x*y-6) % modulus==0
    low = (4 * sigma) // (3 * deficit)
    high = (7 * sigma) // (4 * deficit)
    p = first_progression_prime(x, modulus, low, high)
    q = first_progression_prime(y, modulus, low, high, exclude=p)
    if p is None or q is None:
        return None
    primes = sorted(used + [p, q])
    n, s = 9 * prod(primes), 13 * prod(t + 1 for t in primes)
    excess = s - 2*n
    assert excess > 0 and excess % modulus == 6 % modulus
    assert n == core*p*q and s == sigma*(p+1)*(q+1)
    assert 4*s < 2*(n//3)*13
    assert all(s//(t+1) < 2*(n//t) for t in primes)
    assert primes[0] > floor >= 7 and len(primes) == len(set(primes))
    vector = ' '.join(map(str,primes)).encode()
    return dict(modulus=modulus, floor=floor, fresh_count=len(primes),
                first=primes[0], bulk_next=z, last_pair=[p,q],
                sigma_minus_twice_n_bits=excess.bit_length(),
                n_bits=n.bit_length(), exact_witness=(excess==6),
                prime_list_sha256=hashlib.sha256(vector).hexdigest())


if __name__ == '__main__':
    cases = ((12,7), (108,13), (360,19), (2520,41), (27720,97))
    for modulus, start in cases:
        for floor in range(start, 1200):
            row = construct(modulus, floor)
            if row is None:
                continue
            print(json.dumps(row), flush=True)
            if row['exact_witness']:
                Path('ALERT-primitive-six.json').write_text(json.dumps(row)+'\n')
            break
        else:
            raise RuntimeError(f'bounded search lacked an example for {modulus}')
