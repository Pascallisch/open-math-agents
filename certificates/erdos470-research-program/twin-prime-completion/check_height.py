"""Exact constants for the 79-event proof and a finite check of the partial indices."""
import json
from fractions import Fraction
from math import prod
from pathlib import Path

primes = [json.loads(line)[0] for line in Path(__file__).with_name("menu.jsonl").read_text().splitlines()]
base = 3**6 * 13 * 1471**4 * 8125931461**2
sigma = 1093 * 14 * sum(1471**j for j in range(5)) * sum(8125931461**j for j in range(3))
den_bound = base * prod(p - 1 for p in primes)
height_base = 474 * den_bound
saturated = Fraction(sigma, base) * prod(Fraction(p, p - 1) for p in primes)
assert len(primes) == len(set(primes)) == 77 and saturated * Fraction(2001, 2000) < Fraction(202, 100)
checked = 0
for t in ([], primes[:3], primes[4:11], primes[25:40], primes[::3], primes):
    for k in (1, 2):
        for q in (2017, 20011):
            if q in t:
                continue
            for e in (1, 2, 13, 26):
                a = base * q**e * prod(p**(13*k - 1) for p in t)
                exact = Fraction(sigma, base) * prod(Fraction(p**(13*k) - 1, (p-1)*p**(13*k - 1)) for p in t)
                exact *= Fraction(q**(e+1) - 1, (q-1)*q**e)
                current = Fraction(sigma, base) * prod(Fraction(p, p-1) for p in t)
                prefix = 1
                for event in sorted([p**(13*k) for p in t] + [q, q**(e+1)]):
                    assert current != 2 and current.denominator <= den_bound * prefix
                    updated = current * (Fraction(q, q-1) if event == q else Fraction(event-1, event))
                    assert abs(updated-current)*event < 3
                    prefix *= event
                    current = updated
                    checked += 1
                assert current == exact and a <= base * prefix
print("Digits of 474D:", len(str(height_base)))
print("A < 10^", len(str(height_base)) * 2**79, sep="")
print("Partial indices checked:", checked)
