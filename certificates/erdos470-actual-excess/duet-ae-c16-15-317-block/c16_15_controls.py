"""C16.15 physical countercontrols: the first m on the local menu (for e = 10, 12, 16) whose R = (4 m sigma(317^e) - 49769)/105
has admissible support and meets every R372 side condition for Q = 317^e R, yet sigma(R) != (m 317^e - 12403)/26.
So the 317-block output congruence sigma(317^e) | 105 R + 157*317, with all local conditions and the full support and
side conditions, does not force the equation.  Everything is recomputed from Q."""
import sys
from math import gcd, prod
from sympy import factorint, primerange
exec(open("c16_15_317_block.py").read().split("def run(")[0])
for e in (10, 12, 16):
    P = 317**e; s = (317*P - 1)//316; m0 = menu_class(e)
    for t in range(10**6):
        m = m0 + 5460*t
        if m % 317 == 0: continue
        N = 4*m*s - 49769; R = N//105
        if any(R % l == 0 for l in primerange(2, 942) if l != 631): continue
        f = factorint(R)
        if 631 in f and (gcd(f[631] + 1, 105) != 1 or f[631] % 316 == 315): continue
        sR = prod((q**(a+1) - 1)//(q - 1) for q, a in f.items())
        Q = P*R; sQ = s*sR; F = 104*sQ - 105*Q
        if gcd(Q, sQ) != 1 or gcd(sQ, 105*157) != 1: continue
        assert (105*R + 49769) % s == 0 and (105*Q + 157) % s == 0    # the output congruence holds
        sstar = (m*P - 12403)//26
        print("e = %d, m = %d (t = %d): R = %s" % (e, m, t, " * ".join(("%d^%d" % (q, a)) if a > 1 else str(q) for q, a in sorted(f.items()))))
        print("   sigma(317^e) | 105 Q + 157: True; support admissible; gcd(Q, sigma Q) = 1; gcd(sigma Q, 105*157) = 1")
        print("   sigma(R)/R = %.12f, required sigma*/R = %.12f; F = 104 sigma(Q) - 105 Q = %.4e (target 157)" % (sR/R, sstar/R, F))
        print("   317-adic side: 317^%d | 26 sigma(R) + 12403 ? %s" % (e, (26*sR + 12403) % P == 0))
        break
