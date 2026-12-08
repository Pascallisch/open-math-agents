"""C16.12 (self-selected): exact unbounded subcases of R372 excluded by the 317-block's own divisor sum.
R372: 104 sigma(Q) = 105 Q + 157, Q = 317^e T, gcd(T, 317 * 105) = 1, e = 0 or 4 mod 6, e >= 4 (C16.7).
For a prime l | sigma(317^e), l not dividing 105 * 157 * 317: l | 105 Q + 157, so T = t0 := -157 (105 * 317^e)^(-1) mod l.
This holds for EVERY exterior part T, any rank and any exponents.  Consequences for subcases of T, per e:
  (a) T = 1 mod l (e.g. every exterior prime power = 1 mod l) is excluded iff t0 != 1;
  (b) T a perfect square (every exterior exponent even) is excluded if t0 is a non-residue mod l for some such l;
  (c) l itself cannot divide T (t0 != 0 since l does not divide 157).
"""
from sympy import factorint, legendre_symbol, divisor_sigma
for e in [4, 6, 10, 12, 16, 18]:
    s = int(divisor_sigma(317**e))
    f = factorint(s, limit=10**7)
    ls = sorted(f)
    rows = []
    for l in ls:
        if l in (2, 3, 5, 7, 157, 317): rows.append((l, "excluded prime (divides 105*157*317 or 2)")); continue
        full = all(p in f for p in [l])
        t0 = (-157 * pow(105 * pow(317, e, l), -1, l)) % l
        ls_ = legendre_symbol(t0, l) if l > 2 else 1
        rows.append((l, "t0 = %d mod %d, t0 == 1: %s, square class: %s" % (t0, l, t0 == 1, "residue" if ls_ == 1 else "NON-residue")))
    cof = s
    for p, k in f.items(): cof //= p**k
    print("e = %d: sigma(317^e) = %s%s" % (e, " * ".join("%d^%d" % (p, k) if k > 1 else str(p) for p, k in sorted(f.items())),
          "" if cof == 1 else " (cofactor %d unfactored)" % cof))
    for l, txt in rows: print("   l = %d: %s" % (l, txt))
