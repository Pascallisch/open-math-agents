"""Complete inversion for a first square and any second full prime power."""
from functools import lru_cache
from math import isqrt
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("abundance-control.py")))
bases = old["bases"]
T, S = old["verify"](bases)

@lru_cache(maxsize=None)
def prime(n):
    return n >= 2 and all(n % i != 0 for i in range(2, isqrt(n) + 1))

cases = noncrossing = inverses = verified = 0
maximum = 0
for omitted in bases:
    t = T//(omitted**2)
    s = S//(omitted**2+omitted+1)
    A, B = 77*t, 64*s
    D = A-B
    occupied = (set(bases)-{omitted}) | {67}
    max_p = (B + isqrt(B*B+D*A))//D
    for p in range(13, max_p+1, 2):
        if p in occupied or not prime(p) or D*p*p >= 2*B*p+A:
            continue
        cases += 1
        maximum = max(maximum,p)
        F = B*(p*p+p+1)
        G = A*p*p-F
        if G <= 0:
            continue
        noncrossing += 1
        quotient, remainder = divmod(F-1,G)
        choices = [(quotient,1)] if remainder==0 else []
        q = F//G+1
        H = F+G-q*G
        if 0 < H and q > p:
            rhs = F+q-1
            power, remainder = divmod(rhs,H)
            if remainder == 0:
                b = 0
                while power % q == 0:
                    b += 1
                    power //= q
                if power==1 and b>=2:
                    choices.append((q,b))
        for q,b in choices:
            inverses += 1
            if q > p and q not in occupied and all(q%d for d in (3,5,7,11)) and prime(q):
                assert F*sum(q**j for j in range(b+1))-A*p*p*q**b==1
                verified += 1
assert verified==0
print("Allowed first-prime cases:", cases, "deficient first squares:", noncrossing)
print("Largest tested prime:", maximum, "integer inverse candidates:", inverses)
print("Exact matches for a first square plus any second prime power:", verified)
