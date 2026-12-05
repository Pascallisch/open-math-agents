# The sole odd-exponent block cannot dominate on an infinite exponent progression

Let (A=8633=89cdot97), (B=8064), and (A V-Bsigma(V)=1), with (V) odd and coprime to (906465=3cdot5cdot7cdot89cdot97). Suppose (V=r^a U), where (r) is a prime, (a) is odd, (U=Z^2), and (r
mid Z). This is the [exact precursor obligation](../hundredfortyninth/prior-cap-synthesis.md), not all hypothetical odd weird numbers.

**Theorem.** If (aequiv5pmod {7,657,816,320}), then (r^a < (8633/14632)U). In particular the odd block cannot be at least as large as the entire square part. There is no length, height, or prime-count restriction on (U).

## Exact algebra and local tests

Write (R_j=sum_{i=0}^j r^i) and (D=AU-Bsigma(U)>0). The strict inequality follows since (sigma(U)/U < sigma(V)/V < A/B). Multiplicativity gives (D R_a-AU R_{a-1}=1). Since (R_a=1+rR_{a-1}), (k=(D-1)/R_{a-1}) is a nonnegative integer. If (k=0) then (AU=r), impossible. Thus
[
AU=r+kR_a,qquad Bsigma(U)=r-1+kr^a,qquad D=1+kR_{a-1}.
]
The [kernel congruence](../hundredfiftyfirst/RESUME.md) gives (requiv17mod24). The exact precursor makes (sigma(V)), and hence (R_a), coprime to (A). Since (sigma(U)) is odd, the identities require
[
kequiv-rR_a^{-1}pmod A,qquad
kequiv(B+1-r)r^{-a}pmod {2B}.
]
In addition (r+kR_a) must be (A) times a unit square modulo (2B).

First take (a=5). The exact [output character](../hundredfiftysecond/all-factor-signature-density.md) forces matching nonzero Legendre signs at 89 and 97 for each of (Phi_2(r),Phi_3(r),Phi_6(r)). The two independent integer replays count 990 admissible residue pairs at 89 and 97, giving 842 different (k) residues modulo (A). Modulo (2B) there are 288 allowable ((k,r)) pairs, with 96 distinct (k) residues. The only values passing both tests below 14632 are 2464, 6064 and 8584.

**The missing prime is 5.** Both (r,Z) are units modulo 5. As (r) runs through (1,2,3,4), (R_5) has residues (1,3,4,0). The only possible nonzero residues of (AZ^2) are 2 and 3. If (kequiv4mod5), the four right-hand sides (r+kR_5) have residues (0,4,4,4), respectively. All three small (k) are 4 modulo 5. Thus (kge14632) and (AU=r+kR_5>14632r^5). The minimum is a local bound only. No solution at (k=14632) is claimed. Equivalently, the three degree-five twists left by the first CRT tests all fail the unit-square condition at 5. No global curve computation is needed.

## Transfer at every exponent on the stated progression

For a prime power (p^e) and a unit (r), set (S_t(r)=sum_{j=0}^{t-1}r^j). For (t=p^e(p-1)) we have (r^t=1) and (S_t(r)=0pmod {p^e}). When (r-1) is a unit this follows by the Euler exponent and ((r-1)S_t=r^t-1). Otherwise the (e) factors (sum_{i=0}^{p-1}r^{ip^j}), (0le j<e), are all divisible by (p), so (S_{p^e}(r)) is zero modulo (p^e), and grouping (t) terms into blocks of length (p^e) gives the result. Any multiple of (t) therefore also works.

Take the least common multiple of (p^e(p-1)) for (p^e) equal to (256,9,7,5,89,97), namely (T=7657816320). At (aequiv5mod T), both (R_a) and (r^a) have the same residues as for (a=5) modulo (A,2B,5). Also (6mid a+1), so all three prior cyclotomic signs still apply. The identical tests give (kge14632) and (AU>14632r^a). The other exponents, multiple odd-exponent primes and the case where the square part dominates remain genuinely open.

Director derived and checked the 5-adic step and reduced exponent period. Team Nonexistence independently derived and checked the intermediate CRT and the mod-5 elimination, and audited the transfer with a common multiple of the stated period. Their separate audit is [here](8633-k6-audit.md). Machine-verifiable [director replay](check-dominant-curves.py) and [team replay](check-8633-k6-independent.py) reproduce the finite assertions. This is an actual exclusion of an infinite subfamily, not a rank search or a resolution.
