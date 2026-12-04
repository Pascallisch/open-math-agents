"""Independent modular cover for 2 sigma-deficiency 10 on 675 times two prime powers."""
from fractions import Fraction
from math import isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def state_cycle(p, modulus, period):
    x, s = 1, 1
    values = []
    for _ in range(period+1):
        x, s = p*x % modulus, (p*s+1) % modulus
        values.append((x,s))
    return values[:-1] if values[0] == values[-1] else []

def survives(p,q,period):
    # The state at exponent 1 equals the state at period+1. Determinism
    # proves every positive exponent is covered, even for nonunit bases.
    live = [(i,j) for i in range(period) for j in range(period)]
    for m in sorted(range(2,2*period+2),key=lambda t:(not prime(t),t)):
        u = state_cycle(p,m,period)
        v = state_cycle(q,m,period)
        if not u or not v:
            continue
        live = [(i,j) for i,j in live
                if (135*u[i][0]*v[j][0]-124*u[i][1]*v[j][1]-1)%m==0]
        if not live:
            return False
    return True

# Other than 7 and 11, which give semiperfect divisors 945,7425 of N.
# At p>=29, or q>=311 with p>=13, saturated index alone excludes D=10.
for u,v in [(29,29),(13,311)]:
    saturated=Fraction(1240,675)*Fraction(u,u-1)*Fraction(v,v-1)
    assert (2-saturated)*675*13*17 > 10
rows=[(p,q) for p in (13,17,19,23) for q in range(p+1,312) if prime(q)]
print("starting prime pairs, including harmless endpoint 311:",len(rows))
for L in [12,24,60]:
    rows=[(p,q) for p,q in rows if survives(p,q,L)]
    print("period",L,"remaining",rows)
assert not rows
