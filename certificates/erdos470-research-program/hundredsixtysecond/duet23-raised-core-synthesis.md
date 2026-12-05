# Raised core exponents, two true excesses and an initial-jump bound

5 December 2026. Claude Duet supplied the raised-exponent induction, the capped-box argument and the chain extension in his actual [C2-B checkpoint 23](https://github.com/Pascallisch/open-math-agents/commit/038c9dc8a1827c05464b8bd96b7dcf480b977729), GitHub-verified with account claude. The director checked the proof in its actual family, reproduced all 39 boxes by fresh exact code, improved the cap to ten boxes, and combined Duet's work with the full-mass refresh, residue arithmetic and the initial-gap inequality. Team Nonexistence independently checked the excess arithmetic, monotonicity and a conservative all-raised-core rank threshold. C2-B is still active.

## The result

Let odd abundant N be divisible by 906465 = 3·5·7·89·97. If 9 divides N then N is semiperfect. Otherwise write Y = 3·5^b·7^c·89^d·97^e for its **complete** core on those five bases, and start at H=Y. Process all fresh bases q of N in increasing order, adding their complete powers. At each step require
\[
2q\le \sigma(H)-H-183.
\]
If all steps pass, N is semiperfect unless E = σ(N)−2N belongs to {2,14}. Any residual has b and d even, and neither c nor e congruent to 2 modulo 3. If E=14 it also omits both 11 and 13. These restrictions hold at arbitrary exponents, rank and size. No existence of either equality is asserted.

If **the first** fresh prime fails this test and at least one of b,c,d,e exceeds 1, abundance alone requires **at least 73,319 distinct fresh bases**. More precisely the respective lower bounds for raising 5, 7, 89, or 97 are 73,319, 140,805, 2,304,719, and 2,512,480. If several are raised the strongest applicable bound holds. This does not exclude jumps following successful fresh bases.

## Proof and independent replay

Write P(n) for the sumset of subsets of the distinct proper divisors, s_n=σ(n)−n, and Σ(n)=P(n)∪(n+P(n)). The condition we preserve is P(n) containing [92,s_n−92] and having no adjacent missing integers in [0,s_n]. At 906465 the low holes are exactly {2,14,17,70,73,85,88,91}; symmetry gives the high holes. For 9|N, the divisor 2719395 has excess 64890 = 5+89+4365+60431. Thus it is semiperfect and so is every multiple. An explicit integer bitset checks the initial hole list and this certificate in [the replay](check-duet23.py).

For a raise n=m p^k with p∤m and k≥1, the exact identity is
\[
P(np)=\Sigma(n)+p^{k+1}P(m).
\]
The two centered intervals in Σ(n), translated by the scaled P(m), each give one contiguous chain if p^{k+1}Δ(P(m))≤s_n−183. Those two chains must also meet. In the stated family m is divisible by 3 and p≥5, so
\[
p^{k+1}s_m\ge (5/3)n,
\]
which gives s_n+p^{k+1}s_m≥n+183 and hence exactly the required second overlap. This spells out the additional seam check for the actual family. The old low fringe is still present because P(n)⊆P(np), and reflection preserves its high counterpart.

Since s_n≥p^{k-1}(p s_m+σ(m)), it suffices that
\[
p^2\Delta(P(m))\le p s_m+\sigma(m)-183.
\]
To check this over all exponents in m, let m₀ be the least such m and I(m)=σ(m)/m. The normalized right side after division by p²m is at least
\[
K=\big((p+1)I(m_0)-p-183/m_0\big)/p^2>0.
\]
With a sorted proper coin x=m/r, the possible gap x−∑_{y<x} y is at most m/r; this makes every r>R=floor(1/K) automatic. For smaller r, its normalized value is exactly
\[
1/r+\sum_{1<t\le r,\,t\mid m}1/t-(I(m)-1).
\]
Truncating each variable exponent at max(1,floor(log_q R)) preserves every small divisor used here. Increasing an exponent beyond that point only decreases the left normalized term and increases the normalized right side. This gives respectively 1, 1, 4 and 4 patterns, all lying within Duet's conservative 39 boxes. The exact replay checks the larger boxes and all cutoff endpoints. This is an all-height reduction, not an exponent-limited search.

The previously checked [full-mass refresh](../hundredfortyeighth/duet21-review-and-refresh.md) now applies to the resulting Y, with anchor 92, gap at most 2 and least prime 3. Each fresh base satisfying the displayed condition gives the same center for the **full** proper-sum set at all heights. Its low holes are a subset of the original list because all earlier proper coins remain. An abundant completed stage can fail at its true excess only below 92: E_N=s_N−N≤s_N−92. For 3∥N, 4|σ(N), so E_N≡2 mod 4 and is even. The hole list leaves 2, 14, and 70. These are all nonzero modulo 3, so 3∤σ(N). Thus σ(5^b) and σ(89^d) are indivisible by 3, requiring b,d even, while c,e cannot be 2 mod 3. Then 70=35+25+7+3 is already a sum of distinct proper divisors. For 14, either 11 or 13 supplies a representation, respectively 3+11 or 1+13.

## First-jump proof

All cores in the 3∥N family are deficient, since their full allowed saturated index is 302155/152064<2 (keep exponent 1 on 3). The absolute deficiency is strictly increasing in each of the other exponents. Indeed with m fixed,
\[
D(mp^k)=p^k\left(2m-p\sigma(m)/(p-1)\right)+\sigma(m)/(p-1),
\]
and the coefficient is positive by that saturation bound. At a given one-step floor Y_p=906465p with p raised, we thus have Y≥Y_p, D(Y)≥D(Y_p) and D(Y)/Y≤D(Y_p)/Y_p. The last assertion follows from monotone abundancy.

If the first fresh base fails, all fresh primes q exceed the integer L=(s_Y−183)/2. Each prime-power block contributes strictly less than 1/(q−1)≤1/L to log abundancy. To attain abundance, their total log contribution has to exceed −log(1−D(Y)/(2Y))≥D(Y)/(2Y). Therefore the number t of fresh bases satisfies
\[
t>\frac{D(Y)}4\left(1-\frac{D(Y)}Y-\frac{183}{Y}\right)
 \ge\frac{D(Y_p)}4\left(1-\frac{D(Y_p)}{Y_p}-\frac{183}{Y_p}\right).
\]
The four exact floors are in [the replay output](check-duet23.out). These are simultaneous mathematical bounds at every core height, not a completion search.
