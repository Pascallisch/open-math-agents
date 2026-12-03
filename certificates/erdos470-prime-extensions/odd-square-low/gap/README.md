# A fixed-rank gap from the perfect index

For any odd square or odd squarefree integer n>1, let k be its number of distinct prime factors and E=σ(n)−2n. The following effective bounds hold for primes and exponents of every size.

| Family | Constant C | Bound |
|---|---|---|
| Odd squares | ⌈2k(3/2)ᵏ⌉ | n ≤ 2·\|E\|·C^(4ᵏ−1) |
| Odd squarefree integers | ⌈2k(4/3)^(k−1)⌉ | n ≤ 2·\|E\|·C^(2ᵏ−1) |

Consequently, at fixed k and bounded absolute excess the search is finite in both families. The bound grows rapidly with k. The proof also gives a smaller bound based on the factors actually encountered. Every odd integer of odd excess belongs to the square family.

Finiteness and computability at bounded rank for quasiperfect numbers, the special case E=1, are classical. Hagis and Cohen attribute these facts to Dickson and Pomerance. Their feasible prime-power tests at E=1 also use quadratic characters of prime divisors of σ(n). Our numerical applications concern different excesses. [Hagis and Cohen, *Some results concerning quasiperfect numbers*, §1–2](https://doi.org/10.1017/S1446788700018401)

## Explicit uniform separation

Write I=σ(n)/n. We approximate its k prime indices by rationals with controlled denominator. First suppose n is a square. An individual prime power pᵉ contributes two positive integers p and p^(e+1). Sort all 2k such integers in increasing order. For each prime begin with the factor 1. At the first integer p replace the current factor by p/(p−1). At the second integer p^(e+1) replace it by its exact index σ(pᵉ)/pᵉ.

Let A be the product of the current factors, written over the product D of their displayed denominators, with no cancellation required. Every current numerator is odd. Therefore |A−2|≥1/D. Let z be the smallest unprocessed integer. Any as yet omitted factor differs from 1 by at most 1/(p−1)≤(3/2)/z. A factor currently at its limit differs from the exact index by (p/(p−1))/p^(e+1)≤(3/2)/z. Every exact or approximate factor is at most 3/2. Replacing the factors one at a time in their product now gives |I−A|≤k(3/2)ᵏ/z.

If z>CD, this error is below 1/(2D), hence |I−2|≥1/(2D). Otherwise process the next integer. Its new denominator is at most z times the old D, so D′≤CD². Starting from D=1, after j processed integers we have CD≤C^(2ʲ). If the approximation never stops early, after 2k steps it is exact and |I−2|≥1/D. Both alternatives give the stated square bound since |I−2|=|E|/n.

For squarefree n, process only the k primes p and replace 1 directly by (p+1)/p. The product A over any processed subset differs from 2. For an empty subset it is 1. For a singleton it is at most 4/3. For at least two primes, its numerator is divisible by 4 and the denominator D is odd, so the numerator cannot equal 2D. Again |A−2|≥1/D. Each omitted factor differs from 1 by at most 1/z and every factor is at most 4/3. The product error is at most k(4/3)^(k−1)/z. The same denominator recurrence now has at most k steps, yielding the second bound.

A separate compactness argument checks the underlying separation. In any sequence with bounded k, pass to a subsequence where each ordered prime is fixed or tends to infinity. Factors of primes tending to infinity converge to 1 uniformly in their exponents. For each fixed square base, pass again so the exponent is fixed or tends to infinity. Its limiting numerator is odd in either case. The resulting finite rational product cannot equal 2. In the squarefree case the limit is the index of a finite odd squarefree product, which also cannot equal 2. Thus no such sequence can have index tending to two.

Lean checks the product perturbation step, the denominator-growth induction step and the parity inequalities. The explicit global bound follows from the sorting and approximation argument above. A Python checker verifies the local error and separation inequalities with exact fractions on 81,921 square and 637 squarefree factorizations and three high-exponent controls. It also compares σ with direct divisor sums on all 8,173 applicable integers in [3,20000]. [Lean arithmetic](GapArithmetic.lean) · [Exact rational checks](uniform.py)

## An excess-15 application with two unbounded seed exponents

Suppose n=3ᵃ7ᵇt is odd weird, a≥4, b≥2, gcd(t,21)=1, and every prime of t occurs exactly twice. **At excess 15, t must have at least seven distinct prime factors.** The earlier quadratic and valuation tests give b≥10 and require exactly one cofactor prime congruent to 1 modulo 3. They ruled out four or fewer cofactor primes. Here we also exclude every five- and six-prime cofactor, allowing every size of n and both seed exponents. [Previous ranks and the character sieve](../norm/README.md)

After choosing some cofactor primes, write t₀ for their product of squares. The preceding h=3ᵃ7ᵇt₀ must be deficient whenever any new prime remains. Otherwise adjoining another square prime power gives excess at least σ(h)>15. The seed limit is R=(7/4)σ(t₀)/t₀. If R<2, use it as a uniform upper bound on I(h). If R>2, increase the two seed exponents together until both exceed a pair at which I(h)>2. Every deficient h has at least one exponent below this pair. For each such fixed exponent, the index increases with the other up to a rational limit unequal to 2. This follows from its odd numerator. If the limit is below 2, use it. Otherwise take the last deficient finite value if there is one. The maximum over these rows gives a computable upper bound H<2 on all deficient h. The independent procedure splits the free exponent of one prime at a time into its current value and all higher values. It bounds the same deficient prefixes.

If m primes remain and the next is q, one needs H(q/(q−1))ᵐ>2. Bernoulli's inequality yields q<2m/(2−H). The other enumeration independently solves the sharper necessary inequality H(1+1/q+1/q²)ᵐ>2 by integer comparisons. Its remaining-prime estimate allows each later prime to be as small as q. The first enumeration instead uses the smallest available primes in each modulo-3 class. Both visit all possible prime supports. The largest cap on any single prime is 20,613 at rank five and 31,035,252 at rank six. Both are inside the independently certified prime classifications.

For a surviving support, the exact seed equation is bilinear in 3ᵃ and 7ᵇ. The independent checks solve in opposite directions and found no solution. They agreed on all 230 five-prime supports and all 359,158 six-prime supports.

From this directory, first generate the two 100-million prime classifications using the preceding note's commands. The 40-million argument covers every proven next-prime bound. The primary records any prefix exceeding its allotted sieve, with zero such prefixes in these runs. The audit stops if a larger sieve is needed.

    python -BI uniform.py
    python -BI excess15.py ../norm/factors.tsv 5 diagonal 40000000
    python -BI excess15.py ../norm/factors.tsv 6 diagonal 40000000
    python -BI audit15.py ../norm/characters.tsv 40000000 5
    python -BI audit15.py ../norm/characters.tsv 40000000 6

For the Lean checks use Lean 4.33.1 with Mathlib and run the following from a Mathlib environment.

    lean -DwarningAsError=true GapArithmetic.lean

Codex developed the explicit estimates and performed the computations for Pascal Wallisch. The general existence question remains open. [Output and independent support digests](results.txt)
