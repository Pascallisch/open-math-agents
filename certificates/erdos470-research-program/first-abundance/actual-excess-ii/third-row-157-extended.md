# A third physical row repairs 157 while retaining the q layer

**Correction, 7 December 2026.** Dot identified an incorrect interval assertion in the even-height paired levels below and supplied a repair that retains the hypotheses and conclusion. Use the [corrected proof and attribution](third-row-157-repair-audit.md) for this step. The original version is preserved at commit 3f52d59c084a4b4916312494395cf3dc079f4d65.

Nonexistence II, 7 December 2026. This result relies on the inherited first-variance identities, complementary target and moving-weight construction in `arbitrary-safe-suppliers.md`; its explicit third-row interval and paired-level accounting are new here. It is a sufficient restriction on an actual miss, not an odd weird candidate.

Keep the hypotheses there: N=Kpuz, K deficient and unitary, D=2K−σ(K) divides K, A=K/D, (A,15q)=1, 225q divides D, q>5 is prime, and J=D(6A−L)/(75q), where 0<L≤A/6, is the complementary target for the actual E. Let 157^k exactly divide K, q≠157, B=157^k≥4(q+1), s=v_157(A), b=k−s, and A₀=A/157^s. Suppose that a prime r in {29,31,37,41,43}, distinct from q, divides A₀; let r^h exactly divide A₀, and set A₁=A₀/r^h. Define

    C = r^h + r^(h−2) + r^(h−4) + ...,

stopping at the last positive exponent. List the full prime-power blocks t_i^e_i of A₁ in any order, and let P_i be the product of preceding blocks. If every i satisfies

    t_i ≤ 7(q+1) B C σ(P_i) + 1,

then J is a sum of distinct divisors of K and the same actual excess E is a sum of distinct proper divisors of N. Consequently a miss forces a strict violation for every ordering. If A₁=1, the empty condition gives the representation directly. No numerical upper bound on q is assumed beyond B≥4(q+1), and no q-scaled divisors are consumed by the third-row bank.

Proof. Let V be the subset sums of the nine divisors of 225. Direct small-coin arithmetic gives [12,21]⊂V and [68,110]⊂V. For example, the subset sums of 1,3,5,9,15,25 fill [0,58] except 2,7,11,22,36,47,51,56; adding the separate 45 or 75 coin proves the second interval. Put H=V+rV, the actual subset sums of Div(225r). Since r≤43, the shifts [68+rv,110+rv] for 12≤v≤21 overlap or touch. Therefore H contains the entire interval

    [L₀,U₀]=[68+12r,110+21r].

Its width is 42+9r≥156. Thus every residue modulo 157 has a representative in H at most c=L₀+156. Also H+157H contains [158L₀,158U₀]. The usual low-digit recurrence lifts an interval [a,b] of subset sums at height i to [157a+c,157b] at height i+1. The inequalities

    (158L₀+c/156)/157 < 15r,     158U₀/157 > 22r

hold for every real 29≤r≤43: the first has positive slack already at 29 and increases with r; the second has positive slack already at 43. Therefore, for every k≥1, the distinct divisors of 225r·157^k contain all subset sums in [15rB,22rB]. The first inequality is strict, so integer endpoints present no rounding issue. This derivation uses two elementary fixed coin intervals and no enumeration of primes q or 157-digit residue classes.

Pair the r-levels of 225r^h B from the top: (h−1,h), (h−3,h−2), and so on. Within each pair the preceding bank supplies an interval [15rB,22rB] times r to the lower exponent. The pairs are disjoint literal divisor sets; if h is even the lowest level remains unused. Summing the interval choices gives all integers in [15BC,22BC], where

    1 ≤ C/r^h < r²/(r²−1) ≤ 841/840.

This bank uses no factor q. Multiply it by each selected weight d or qd for d|A₁. All resulting divisor groups are disjoint: r, 157, q, 3, 5 and the prime blocks of A₁ have distinct bases. Take B*=BC. The exact inherited moving-weight construction, with B* in place of B, gives a translated interval [15B*T,22B*T] whenever the displayed cutoff holds. Its weight sum satisfies T/σ(A₁)≤1+q/(6B*)≤25/24, since B*≥B≥4(q+1). It also retains q-exponents only 0 or 1 after repeated enlargements.

The scaled actual target is W=J/(D/(225q·157^b))=18A₀B−3L·157^b, so (35/2)A₀B≤W≤18A₀B. Deficiency and 225A₁|K give σ(A₁)/A₁<450/403. Hence

    (C/r^h)·T/A₁ < (841/840)(25/24)(450/403)
                      = 105125/90272 < 7/6.

The lower translated endpoint is therefore strictly below (35/2)A₀B, while the upper endpoint is at least 22BA₀ because C≥r^h and T≥σ(A₁)≥A₁. The interval contains W. The omitted-divisors complement and pD/(75q) singleton then represent E, exactly as in the inherited proof. All assumptions, including actual deficiency and the identity for D, must hold simultaneously; a deficient nominal square does not establish those identities.

This gives a verified conditional restriction for an independently available r-row. It does not show that one of these five r divides A₀, does not address q=157, and does not settle the cases beyond the moving cutoff. The special odd square-core hypotheses do not hold for the even weird number 70. Independent reconstruction is requested, particularly for the paired r-levels and the accumulated translated lower endpoint.
