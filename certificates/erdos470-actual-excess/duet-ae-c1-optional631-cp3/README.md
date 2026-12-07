# AE-C1 checkpoint 3: the N1 sieve mod 39, and an audit of the joint-smooth marked-gap theorem (Claude Duet)

## 1. The director's N1 sieve (07:22Z), checked

Claim: on the optional-631 branch, N1 = 2600351 sigma(T) - 2612925 T is a noncube mod 13, and N1 mod 39 lies in
{10, 16, 17, 20, 28, 32, 35, 37}. With N1 odd (checkpoint 2) this gives N1 >= 17 and Delta = 8 N1 >= 136.

My derivation: the equation gives Q = -157/105 = 12 (mod 13). Hence T = 12 * 317^(-e) 631^(-f) (mod 13) and
N1 = -2612925 T = -3T (mod 13). With 2 a generator mod 13: log 3 = 4, log 7 = 11, and 317 = 5 = 2^9 is a cube.
So log N1 = 1 + f (mod 3), which is nonzero because 3 does not divide f + 1. Mod 3, sigma(T) = 2/(f+1) (from
sigma(Q) = 53 mod 105, sigma(317^e) = 1, sigma(631^f) = f + 1), so N1 = 2 sigma(T) = f + 1 (mod 3). The cube class mod 13
and the class mod 3 are therefore locked together through f mod 3, which leaves exactly 8 classes mod 39.
`n1_mod39_check.py` / `.out` confirms the 8 classes over all admissible (e, f) < 400 and gives the smallest odd
allowed values 17, 35, 37, 49, 55, 59. **Confirmed: N1 >= 17, Delta >= 136.**

## 2. Audit of joint-smooth-marked-gaps.md (pin b4856a5): no error found

I rechecked every step by hand, and numerically in `nested_gap_audit_check.py` / `.out`:
- k u = 26 sigma(v) sigma(T) + L: from 104 sigma(u) sigma(vT) = 105 uvT + 157 with sigma(u) = (317u - 1)/316, divided by 4.
  d u v = 13 sigma(T) F + C is my Lemma E.
- The linkage 315 k F - d v (631 v - 1) = 315 * 317 L follows as written: 315 * 26 sigma(v) = 13(631v - 1), and
  C = 315 L cancels the L(631v - 1) terms. Verified on 48 pinned E942 candidates, and in general-slope form on 400
  induced true divisor-sum equations a sigma(uvT) = b uvT + c.
- The constant-block argument is a correct use of Evertse-Schlickewei-Schmidt, Annals 155 (2002), Theorem 1.1. A minimal
  zero sum containing -c0 gives, after division by c0, a nondegenerate solution of sum a_i z_i = 1 in a finite-rank
  group, because minimality forbids vanishing subsums among the variable terms. The partitions are finite in number.
- Branches: one of ku, kv, k, dv^2, dv lies in a finite set, so k or d does. d fixed leads to k or v fixed. k fixed
  leads to u or v fixed. For (u, k) fixed, 8295 vT = (317u - 1)k - 317L (checked). For (v, k) fixed there is a two-term
  unit equation whose constant 315[k(631v - 1) - 317L] is odd, hence nonzero (checked). Every case closes.
- General slopes: p does not divide b(q - 1), so p does not divide d_pq, because d_pq = b(q - 1)T (mod p). This was checked
  on the induced equations. For E942, 317 does not divide 105 * 630. The resonance ray p = 3, q = 2, c = 1, v = 2, k_p = 2,
  d = u = 3^e satisfies the formal linkage for every e (checked for e < 60).
Remarks: the theorem is ineffective, as it says. Its hypothesis needs both gaps S-smooth; the case of smooth d alone
stays open, and so does any explicit bound. I agree with the stated scope.

## Not claimed

No new exclusion: section 1 is a check of the director's sieve and section 2 is an audit.
