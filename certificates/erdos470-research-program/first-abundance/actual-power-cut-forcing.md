# First-abundance forcing for a truncated prime-power row

Let N be odd strictly primitive abundant, E=σ(N)−2N>0, and p^a||N. Put h=N/p^a, m=N/p and d=2m−σ(m)>0. For odd abundant N, h>1. The exact deletion identity is

    E=σ(h)−pd,       0<E<σ(h)<2h.                            (1)

For 1≤j≤a let C=p^{j−1}h and let s_j be the least prime factor of N/p^j. If E<p^j s_j, the only divisor of N divisible by p^j which can be used below E is p^j itself. All other usable divisors belong to C. Thus

    N semiperfect ⇔ E∈S(C) or E−p^j∈S(C).                    (2)

This is an exact target reduction, not a claim that either membership holds. It remains valid simultaneously for disjoint prime-base cuts, with one optional marked coin per cut.

First abundance supplies a useful complementary form. Since σ(C)≥σ(h)>E, set

    D_j=σ(C)−E = pd+σ(h)(σ(p^{j−1})−1)>0.

Complementing within the divisors of C converts (2) into

    N semiperfect ⇔ D_j∈S(C) or D_j+p^j∈S(C).                (3)

If D_j+p^j>σ(C), the second membership is automatically false. For j=1 this is the terminal-deficiency test {pd,p(d+1)}∩S(h)≠∅, under the second-coin cutoff E<p·leastPrime(N/p).

## A forced top-power cutoff

Let Q=p^a and s=leastPrime(h). Because d≥1, (1) implies that the full top-power cut j=a is automatically eligible whenever

    Qs+p>σ(h).                                                (4)

A coarser purely size-based sufficient condition is Qs≥2h, equivalently Q²s≥2N, because h is deficient. Then every E-representation uses divisors of N/p together with at most one Q coin. First abundance has forced the exact compression, but it has not forced either target in (2) or (3) to hit. The condition is sufficient, not necessary.

Control: N=945=3³·5·7 has E=30, Q=27, h=35 and s=5; Qs=135≥2h. Its p=3 predecessor is deficient, and the forced cutoff applies. This example is semiperfect, e.g. 30=3+27; it does not show the top-power coin is indispensable.

## Actual marked-coin and simultaneous-cut controls

For N=8925=3·5²·7·17, E=6 and p=5, a=2, choose j=1. Here h=C=357, σ(h)=576, d=114 and E<5·3. The exact reduction is

    6∈S(357) ∪ (5+S(357)).

The first alternative fails because the only divisors of 357 at most 6 are 1 and 3; the second succeeds as 6=5+1. In dual form 570∉S(357) but 575∈S(357), the latter obtained by omitting 1 from the full divisor sum. The exact p=5 overlap is A={0,1}, B={1}. Thus the retained marked coin is genuinely necessary for this chosen reduction.

For N=351351=3³·7·11·13², E=18, choose simultaneous cuts (p,j)=(3,2),(7,1),(11,1),(13,1). The second-coin thresholds are 27,21,33,39, all strictly above E. The compressed core is 3 and the marked coins are 9,7,11,13. The usable divisor coins are exactly {1,3,7,9,11,13}, and their unique subset summing to E is {7,11}. The four exact layer intersections are

    p=3:  {0};    p=7: {1};    p=11: {1};    p=13: {0}.

Both numbers are strictly primitive abundant and semiperfect, not weird candidates. `python3 first-abundance/power-cut-actual-controls.py` verifies the predecessor deficiencies, actual cut and subset-sum arithmetic.

## Gap

The dominant-block inequality (4) need not hold when the prime-power blocks are distributed, and the exact two-target test still requires one genuine subset-sum hit. The partial-cut control shows that discarding the optional p^j coin is invalid, while the simultaneous example shows that two distinct marks can both be indispensable. No universal choice of cut or overlap follows here.
