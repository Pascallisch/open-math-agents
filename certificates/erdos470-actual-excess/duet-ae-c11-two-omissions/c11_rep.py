# For each all-but-two control: check the dyadic rule (j odd iff v2(sigma(N)) = 1, and
# v2(sigma(N)) = 1 + v2(N + 1 + jR)), the size window 1 <= j <= min(P,Q) - 1, and find a
# two-row representation E = A + R*B with A, B subset sums of distinct divisors of PQ
# (the divisors t and R*t' are distinct divisors of N since gcd(R, PQ) = 1), listing the divisors.
import ast, sys
from sympy import divisors, divisor_sigma
def v2(n):
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v
def subsets(divs, target):
    # exact subset-sum with reconstruction (divs small)
    best = {0: []}
    for d in divs:
        for s0, lst in list(best.items()):
            s1 = s0 + d
            if s1 <= target and s1 not in best: best[s1] = lst + [d]
    return best
for line in open(sys.argv[1]):
    if not line[0].isdigit(): continue
    t = line.split()
    N = int(t[0]); E = int(line.split('E=')[1].split()[0]); R = int(line.split('R=')[1].split()[0]); j = int(line.split('j=')[1])
    PQ = N // R; P, Q = ast.literal_eval(line.split('omitted')[1].split('R=')[0])
    s = int(divisor_sigma(N))
    dy = v2(s) == 1 + v2(N + 1 + j * R) and ((j % 2 == 1) == (v2(s) == 1))
    size = 1 <= j <= min(P, Q) - 1
    dv = divisors(PQ); U = subsets(dv, E)
    rep = None
    for B, lb in sorted(U.items()):
        A = E - R * B
        if A < 0: break
        if A in U: rep = (U[A], [R * x for x in lb]); break
    print(N, "E=%d R=%d j=%d" % (E, R, j), "dyadic ok" if dy else "DYADIC FAIL", "size ok" if size else "SIZE FAIL",
          "two-row rep:", rep, "check", rep and sum(rep[0]) + sum(rep[1]) == E)
