# For the S1 and S2(2) rows of c9_controls output: test the E = 2 two-adic balance
#   v2(sigma(N)) == 1 + v2(N + 1),
# and the odd-exponent-block form sum over odd b of [v2(p+1) + v2(b+1) - 1] == v2(sigma(N)).
import sys, ast
from sympy import divisor_sigma
def v2(n):
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v
for line in open(sys.argv[1]):
    if not line[0].isdigit(): continue
    N = int(line.split()[0]); f = ast.literal_eval(line[line.index('{'):line.index('}') + 1])
    s = int(divisor_sigma(N))
    form = sum(v2(p + 1) + v2(b + 1) - 1 for p, b in f.items() if b % 2)
    assert form == v2(s)
    ok = v2(s) == 1 + v2(N + 1)
    print(N, f, "v2(sigma)=%d" % v2(s), "1+v2(N+1)=%d" % (1 + v2(N + 1)), "2ADIC" if ok else "not2adic", line.split('R2')[0].split()[-1] if 'notR2' not in line else 'notR2', line.strip().split('failing:')[1])
