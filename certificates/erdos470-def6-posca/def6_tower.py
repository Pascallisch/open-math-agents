"""Deficiency-6 tower. If h0 is odd with sigma(h0) = 2 h0 - 6 (write a = sigma(h0)) and u < v are primes coprime to h0, then
   h = h0 u v has sigma(h) = 2h - 6   <=>   (6u - a)(6v - a) = a^2 + 6a + 36.
(Proof: a(u+1)(v+1) = 2 h0 u v - 6 with 2 h0 = a + 6 gives 6uv - a u - a v - (a + 6) = 0; multiply by 6, add a^2.)
Every odd h with sigma(h) = 2h - 6 and 3 | h gives the kernel equation (h/3 - 1) sigma(Q) = (h/3)(Q + 1), primes of Q > 2h,
and any solution makes hQ odd weird (divisors <= 2h divide h and sum to 2h - 6 < 2h = E).
Also the one-prime step h0 u: sigma = 2 h0 u - 6  <=>  u = h0/3."""
from sympy import factorint, divisors, isprime, divisor_sigma
from math import gcd
def children(h0):
    a = int(divisor_sigma(h0)); assert a == 2 * h0 - 6
    N = a * a + 6 * a + 36; out = []
    for d1 in divisors(N):
        d2 = N // d1
        if d1 > d2: break
        if (d1 + a) % 6 or (d2 + a) % 6: continue
        u, v = (d1 + a) // 6, (d2 + a) // 6
        if u < v and isprime(u) and isprime(v) and gcd(u * v, h0) == 1:
            h = h0 * u * v; assert int(divisor_sigma(h)) == 2 * h - 6
            out.append((u, v, h))
    # negative factor pairs: 6u - a < 0 and 6v - a < 0 gives u, v < a/6; include them
    for d1 in divisors(N):
        d2 = N // d1
        if d1 > d2: break
        if (a - d1) % 6 or (a - d2) % 6: continue
        u, v = (a - d2) // 6, (a - d1) // 6
        if 1 < u < v and isprime(u) and isprime(v) and gcd(u * v, h0) == 1:
            h = h0 * u * v; assert int(divisor_sigma(h)) == 2 * h - 6
            out.append((u, v, h))
    return out
if __name__ == '__main__':
    seen = set(); frontier = [7, 15, 315, 1155, 815634435]
    for h0 in frontier:
        f = factorint(h0)
        print(f"h0={h0} = {f}: N = a^2+6a+36 = {factorint(int(divisor_sigma(h0))**2 + 6*int(divisor_sigma(h0)) + 36)}")
        for u, v, h in children(h0):
            print(f"   child u={u} v={v} h={h} = {factorint(h)}  sigma(h)=2h-6 verified; 3|h: {h % 3 == 0}")
