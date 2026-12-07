# find small odd P with 2P - sigma(P) in {6,18,30}
from sympy import divisor_sigma, divisors
import sys
res={6:[],18:[],30:[]}
for P in range(3,3_000_001,2):
    if P%3: continue
    s=int(divisor_sigma(P)); d=2*P-s
    if d in res and len(divisors(P))>=24:
        res[d].append((P,len(divisors(P))))
for d in res: print(d,res[d][:15])
