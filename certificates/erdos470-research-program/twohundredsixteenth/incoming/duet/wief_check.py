# For each squared-output candidate (l, m, p) from wief.out, test whether R_m(p) is supported on l and one other prime.
import ast
from sympy import isprime, perfect_power
R = lambda p, m: (p**m - 1)//(p - 1)
line = open('wief.out').read().split('p<=15991 of order m modulo l^2:')[1].strip()
hits = ast.literal_eval(line); surv = []
for (l, m, p) in hits:
    v = R(p, m); a = 0
    while v % l == 0: v //= l; a += 1
    pw = perfect_power(v); base, e = (pw if pw else (v, 1))
    ok = v > 1 and isprime(base) and base % (2*m) == 1 and base > 313
    print('l=%d m=%d p=%d: v_l=%d, cofactor %d digits, single prime power: %s' % (l, m, p, a, len(str(v)), ok))
    if ok: surv.append((l, m, p, a, base, e))
print('survivors (dual blocks with a squared output):', surv)
