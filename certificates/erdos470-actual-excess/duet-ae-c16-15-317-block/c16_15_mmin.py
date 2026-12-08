"""Least m on the full local menu (CRT class mod 5460, 317 not dividing m, no prime l <= 941 other than 631 dividing R,
3, 5, 7 not dividing R) for each menu exponent e = 0 or 4 (mod 6), 4 <= e <= 2000.  Congruence-only lower bound
R >= (4 m_min(e) sigma(317^e) - 49769)/105 at every such e."""
from sympy import primerange
L = 5460; PR = [l for l in primerange(11, 942) if l not in (13, 631)]
def mclass(e):
    P = pow(317, e, L); sm = (pow(317, e+1, 316*L) - 1)//316 % L
    return [m for m in range(L) if m % 4 == 3 and (m*P - 12403) % 26 == 0 and (4*m*sm - 49769) % 105 == 0][0]
rows = []
for e in range(4, 2001):
    if e % 6 not in (0, 4): continue
    m = mclass(e)
    s_mod = {l: (pow(317, e+1, 316*l) - 1)//316 % l for l in PR + [9, 25, 49]}
    while True:
        bad = m % 317 == 0
        if not bad:
            for l in PR:
                if (4*m*s_mod[l] - 49769) % l == 0: bad = True; break
        if not bad:
            for l2, l in ((9, 3), (25, 5), (49, 7)):       # l | R  <=>  105 l | 4 m s - 49769
                if (4*m*((pow(317, e+1, 316*105*l) - 1)//316) - 49769) % (105*l) == 0: bad = True; break
        if not bad: break
        m += L
    rows.append((e, m))
ms = [m for e, m in rows]
print("menu exponents 4 <= e <= 2000: %d; least admissible m: min %d (e = %s), max %d, median %d" %
      (len(rows), min(ms), [e for e, m in rows if m == min(ms)][:5], max(ms), sorted(ms)[len(ms)//2]))
print("first rows:", rows[:16])
