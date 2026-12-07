# An unconditional finite prime divisor test for mixed squares and fourth powers

Let m be any positive integer. Write its abundancy σ(m)/m as a reduced fraction A/B. There are two explicit tests. Only the exponents at the primes inspected by the relevant test are restricted.

* Suppose 41 divides m. For the explicit 213-element set S, either some p in S occurs in m to an exponent outside {0,2,4}, or some p in S divides A. There is no bound on m, its abundancy, the number of fourth powers, or the other primes.
* A complementary test uses 228 primes T. If 41 divides B and all exponents at T lie in {0,2,4}, it is impossible to have v_p(A/B) ≤ v_p(71/41) for all p in T. In particular no m of this form has abundancy 71/41, even when 71 divides the numerator. The two tests have different prime sets.

The two sets are printed in [the replay output](mixed-local.out). They consist of the prime labels used by the respective finite trees. The [213-prime certificate](mixed-input-certificate.json), [228-prime certificate](mixed-local-certificate.json) and [standalone standard-library checker](check-mixed-local.py) include recursive Lucas primality proofs. Both arguments work using only valuations. Neither oddness nor any support or exponent restriction outside the chosen finite set is necessary. No numerical index cutoff or enumeration of possible m enters the proofs.

## How one proof covers unbounded rank

At a node take D to be the product of the already chosen full prime powers. The remaining factor R is coprime to D. The reduced denominator of I(R) must divide R because I(R)=σ(R)/R. For the first test suppose A is coprime to S. At every p in S, v_p(I(m))≤0. Therefore any p-power in the denominator of 1/I(D) also divides the denominator of I(m)/I(D) to at least the same exponent. The second test uses (71/41)/I(D) and the stated upper bounds on v_p(I(m)). These comparisons remain valid if the valuation of the actual target is smaller still.

The nine initial possibilities are the independent choices of exact exponents 0, 2 or 4 at 3 and 5. At each internal node of a certificate, choose a prime forced into R by this denominator comparison. The first certificate can additionally choose the known input 41 even before its divisibility is forced by the denominator. Try both possible full exponents. A square can be omitted if at least the cube of the prime divides the required denominator. Each leaf certifies one of three elementary contradictions. A forbidden prime is required, a prime already fixed in D is required again, or the fifth power of some prime is required. This is impossible for the residual cofactor R.

The first tree has 936 internal nodes and 903 valuation leaves. The second has 851 internal nodes and 827 valuation leaves. The provided prime certificates verify that each listed label is prime by proving the order of a witness modulo that label is p−1. The checker reconstructs the rational denominator directly from the chosen prefix and checks all necessary branches. A test that identified the prime 41 in the reduced denominator cannot simply be reused assuming only 41 divides m. The original 228-prime tree omits a square branch at 41 in that situation; the separate 213-prime tree handles it.

## Application to an actual research branch

For D=3 in [the cubic-square crossing equations](cubic-square-resonance.md), take q=3p²−4p−8 and h=(3p−1)/2. The required cofactor index is (3p−4)/h. The following prime parameter pairs have positive cubic-square shift after both strict negative deletions.

| p | q | h | 3p−4 |
|---|---|---|---|
| 3581 | 38456351 | 5371 | 10739 |
| 14897 | 665702231 | 22345 | 44687 |
| 25229 | 1909406399 | 37843 | 75683 |

In each row 41 divides h and the numerator avoids the 228 primes, as the [crossing replay](check-mixed-crossings.py) verifies by integer arithmetic. The same numerators are also coprime to the 213-prime set S. Because h divides any physical cofactor m of this reduced index, 41 divides m. Each h and each numerator are odd. For odd m, the equation hσ(m)=(3p−4)m makes σ(m) odd, so m is square. The first certificate therefore forces some particular member of S to occur in m to an even exponent at least six. This is a claim about a prime in a fixed finite set even if arbitrarily many primes outside it already occur to the sixth power or higher. More generally the same conclusion holds at any such crossing with 41|h and a numerator coprime to S. These rows specify genuine prime parameters for the crossing equations. No integer cofactor matching any of the three indices is asserted. Exponents six and above are open here unless some other theorem applies. No assertion of computational priority over narrower previously enumerated profiles is needed.

### A shorter list at the crossing

For an odd square m with 41|B, A coprime to the 44 primes in the [size-assisted certificate](mixed-wide-certificate.json), and I(m)<34789093/16936075 (about 2.05414), one of **37 specified primes** divides m to at least the sixth power. The seven additional primes in the coprimality test only enter lower bounds at leaves. They need no height restriction. The three displayed crossing parameters all pass this stronger test.

The [independent size calculation and 37-prime replay](check-mixed-marked-crossing.py) uses the same nine initial cells. Every interior node tries both heights for a forced prime. Every valuation leaf contradicts an already assigned or forbidden base. At each remaining leaf the residual denominator forces a set of additional primes in the cofactor; since m is square, each contributes at least I(p²). Multiplying these factors by I(D) gives a lower bound on I(m). The minimum of the eight leaf bounds is the stated rational number. The argument reads 44 primes; only 37 are ever assigned a full height. It leaves all other prime powers of the square unrestricted. This threshold is specific to this particular certificate.

The Dreamer and Thing 2 provided the initial reconstruction and quartic controls; [their return](https://github.com/Pascallisch/open-math-agents/commit/c29158f56f5b82f286f336ee29007c88a6df283e) and the [forced-denominator inversion](unknown-exception-denominator.md) give the background. Terra Nonexistence I identified the denominator-rooted supply graph and tested 71/41 with a long formal graph, then [proved the fixed-ratio exclusion independently by hand](../../../nonexistence/nonexistence-i-20261207/71-41-mixed-hand-tree-terra.md). The director derived the general finite-local-valuation certificate and the 41-input version, constructed both trees, certified the primes and checked the three strict crossings. Terra Nonexistence II independently audited the residual exponent rules and the tables. Formal supply graphs need not satisfy the actual cyclotomic factor equations. These results restrict exponents at finitely many primes; Erdős 470(i) remains open.
