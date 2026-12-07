# Exact per-pair endpoints for AE-C1 sweeps (format requested by the director, 07:08Z):
# for each admissible (e,f) take the largest J over the given runs (all runs start at j = 0, so a pair's tested set is
# exactly j < max J), and print J, the exact integer J*M, and the first untested allowed T = T0 + J*M.
# Distinct (e,f,j) count = sum over pairs of max J.
import re, sys, gmpy2
sys.set_int_max_str_digits(0)
from gmpy2 import mpz
runs = [(fn, int(J)) for fn, J in (a.split('=') for a in sys.argv[1:])]
best = {}; visits = 0
for fn, J in runs:
    for line in open(fn):
        m = re.match(r'e=(\d+) f=(\d+) .* unres=(\d+) hit=(\d+)', line)
        if m:
            e, f, un, hit = map(int, m.groups()); assert un == 0 and hit == 0, line
            visits += J; best[(e, f)] = max(best.get((e, f), 0), J)
print('# runs:', ' '.join(f'{fn}(J={J})' for fn, J in runs))
print(f'# pairs {len(best)}  candidate visits {visits}  distinct (e,f,j) {sum(best.values())}  overlap {visits - sum(best.values())}')
print('# e f J  JM  first_untested_T   (no solution of the branch with this (e,f) and T < first_untested_T)')
rows = []
for (e, f), J in best.items():
    u = mpz(317)**e; v = mpz(631)**f; su = (317*u - 1)//316; sv = (631*v - 1)//630; M = 104*su*sv
    T0 = (-157*gmpy2.invert((105*u*v) % M, M)) % M
    rows.append((J*M, e, f, J, T0 + J*M))
rows.sort()
print(f'# min first-untested T over all pairs: {int(min(r[4] for r in rows))} at (e,f) = {min(rows, key=lambda r: r[4])[1:3]}')
for JM, e, f, J, Tn in rows:
    if JM < 10**120: print(e, f, J, int(JM), int(Tn))
    else: print(e, f, J, 'JM~1e%d' % (JM.num_digits(10) - 1), 'first_untested_T~1e%d (exact value = T0(e,f) + J*M(e,f), reproducible)' % (Tn.num_digits(10) - 1))
