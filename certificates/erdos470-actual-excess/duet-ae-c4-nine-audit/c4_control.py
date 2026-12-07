# AE-C4 positive control: plant a terminal solution by changing the target constant 157 -> C, where
# C = a (p0+1)(q0+1) - b p0 q0 for the first seven-prefix of unit (967, 1087) and admissible primes p0 < q0 just
# above the range floor.  The unmodified enumeration of that unit must then report the planted (p0, q0).
import c4_nine as c
from gmpy2 import mpz
a = c.A0 * 968 * 1088; b = c.B0 * 967 * 1087; last = 1087
pre = []
for d in range(3, 8):                              # first prefix in enumeration order
    s = next(c.children(a, b, last, 9 - d)); a, b, last = a * (s + 1), b * s, s; pre.append(s)
d = b - a
lo = max(last, a // d)
it = c.primes_from(lo); p0 = next(it); q0 = next(it); q0 = next(it)
C = a * (p0 + 1) * (q0 + 1) - b * p0 * q0
print('prefix', [967, 1087] + pre, 'planted p0, q0 =', p0, q0, 'C =', C)
c.K157 = C
r = c.run_unit((967, 1087))
print('stats', r[1], 'hits', r[3], 'planted found:', (p0, q0) in [(int(p), int(q)) for p, q in r[3]])
