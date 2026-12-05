# A height lower bound for a remote tail at fixed kernel

5 December 2026. Director transfer and synthesis, independently checked by Team Nonexistence. The literature scout checked the fixed-order sieve, its conductor independence and the analytic sources. This uses the existing team's averaged-menu argument and the independently checked STOP-marker gap. It does not claim a first least-prime height theorem or an unconditional rank bound.

Let 3∥N, write N=3H, and assume σ(N)−2N is 2 or 14. Let K be the squarefree kernel of H. Fix K and a bound t on the number of distinct primes in a unitary anchor U of H, where U includes the complete prime-power block at each odd-exponent input prime. Write H=UV with V>1, so V is square, and put Q=P⁻(V). Define
\[
\gamma=\frac{3}{2I(U)},\qquad I(x)=\frac{\sigma(x)}x.
\]
There are positive constants depending only on K and t (uniform in the actual anchor bases and heights) such that for sufficiently large Q,
\[
\log V \gg_{K,t} Q^\gamma\sqrt{\log Q\log\log Q}.
\]
In particular on the specified four-prime square core with U=A=5^b7^c89^d97^e, the power of Q is at least
\[
\gamma_0=(3/2)/(302155/202752)=304128/302155>1
\]
at arbitrary core heights. This statement allows arbitrary exponent heights and arbitrary rank in V. It is a necessary lower bound, not a global exclusion.

## Why the same sieve works at fixed K

Write 2σ(H)=3H+w for w=1 or 7. If an odd prime p∤42K divides σ(H), the equation implies p∤H and 3H≡−w mod p. Thus χ(p)=1 for the quadratic character of Q(√(−3wK)). Its squarefree radicand includes 3 because 3∤wK. In the E2 branch K=1 is impossible: square H gives 2σ(H)≡2 mod4 but 3H+1≡0 mod4. In the E14 branch K=7 is impossible: H would be nonsquare and 7 mod8, whereas the nonsquare equation first gives H≡3 mod4 and at least one odd-exponent prime block with factor 4 in σ(H), forcing H≡3 mod8. These are exactly the cases where the sole odd prime in the conductor could be 3 and the conductor could be the odd prime 3. In all permitted cases the conductor D is either even, or has at least two odd prime factors. It never divides any odd prime d. Therefore χ cuts the progression l≡1 mod d for primes l into two equal halves. The overlap discussion is at **odd prime** d, which is all the growing-menu count needs.

For any even exponent e, its successor e+1 is odd. If an odd prime d divides e+1 then Φ_d(p) divides σ(p^e). Every permitted inert output l≡1 mod d removes all d−1 exact-order residues modulo l for an input prime p, in addition to residue zero. Discard l|42K, safely treating ramified or exceptional outputs. The [earlier averaged-menu sieve](../nonexistence/odd-excess-height.md) and its [global fixed-excess audit](../nonexistence/fixed-excess-growing-mass-audit.md) now apply with this fixed conductor and global inertness exclusion. Here are the ingredients relevant to uniformity.

- For a fixed d, the weighted mean number of extra roots is 1/2; the prime-input test adds one. The upper count is O_K,d(X/(log X)^(3/2)). Partial summation gives a convergent reciprocal tail. The argument also works at any fixed odd *composite* index whenever D does not divide that index; in the square-K=1, E14 case D=84 has a 2-part so it works at every odd index. This extension is not needed in the height estimate.
- In a shell [X,2X), with 3≤L≤(log X)², the established averaged estimate is O_K(XL/[√log(2L)(log X)^(3/2)]) for the union of input primes having some allowed even e<L. Indeed the estimate uses the prime labels d≤L+1, fixed progression density 1/(2φ(d)), and the Bombieri–Vinogradov average over moduli lcm(D,d). The few labels dividing D have bounded multiplicity. The inherited dyadically restarted lower cutoff W≥max(C_K,L³) exceeds the finite exceptions and permits all large inert outputs, without an upper cutoff relative to Q. This is the prior averaging argument applied to the new fixed character, not an assertion of a uniform estimate in a growing K.

## Uniformity in the moving anchor and the height argument

Every proper unitary anchor U is strictly below 3/2: if 2σ(U)−3U≥1 and U>1, adjoining a fresh block already increases the actual normalized excess above 7 (the first step contributes p(2σ(U)−3U)+2σ(U)). The empty anchor is already deficient. Since 3∤U, the [STOP-marker theorem](../hundredsixtyeighth/stop-marker-height.md) applied to the signed deficit, with rank bounded by t, separates I(U) from 3/2 by a positive amount depending only on t. Hence γ lies in [1+η_t,3/2] with η_t>0, and the bounds below are uniform in the anchor. For the fixed prescribed core the saturated ceiling alone gives γ≥γ₀.

The target yields I(V)>γ, so the reciprocal sum over its primes is greater than (1−1/Q)log γ. Put X₀=e^(−4)Q^γ. The quantitative prime Mertens estimate, uniformly over γ in the indicated compact interval, gives
\[
\sum_{Q\le p<X_0}1/p=\log\gamma-\frac{4}{\gamma\log Q}+o(1/\log Q).
\]
Thus the actual included primes above X₀ carry at least c/log Q of reciprocal mass for an absolute positive c when Q is large. Let L=κ√(log Q loglog Q) with κ sufficiently small depending on K. In dyadic shell j above X₀, count as low exponents those below L_j=L·2^(−j/2). For active shells L_j>2, their logs X are comparable to log Q, and the averaged sieve gives total low mass O_K(L/[√log(2L)(log Q)^(3/2)]). Here the sum of L_j/√log(2L_j) is O(L/√log(2L)), by splitting at √L. This is smaller than half the required mass. In each remaining high-exponent shell every input p has e p log p ≳ L X₀ log Q. That inequality also holds when L_j≤2, since the allowed exponents are at least two. Summation against 1/p gives log V ≫ L X₀, as claimed.

## A growing-menu escape budget uniform over anchor heights

Fix a finite list of odd prime labels. Its eligible bases have a convergent reciprocal sum by the fixed-order sieve. Their contribution to log I(V) is at most their sum of 1/(p−1), and tends to zero uniformly when all p|V exceed X. Since log γ≥log(1+η_t)>0 for the moving anchor, for sufficiently large X at least half of this positive budget must come from primes whose successors avoid **every** label in the fixed list. In fact there must then be more than (X−1)log(1+η_t)/2 such primes, because p>X. This condition does not depend on the height of any input prime power. For the concrete four-prime core replace η_t by the explicit γ₀−1. For labels consisting of all odd primes up to a fixed bound this forces many successors with no prime factor up to that bound, not just one exceptional successor. The tail estimate is asymptotic and its constants were not evaluated for a numerical cutoff.

The same budget can use a prescribed **growing** menu. For any fixed ρ>0, set f_ρ(p)=√log p/(loglog p)^(1/2+ρ). The averaged sieve with L=f_ρ(2X) bounds the low-label reciprocal mass in shell [X,2X) by O_K,ρ(1/[log X·(loglog X)^(1+ρ)]). Summing over shells p≥Q gives O_K,ρ((loglog Q)^(-ρ)). Thus, for Q sufficiently large, the primes whose successors have no prime factor ≤f_ρ(p) account for all but o(1) of the fixed positive log γ budget. Their count is greater than (Q−1)(log γ−O_K,ρ((loglog Q)^(-ρ))), without a cap on the number of other fresh bases. This quantitative strengthening uses the same growing-menu summation as the earlier odd-excess audit.

The argument leaves arbitrary moving kernels, unbounded anchor rank, and unknown availability of exact solutions. It does not turn these necessary conditions into a contradiction.
