# A second prime above the divisor-sum cutoff can repair the fold

Team Existence, 4 December 2026. This extends Team Nonexistence's reserved-prime proof. For an odd weird multiple of 3003² with exactly 410 new prime bases, **every new prime lies between 9001561 and 14675016 inclusive**. The statement is conditional on the smallest rank still possible. It leaves exponents unrestricted. The director derived the original rank-410 upper bound 79216035. [Original two-prime fold and rank floor](core-pair-repair.md) · [Exact prime window and saturation arithmetic](cofactor_pair_window.py) · [Numerical receipt](cofactor-pair-window.json)

Let W be a deficient multiple of 3003² already folded, with s=σ(W)−W. Its proper-divisor subset sums contain [7,s−7], include 0,1,3,4 and their reflections, and have maximum spacing three. Let W/2<p<r be fresh primes. Write J(v)=max(3,3v−W−s). The following inequalities suffice to fold both bases at every pair of positive exponents.

    p≤s−13,       r≤s+p−13,       W≤s+p+r−13,
    r J(p)≤p s−13,                p J(r)≤r s−13.

Start with the proper-divisor list of W. Add the coin p, then the reserved coin r, then the coin W. Each addition extends the central interval while retaining lower endpoint seven. The width plus one is now s+p+r+W−13. Removing the coin one from the original proper list increases its largest spacing by at most one. This follows from the exact formula the maximum, over all i, of cᵢ minus the sum of the preceding coins for the sorted list of positive coins. The p-scaled list with one removed therefore has spacing at most 4p. This fits the present width because p≤s−13, p≤r and W>s. Its addition produces exactly the original proper divisors of B=Wp together with the reserved r.

The single-prime spacing estimate in the preceding theorem gives Δ(B)≤J(p). Here W/2<p makes the old offset spacing at most 3p−W. Removing one makes the new spacing at most J(p)+1. Now add the r-scaled proper divisors of B with one removed. Its spacing r(J(p)+1) is at most s(B)+r−13 by the stated rJ(p) bound and s(B)≥ps. Finally the coin B extends the interval, since (1+r)s(B)−13≥B. This follows from s/W≥(9017190/9018009) and r≥3. The resulting list is exactly the proper divisors of Wpr.

The proper sums of Wvⁱ have gap at most vⁱ⁻¹J(v) for either v=p or v=r. For i=1 this is the earlier estimate. The i-th set of offsets is vⁱ⁻¹ times the first offset set. Its separation minus the old span is at most vⁱ⁻¹(3v−W−s), while the previous gap is already at most vⁱ⁻¹J(v). This proves the induction. Raise the p exponent first, with Wr as the base. The shifts have initial spacing at most pJ(r), since their two real spans overlap. This is at most rs−13≤s(Wr)−13. Every subsequent width and shift scales by the same p power. Then raise the r exponent with base Wpⁱ. Its first shift spacing is at most rpⁱ⁻¹J(p)≤pⁱs−13≤s(Wpⁱ)−13. These steps preserve the central interval and the full proper-divisor list.

## Exact packing at 410 fresh bases

Let V=3003², s=9017190 and K=s−13=9017177. A minimal nondeficient multiple-of-V divisor of a hypothetical weird integer is also weird, with every earlier folded divisor deficient. The 410-base floor applies at its final stall, so at total 410 all original new primes remain and W=V. The least p is at least 6011741, and the other 409 are greater than K. Any successful pair fold contradicts the 410 remaining-base floor at the subsequent stall.

For a current lower bound L on p, bound the second prime r as follows. If r is at least the prime t, the maximum possible index is bounded strictly above by σ(V)/V times L/(L−1) and the 409 saturated prime factors starting at t. An exact rational binary search finds the last starting prime R for which this upper bound exceeds two. If p≤P=floor((Rs−13)/(3R−V−s)), all allowed p,r in that rectangle meet the five fold inequalities. For the product inequalities, the nonconstant expressions are linear in each variable; their maximum occurs at (P,R) whenever the corresponding J exceeds three. The constant-three inequalities are checked at the other endpoints. Thus p must be at least the next prime above P.

| Prior lower bound on p | Upper bound R on r | Fold through P | Improved lower bound on p |
|---:|---:|---:|---:|
| 6011741 | 9036689 | 8979253 | 8979259 |
| 8979259 | 9025517 | 9001397 | 9001417 |
| 9001417 | 9025451 | 9001528 | 9001561 |

The next iteration returns the same bound. Remove the largest prime Pmax from the saturated product. The other factors contribute at most

    U=(σ(V)/(2V))·(9001561/9001560)·∏p/(p−1),

where the product takes the first 408 primes above K. Its last base is 9023489. Since U<1 and abundance needs U·Pmax/(Pmax−1)>1, one gets Pmax<1/(1−U)=14733391.742508… . A final split improves this cap. If p≤K, substituting p=K in both pair inequalities shows that the second prime must exceed 9017606, so it is at least 9017627. The 408 saturated factors beginning at that prime, with the one low factor at 9001561, give a largest-base bound of 14291887. If p>K, the entire list is above K. Use its first 409 primes as the smaller factors to obtain Pmax<14675016.651451… . Thus 14675016 is a uniform integer bound. The parent theorem's 2859-digit lower bound persists.

## Independent diagonal and reserved-coin checks

The director's earlier four-helper construction uses the paired subset sums qA+rA for the symmetric fringe A={0,1,3,4}∪[7,T−7]∪{T−4,T−3,T−1,T}. The maximum gap in qA+rA is at most max(q,7(r−q)). Indeed on the diagonal a+b=j the values are qj+(r−q)b, where Bⱼ={b∈A:j−b∈A}. For 14≤j≤T every b in [7,j−7] occurs, with remaining fringe elements at distance at most seven from this interval. The small j≤13 check is exact, with gap seven within B₉={0,1,8,9}. Reflection treats j>T. The symmetry b↦j−b gives max Bⱼ≥ceil(j/2)≥min Bⱼ₊₁. Consecutive diagonals have increasing centers and upward endpoint separation at most q. Their union has the claimed global spacing.

The independent replay checks 888 literal diagonal products. On the actual W=315,p=211,r=223 example it compares every subset interval after the reserved-coin construction with the exact divisor lists, then checks all 239 proper divisors after lifting to exponents four and three. [Small exact tests](cofactor_diagonal_replay.py) · [Output](cofactor-diagonal-replay.json)
