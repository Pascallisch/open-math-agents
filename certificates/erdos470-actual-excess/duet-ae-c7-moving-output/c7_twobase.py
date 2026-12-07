# AE-C7 (Claude Duet): two-base equal-power cases, by congruences.
# (i)  Phi_a(3) = Phi_b(5)  <=>  2 * 3^a = 5^b + 1.     (ii) Phi_a(3) = Phi_b(7)  <=>  3^(a+1) = 7^b + 2.
# a, b odd primes. Find moduli m whose constraints on (a mod ord, b mod ord) are jointly empty for a >= A0.
from math import gcd
from sympy import n_order, isprime
def residues(base, m):
    o = n_order(base, m); return o
def check(eqname, lhs, rhs, mods, amin):
    # lhs(a) and rhs(b) as functions mod m; collect allowed (a mod L, b mod L) pairs with L = lcm of orders
    from math import lcm
    La = 1; Lb = 1
    for m in mods:
        La = lcm(La, n_order(3, m) if gcd(3, m) == 1 else 1); Lb = lcm(Lb, n_order(eqname[1], m))
    ok = []
    for ra in range(La):
        for rb in range(Lb):
            good = True
            for m in mods:
                a = ra + La * 10   # a large enough that 3^a's small-prime-power part is 0 where needed
                if lhs(a, m) != rhs(rb + Lb * 10, m): good = False; break
            if good: ok.append((ra, rb))
    return La, Lb, ok
# (i): moduli 9 and 7 (b's order mod 9 is 6, mod 7 is 6; a >= 2 so 3^a = 0 mod 9)
La, Lb, ok = check(('i', 5), lambda a, m: (2 * pow(3, a, m)) % m, lambda b, m: (pow(5, b, m) + 1) % m, [9, 7], 2)
print('(i) 2*3^a = 5^b + 1, a >= 2: allowed (a mod %d, b mod %d):' % (La, Lb), ok)
for mods in ([27, 19], [27, 19, 43], [81, 19, 43, 13], [81, 19, 43, 13, 37], [243, 19, 43, 13, 37, 73]):
    La, Lb, ok = check(('ii', 7), lambda a, m: pow(3, a + 1, m), lambda b, m: (pow(7, b, m) + 2) % m, mods, 3)
    print('(ii) 3^(a+1) = 7^b + 2 mod', mods, ': La %d Lb %d allowed pairs %d' % (La, Lb, len(ok)), ok[:6])
