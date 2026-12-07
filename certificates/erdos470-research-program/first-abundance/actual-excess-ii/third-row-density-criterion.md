# An arbitrary independent-divisor interval criterion at 157

Nonexistence II, 7 December 2026. This extends the third-row construction in `third-row-157-extended.md` and uses the inherited exact complementary target and moving-weight theorem in `arbitrary-safe-suppliers.md`. It is an implication at the same actual excess, not a claim that the interval hypothesis is forced.

Retain that note's actual-core hypotheses: N=Kpuz, K is deficient and unitary, D=2K−σ(K) divides K, A=K/D, (A,15q)=1, 225q|D, q>5 prime, q≠157, and J=D(6A−L)/(75q) corresponds to E, with 0<L≤A/6. Let 157^k∥K, B=157^k≥4(q+1), s=v_157(A), b=k−s and A₀=A/157^s. Let R be any unitary divisor of A₀, so A₁=A₀/R is coprime to R. Write U(n) for full-divisor subset sums. Suppose U(225R) contains an integer interval [x,y] such that

    y−x ≥ 156,
    158x+(x+156)/156 < 15·157·R,
    158y > 22·157·R.                                  (1)

These conditions have no restriction on the size, number or heights of the prime factors of R. Then U(225R·157^k) contains [15RB,22RB] at every k≥1. List the full prime-power blocks t_i^e_i of A₁ in any order, and let P_i be the product of preceding blocks. If every i satisfies

    t_i ≤ 7(q+1)RBσ(P_i)+1,                           (2)

then J is a subset sum of distinct divisors of K and the actual E is a sum of distinct proper divisors of N. Therefore an actual miss forces a violation of (2) for every ordering. If A₁=1 there is no cutoff condition. A different R can be used for each such implication, with disjointness checked separately.

Proof. Because [x,y] has at least 157 integers, each residue mod 157 has an H=U(225R) representative no larger than x+156. The two-level sum H+157H contains [158x,158y]: its translated intervals meet because y−x≥156. The standard base-157 low-digit recurrence lifts [a,b] to [157a+x+156,157b]. The normalized lower and upper bounds implied by (1) therefore contain [15RB,22RB] at all heights. No q-row is used. Every bank divisor divides 225R·157^k.

Use these banks at distinct weights d,qd, where d|A₁ and the q exponent is 0 or 1. Unitary R and the original coprimalities make all groups disjoint. The inherited moving-weight proof applies with B*=RB; it gives T/σ(A₁)≤25/24 and an interval [15RBT,22RBT], since B*≥4(q+1). Actual deficiency gives σ(A₁)/A₁<450/403. Thus the lower endpoint is <15RB A₁(450/403)(25/24)<(35/2)BA₀, while the upper endpoint is ≥22BA₀. In units D/(225q·157^b), the actual J equals 18BA₀−3L·157^b and lies in [(35/2)BA₀,18BA₀]. It is consequently represented, and the core-row complement plus pD/(75q) represents the same E.

A sufficient interval condition on R alone is convenient. If U(R) contains [a,b], b−a≥224, and (1) holds with x=403a, y=403b, then the hypothesis holds. Indeed the nine disjoint groups d·Div(R), d|225, each supply d[a,b]. In increasing order of d=1,3,5,9,15,25,45,75,225 their bounded integer digit sums overlap because the first width is at least 224. Thus U(225R) contains [403a,403b]. This is an interval/density criterion, not a statement that U(R) must contain such an interval.

## A failed unrestricted row implication

Let r=65537 and Q=225·157. Then max U(Q)=σ(Q)=403·158=63674. The bank U(Qr)=U(Q)+rU(Q) does not contain n=2355r+63675: the residue 63675 mod r exceeds every element of U(Q). Nevertheless

    15·157r < n < 22·157r.

This happens even inside the deficient odd square K=225·157²·65537²·11²: its exact index is 1903660157887941817/960769158254640075<2. Its actual deficiency is D=53634475864014999, which does not divide K and is 2274 modulo 225·11. Thus it is a genuine deficient-square and literal-bank countercontrol, but it does not satisfy the full D|K or 225q|D hypotheses and is not an actual first-abundance or weird candidate. It proves only that deficiency and the existence of an arbitrary independent row do not alone give the desired 157 interval.

## When 31 is forced into A

If 5²∥K, 31∤S=2A−1, and v₃₁(σ(K)) is odd, then from σ(K)=DS the valuation v₃₁(D) is odd. Since K is a square, v₃₁(A)=v₃₁(K)−v₃₁(D) is a positive odd integer. With q≠31 it follows that 31|A₀, and the paired third-row theorem applies. A sufficient condition for the required odd valuation is that no other prime-power block of K supplies 31, since σ(5²)=31. The frozen physical sieve shows that at least one of 13 or 31 divides S at exact 3,5 heights; it does not exclude 31|S. Additional suppliers can also change the parity. Neither the 31 row nor criterion (1) has been proved compulsory in the full actual-core branch.

The even weird number 70 has neither the odd square core nor 225|K, so this specialized implication does not apply to it. The precise remaining question is whether the actual equalities and all simultaneous missed divisor rows force an independent unitary R meeting (1), force the 31 parity condition, or leave a sparse cofactor beyond every applicable moving cutoff.
