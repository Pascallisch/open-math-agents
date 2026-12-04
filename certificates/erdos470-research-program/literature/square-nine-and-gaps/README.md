# Two consequences of the literature scout's work on odd weird numbers

The literature scout derived the excess-nine size bound below from a quadratic-residue argument used by Cohen. The scout also found a necessary condition for a smallest counterexample to Team Existence's conjecture on divisor subset sums. The director independently verified the size bound, proved finiteness at each fixed rank for the gap test, and checked the gap identity through four distinct prime factors. These are results on specified families. The original existence question remains open.

## An excess-nine witness must exceed 10^45 when 3 does not divide it

Let N be odd, 3 coprime to N, and σ(N)=2N+9. The oddness of σ forces N=x² by pairing complementary divisors. A prime q dividing σ is odd and different from 3. Also q does not divide x. Since 2x²+9=0 modulo q, −2 is a quadratic residue, giving q=1 or 3 modulo 8. Each prime-power block thus has a divisor sum congruent to 1 or 3 modulo 8 and coprime to 3, to every prime dividing N, and to every prime congruent to 5 or 7 modulo 8.

The scout's exact knapsack uses these restrictions to bound σ(N)/N from above by 1458821/737280 for N≤10^45. Each allowed prime has an even exponent. The program bounds its contribution by p/(p−1), rounds its least possible size cost downward, and relaxes the distinct primes beyond its cutoff to repeated copies of a single favorable item. Each relaxation increases the bound. This motivates the computational result independently of the scout's reading of Cohen. [Cohen on quasiperfect numbers, pp. 82–83](https://www.fq.math.ca/Scanned/20-1/cohen.pdf#page=2) · [Cohen, Generalised quasiperfect numbers](https://doi.org/10.1017/S000497270001159X)

The director's separate certificate bounds (σ(N)/N)^t / N multiplicatively. For each permitted prime p<200 find the least even exponent a consistent with the residue restrictions, required support primes and the size cap. An included block contributes at most (p/(p−1))^t / p^a. An optional prime can also contribute 1. For p≥200 the block contribution is <1, as follows by monotonicity from the checked inequality at 200. In the three exhaustive cases 71|N, 71∤N and 31|N, and gcd(N,31·71)=1, choose t=403,403,639 respectively. Exact rational arithmetic gives 10^45 times the product bound <2^t in each case. Abundance yields the contradiction.

Any solution of the equation under these hypotheses would be weird. Its positive excess 9 cannot be made from its available divisors at most 9, which are a subset of {1,5,7}. Complementing inside the set of proper divisors shows that an expression for N would give one for 9. There is no restriction on the number of primes, their exponents, or the size of a searched prefix in the deduction N>10^45.

## A gap identity for at most four distinct odd primes

Let h be odd and deficient. Put d(h)=2h−σ(h)>0 and let Δ(h) be the largest distance between consecutive subset sums of all distinct positive divisors, allowing h as a summand. **Every such h with at most four distinct primes satisfies Δ(h)=d(h), for arbitrary exponents.** The gap between σ(h)−h and h gives the lower bound, including h=1.

For nonnegative finite sets A,B containing zero and having at least two elements, the gaps in A+B are at most max(Δ(A),Δ(B)−max(A)). Indeed, successive translates of A have gaps at most Δ(A) inside their spans. A gap between successive disjoint spans has width bounded by the second term. Write h=up^a with p prime to u and S=σ(u). The distinct divisor layers give Y(up^j)=Y(u)+pY(up^(j−1)), where Y is the set of subset sums. Hence Δ_j≤max(Δ_0,pΔ_(j−1)−S), while d_j=p d_(j−1)−S. Every divisor of h is deficient by monotonicity of the abundancy index. If Δ_0=d_0 and (p−1)d_0≥S, the d_j are nondecreasing and equality follows at every step. For a divisibility-minimal failure this forces (p−1)d_0<S, equivalently p^(a+1)d(h)<2h, for *every* exact prime power in h. This last restriction is the literature scout's deduction.

In particular, put M=max p^(a+1). A divisibility-minimal failure has 2−2/M<σ(h)/h<2. At each fixed positive rank there are only finitely many integers satisfying these two inequalities. Indeed, in an infinite sequence of distinct such integers choose a subsequence with M tending to infinity. Pass to further subsequences for each ordered prime, making it fixed or tending to infinity. For fixed primes make the exponent fixed or tending to infinity. Primes tending to infinity contribute index tending to 1. Write m for the product of the fixed finite blocks and T for the fixed primes with unbounded exponents. The limiting index equals 2, so σ(m)·product(T)=2m·product(p−1 for p in T). If T is nonempty, its largest prime cannot divide the right side. Otherwise m is perfect and divides every member of the subsequence, contradicting deficiency. This argument gives finiteness of the necessary candidates at each rank. It does not settle their gaps at untested ranks.

Both programs cover primes and exponents using unbounded intervals. Known exponent lower bounds give a lower bound on the index. Saturating open prime powers at p/(p−1) and using the smallest possible unused primes gives an upper bound. Bounds on M come from the known prime powers and the least possible fresh bases. A region is discarded when its lower index is ≥2 or its upper index is ≤2−2/M_lower. Other regions split disjointly until a singleton remains. A completed run with an empty stack certifies coverage. The primary program takes binary splits. The audit groups four prime values at once or two exact exponents and their remaining tail, in a different order.

For sorted divisor weights x the maximum subset-sum spacing equals max(x−sum of smaller weights). Each positive jump persists since subsequent weights are at least x. Conversely adjoining a weight x takes the union of the previous subset sums with their x-translate and can introduce a larger gap only between their spans. The audit independently checks the equivalent reciprocal inequalities 2/t + sum(1/v for v dividing h, v<t) ≤ 2 for every divisor t=h/x. The counts of eligible integers at ranks 1 through 4 were respectively 0, 0, 2 and 54. At rank three both implementations find exactly 315 and 26325. All 56 pass. A failure at any of the four ranks would have a divisor-minimal failure of rank at most four, which these checks exclude. The gap identity concerns deficient numbers; additional arguments are required for the odd weird problem.

## Reproduce

Run the following commands in this directory using Python 3. The primary program's rank output can be compared with each checked-in JSON file. The audit compares its independently enumerated integer lists with those files.

```sh
python -BI square_nine_bound.py 45
python -BI audit_square_nine.py
for rank in 1 2 3 4; do python -BI minimal_gap_boxes.py "$rank" | diff "rank-$rank.json" - || exit 1; done
python -BI audit_gap.py
```

A next construction test is to look for a deficient cofactor h and a fresh prime p whose nonempty divisor subsets avoid zero modulo p, while some hp^a is abundant. Team Existence is testing that criterion independently of the gap identity.
