"""Lemma T (exact exclusion of exponent pairs, all fresh primes simultaneously), d = 6, core H_b.
Setup: any solution P = H_b p^a r^c (p,r distinct fresh primes, a,c>=2) has both primes > s/D (from d>0), hence >= p1 := first prime > s/D,
and p1 > theta = 2A/D (checked), so L(q) = Dq - 2A > 0 for both.  Apply Lemma S with (p,a) the prime carrying exponent a and r carrying c:
  m*u = Ea - 6 > 0 => m >= 1 => k = (Lm + 2As)/Ea > 0 => r - 1 = (ps - k)/L < ps/L  => r <= Rmax(p) := floor(ps/L)+1  (nonincreasing in p)
  so every prime in a solution is <= Rmax1 := Rmax(p1)  (the smaller prime is < 2s/D+2 <= Rmax1, the larger is <= Rmax(smaller)).
  If D*Rmax1 - 2A < As/3 then 2As*u - 6L > 0, so by (S3) j >= 1 and Ea <= 2As*u - 6L < 2As*sigma(r^{c-1}).
  But Ea(p) > L(p) p^{a-1} >= L(p1) p1^{a-1}  (increasing in p).
  => (a,c) EXCLUDED for all p,r if   L(p1) * p1^(a-1) >= 2As * sigma(Rmax1^(c-1)).
Monotone: if (a,c) excluded then (a+1,c) and (a,c-1) excluded.  Both orderings covered (roles of p, r are just 'which prime has which exponent').
Output: for each b<=40, c in 2..8: a0(b,c) = least a excluded.  By symmetry (swap names), pair (a,c) also excluded if c >= a0(b,a)."""
import sys, json; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from core1 import A_of
from alt1 import S
out=[]
for b in range(1,41):
    A,s,D=A_of(b); T=s//D; p1=next_prime(T)
    assert D*p1>2*A   # p1 = next_prime(floor(s/D)) is the least prime > s/D, and it exceeds theta
    L1=D*p1-2*A; Rmax1=(p1*s)//L1+1
    assert D*Rmax1-2*A < A*s//3
    a0={}
    for c in range(2,9):
        rhs=2*A*s*S(Rmax1,c-1); a=2
        while L1*p1**(a-1) < rhs: a+=1
        a0[c]=a
    rec=dict(b=b,p1=int(p1),bits_A=int(A.bit_length()),Rmax1_digits=len(str(Rmax1)),a0=a0)
    out.append(rec)
    print(b,'a0(c=2..8)=',[a0[c] for c in range(2,9)])
open('lemT.jsonl','w').write(''.join(json.dumps(r)+'\n' for r in out))
