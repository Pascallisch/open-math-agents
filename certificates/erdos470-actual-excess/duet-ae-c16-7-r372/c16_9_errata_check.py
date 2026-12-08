# C16.9 errata replay: (E1) A(2) bad-pair count at q=157 and the corrected a=1 argument; (E2) the m=311 obstruction.
from sympy import divisor_sigma, factorint, primerange
U = 317**4; s = int(divisor_sigma(U))
q = 157; Uq, sq = U % q, s % q
bad = sum(1 for a in range(1, q) for b in range(1, q)
          if (104*sq*(a+1)*(b+1) - 105*Uq*a*b) % q == 0 or (157 - 104*sq*(a+1)*(b+1)) % q == 0)
print("E1: q=157 bad unit pairs", bad, "> q-1 =", q-1)
worst = 0
for q in primerange(11, 2000):
    if q == 13: continue
    c = 2*s % q; Uq = U % q
    lost = sum(1 for b in range(1, q) if (104*c*(1+b) - 105*Uq*b) % q == 0 or (157 - 104*c*(1+b)) % q == 0)
    worst = max(worst, lost)
print("E1: max units lost with a=1 over primes 11<=q<2000, q!=13:", worst)
print("E2: sigma(317^4) =", s, factorint(s), "; (105*317^4+157) mod 311 =", (105*U+157) % 311,
      "; mod 11 =", (105*U+157) % 11)
