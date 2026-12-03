# A relative excess bound for every odd weird integer

Let N>1 be odd, let E=σ(N)−2N, write pᵉ∥N for the exact prime powers, and set

    k = number of distinct prime divisors of N,
    C = 5k,        L = ∏ min(e+1,4).

If N is weird, then

    N ≤ 2E · C^(L−1).

In particular, at any fixed k the relative excess E/N is bounded away from zero for **all** odd weird candidates, with arbitrary prime multiplicities. Each choice of k and an upper bound on E gives a finite size cutoff using L≤4ᵏ. The resulting bounds grow quickly. For the direct witness family 3ᵃm with m squarefree and coprime to 30, a≥2 and E=6, the sharper L is min(a+1,4)·2^(k−1). This gives an explicit cutoff even when the exponent of 3 is odd and larger than one. [Earlier square and squarefree bounds](../odd-square-low/gap/README.md)

## Proof

Use I=σ(N)/N. For each prime with e≤3 place one event with value p in increasing numerical order. At that event replace the factor 1 by its exact index σ(pᵉ)/pᵉ. For each e≥4 place two events, at p and p^(e+1). At the first take the limiting index p/(p−1). At the second replace it with the exact index. Start with every factor equal to 1. At any stage write the product of the displayed numerators and denominators as U/D, without cancelling.

If some base is still represented by its limiting index, the largest such base P divides U and cannot divide 2D. Indeed the denominator factors are completed prime powers coprime to P and integers q−1 with q≤P. Also P is odd. Thus U≠2D. If no limiting factor is present, U/D is the exact index of the product h of the completed prime powers. This h is a unitary divisor of N, meaning gcd(h,N/h)=1. Equality U=2D then means h is perfect. A perfect divisor makes every multiple semiperfect by multiplying its representation as a sum of proper divisors by the quotient. Equality is therefore impossible for weird N. Every stage satisfies |U−2D|≥1.

Write A=U/D and z for the next event. A discarded tail factor at an unprocessed prime is at most z/(z−1). At a currently limiting prime the exact index divided by the limiting index is 1−1/p^(e+1)≥1−1/z. Completed factors do not change. Consequently

    A (1−1/z)ᵏ ≤ I ≤ A / (1−1/z)ᵏ.

Stop early if z>5kD. Bernoulli's inequality gives (1−1/z)ᵏ≥1−k/z>0. If U≤2D−1, the inequality 2(2D−1)z≤(4D−1)(z−k) gives I≤2−1/(2D). If U≥2D+1, then D≥2 because D=1 occurs only for the initial product 1. Now (4D+1)z≤2(2D+1)(z−k), so I≥2+1/(2D). Either way N≤2|E|D.

To bound D, assign an event of exact substitution at a small exponent e≤3 the weight e+1. Assign every event for e≥4 weight 2. For an event of weight a+1 at z, the new denominator D′ satisfies D′≤D zᵃ. This is immediate for a direct substitution. For the second event of a large exponent the denominator changes by the factor pᵉ/(p−1)≤p^(e+1). If the event was processed then z≤CD, so CD′≤(CD)^(a+1). Induction from D=1 gives CD≤C^W where W is the product of processed weights. The product of all event weights is L. On an early stop D≤C^(L−1). If every event was processed then D=N≤C^(L−1). These alternatives give the theorem since E≥1 for weird N.

An independent way to check the qualitative gap is to take a hypothetical sequence with bounded k and indices tending to two. Pass to a subsequence where each ordered prime is fixed or tends to infinity. The latter contribute a limiting factor one. For fixed bases, pass again so each exponent is fixed or tends to infinity. If any fixed base has unbounded exponent, the largest such base divides the numerator of the limiting rational index and cannot divide twice its denominator. Otherwise the limit is the exact index of a fixed unitary divisor of all sufficiently late members. A limit of two would force a perfect divisor, excluding weirdness.

## The exceptional form for general odd integers

The same construction applies to all odd N>1. It gives N≤2|E| C^(L−1) at E≠0 unless it encounters a perfect unitary divisor h. Write N=ht at such a stage. Multiplicativity gives

    E = 2h (σ(t)−t).

If t=1 then E=0 and processing has finished, so N≤C^(L−1). If t is prime, E=2h and every such prime coprime to h gives the regular family. If t is composite, its largest proper divisor is at least √t, and 1 is a different proper divisor. This gives N≤(E−2h)²/(4h). Thus for a fixed nonzero E and fixed k all remaining cases have an explicit size bound. This statement makes no assumption about the existence of an odd perfect number.

Pomerance studied the equations σ(n)=kn+a and the prime-times-multiperfect exceptional family. Nielsen gives stronger bounds specifically at the perfect index. The application here is the explicit gap at positive excess for every odd weird candidate and its dependence on the individual prime exponents. [Pomerance, *On the congruences σ(n) ≡ a (mod n) and n ≡ a (mod φ(n))*](https://math.dartmouth.edu/~carlp/PDF/paper7.pdf) · [Nielsen, *An upper bound for odd perfect numbers*](https://mathdept.byu.edu/~pace/upper_bound_web.pdf)

## Checking the proof

Lean checks separation by the largest unfinished prime, the denominator growth step, both integer-cleared gap inequalities and the identity at a perfect factor. The argument linking the ordered events and multiplicative indices is given above. The two Python programs use different representations. One updates the rational product after each event and checks direct divisor sums. The other reconstructs each stage with integers and tests the exceptional-factor arithmetic on known even perfect controls.

    python -BI verify.py
    python -BI audit.py
    lean -DwarningAsError=true GapArithmetic.lean

Codex derived and checked the bound for Pascal Wallisch. [Verification output](results.txt)
