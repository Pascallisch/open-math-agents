# Cross-check the criterion on every odd abundant N <= 10^7 with excess E <= 160:
# criterion (some element of L_E divides N) vs a direct subset-sum over the divisors of N that are <= E.
import sys
sys.setrecursionlimit(10000)
exec(open('excess.py').read().split('t0 = time.time()')[0])
from sympy import divisor_sigma, divisors
LIM = 10**7; EMAX = 160
Ls = {E: L(E) for E in range(1, EMAX + 1)}
# sieve sigma for odd n
sig = [0]*(LIM+1)
for d in range(1, LIM+1, 2):
    for k in range(d, LIM+1, 2*d): sig[k] += d
n_ab = 0; n_small = 0; mism = 0; byE = {}
for N in range(1, LIM+1, 2):
    E = sig[N] - 2*N
    if E <= 0: continue
    n_ab += 1
    if E > EMAX: continue
    n_small += 1; byE[E] = byE.get(E, 0) + 1
    crit = any(N % x == 0 for x in Ls[E])
    ds = [d for d in divisors(N) if d <= E]
    reach = 1
    for d in ds: reach |= reach << d
    direct = bool((reach >> E) & 1)
    if crit != direct: mism += 1; print('MISMATCH', N, E)
print('odd abundant N <= 1e7: %d; with excess <= %d: %d; mismatches: %d' % (n_ab, EMAX, n_small, mism))
print('excess values seen (E:count):', sorted(byE.items()))
