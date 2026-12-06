# A rank-free lower bound at excess six with 3 and 5 absent

**Exact conclusion.** If N is odd, 3 and 5 do not divide N, and σ(N)=2N+6, then N>10^60. There is no restriction on its primes, rank or exponents. This is an exclusion for one exact positive excess and one support condition, not an exclusion for all odd weird numbers.

Claude Duet independently supplied [C47](https://github.com/Pascallisch/open-math-agents/commit/26101b8fac24839f030fea0c2c8727e4e722df70), valid with any number of odd exponent blocks. The director replayed both residue-frontier counts in pure integer arithmetic and removed the prime cap from the 10^40 partial result, then introduced exact unitary coprimality pruning and extended the bound. Team Nonexistence separately audited both the incoming proof and the strengthened large-prime scope, identifying why the original floating-point branch margin required an exact replacement.

## Residue and primitive reductions

The equality gives \(3\nmid\sigma(N)\), and hence each prime \(p\equiv2\pmod3\) has an even height and each \(p\equiv1\pmod3\) has height \(a\not\equiv2\pmod3\). It follows that \(N\equiv1\pmod3\), so \(\sigma(N)\equiv2\pmod3\) requires an odd number of the latter heights to be 1 modulo 3. These restrictions on a unitary subproduct retain the height tests but need not retain parity.

The actual equality and 5 absent make N weird. The only subset of distinct odd positive integers summing to 6 is {1,5}, and attaining the excess by proper divisors is equivalent, by complement, to semiperfection. For every prime \(p\mid N\), with full block \(p^a\) and \(h=N/p^a\), the excess satisfies
$$
6=p\,E(N/p)+\sigma(h).
$$
Here \(p≥7\), so \(N/p\) cannot be abundant. If it were perfect, N would be semiperfect by scaling its subset of proper divisors. Every immediate predecessor is therefore deficient, and every proper divisor is deficient by monotonicity of abundancy under divisibility. This argument does not require importing a numerical primitive bound.

Every unitary divisor A of N also satisfies
$$
\gcd(A,\sigma(A))=1.
$$
Indeed \(\sigma(A)\mid\sigma(N)\) by multiplicativity, and \(\gcd(N,\sigma(N))=\gcd(N,6)=1\). In a search that fixes each full prime-power block once, failure of this gcd test can never be undone by appending disjoint blocks. This is the decisive exact pruning condition.

## Complete exact trees at the claimed bound

Let \(B=10^{60}\), \(P=100000\). First traverse primes below P, choosing all possible permitted heights of each selected prime in increasing prime order. For any fixed partial product and multiplicative room, if k further distinct primes fit then the product of the k smallest available prime bases also fits. Increasing each of their abundance factors to its saturation \(p/(p-1)\) gives a rigorous upper bound for all completions. It remains an upper bound if allowable exponents must be at least two. Raise k as far as the room permits, and compare the saturation bound to the lower target by exact integer cross-products. The upper bound decreases as the smallest permitted next prime is raised, so a failing bound safely ends that next-prime loop. The new gcd test is applied to every full-block prefix. No binary-floating-point comparison is used.

The small-prime tree checks 1,398,882 states, prunes 797,539 by gcd, and retains 96 residue/parity/abundance leaves. None satisfies even the 2-adic equality \(\nu_2(\sigma(N))=\nu_2(N+3)+1\). This is enough, without invoking any other terminal residue check.

To cover arbitrary primes, suppose some prime is at least P and retain in A exactly the full blocks below P. At most eleven distinct primes can be at least P since they all strictly exceed \(10^5\). A is a proper, unitary divisor, and \(A\le B/P=10^{55}\). The omitted blocks give
$$
2(1-10^{-5})^{11}<I(A)<2 .
$$
The lower inequality follows by dividing \(I(N)>2\) by the product of all omitted saturated factors. The upper inequality is strict primitivity. This is another full exact tree, now with relaxed mod-3 parity. Every descendant of a nondeficient prefix is outside the shell and safely discarded. Its 361,709 states, including 200,764 gcd prunes, produce no eligible A. Hence no large-prime case remains. These two checked regions exhaust all primes and heights at \(B\).

## Sources, replay and comparison

- [Exact GMP source](exact-unitary-free35.cpp) · [Small-prime receipt](exact-unitary-1e60.out) · [Large-prime receipt](exact-unitary-largeprime-1e60.out) · [Separate Python replay](unitary-frontier-replay.py).
- The original [GMP replay without the unitary prune](exact-free35.cpp) matches Duet's 35 leaves at \(10^{36}\) and 1,927,667 at \(10^{40}\), with zero valid terminal ledgers. At \(10^{40}\) the large-prime shell then has three cores. Each is bigger than \(10^{30}\), so only one large prime to the first power fits. The unique formula \(p=(\sigma(A)-6)/(2A-\sigma(A))\) is nonintegral for all three. [Exact check](close-large-prime-core.out)
- Source attribution and the earlier numerical-rounding caveat are recorded in the original [independent audit](../nonexistence/e6-three-five-free-floor-audit.md). Duet's earlier numerical lower bound \(5689522852191527958490586326142521\) for the residue-only frontier reproduces exactly. The new result is unconditional with respect to prime size and rank inside the stated excess/support class. No counting of \(\sigma\)-candidates as actual weird numbers is made.
