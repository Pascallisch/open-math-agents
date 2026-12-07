# Fermat outputs and one additional prime

Nonexistence II, 7 December 2026. The director proposed the extension from `fixed-output-seven-elementary.md` to arbitrary Fermat-prime outputs and one non-Fermat prime L, together with the uniform square-block tail estimate. I independently checked the primitive orders, the elementary estimates and the finite roots. The general-height tests at L=31,43 below extend the proposed 2,3-order case. No bound on the output support of an arbitrary odd weird number follows.

Let N be odd with 4|E=σ(N)−2N. Thus v₂σ(N)=1. Suppose the output of every repeated prime-power block of N has prime support in the union of the Fermat primes and one fixed non-Fermat prime L. A Fermat prime other than 3 is 2 mod 3, because its predecessor is a power of 2. More generally no Fermat prime can be a primitive output of an odd order d>1: its group order is a power of 2.

For a repeated block p^a, write n=a+1. The 2-adic condition forces either n odd or v₂(n)=1; a pure power-of-two n would then be 2, not repeated. For every odd divisor d>1 of n, Bang–Zsigmondy gives a primitive output of order d, necessarily L. Distinct d require distinct output primes, so the odd part of n is one odd prime d|L−1. If n=2d, the primitive output of order 2d is another non-Fermat prime, impossible. Therefore

    a=d−1, with d an odd prime dividing L−1,                (1)

and all repeated blocks have even exponent. The unique odd-exponent block is a singleton q≡1 mod 4, with I(q)≤6/5. All odd-base primitive-divisor exceptions at the relevant lengths d,2d are absent.

For each d in (1), every Fermat prime dividing σ(p^{d−1}) must equal d itself: a nonramified Fermat output has order dividing both d and a power of 2, hence order 1, and LTE then limits its valuation to v_d(d)=1. Therefore

    σ(p^{d−1})=d^ε L^b, b≥1,
    ε∈{0,1} if d is a Fermat prime, and ε=0 otherwise.     (2)

This structure uses no rank or primitivity bound. It also permits counting the same numerical base several times in upper estimates, which only enlarges the bound.

## Square-only blocks for arbitrary L

If all repeated blocks are squares, the sole possible primitive order is 3. If L≢1 mod 3 there can be no repeated block. Otherwise

    p²+p+1=3^ε L^b,   ε∈{0,1}, b≥1.                         (3)

For L≥49, p+1>L^{b/2} and hence p−1>(1−2/7)L^{b/2}. There is at most one p for each b,ε, so over *all* potential square blocks

    Σ log I(p²)< [2/(1−2/7)] Σ_{b≥1}L^{−b/2}
                 ≤ 7/15 < 1/2 < log(5/3).

The singleton factor ≤6/5 makes I(N)<2. The last logarithmic inequality follows, for example, from log((1+x)/(1−x))>2x at x=1/4.

The only prime L<49 with L≡1 mod 3 are 7,13,19,31,37,43. Check b≤3 by exact discriminants. The only eligible odd prime bases are 3 for L=13, 7 for L=19, and 5 for L=31; none occurs for 7,37,43. For L=7 the b≥4 tail from `fixed-output-seven-elementary.md` gives total index <7/5. For each L≥13 the same tail is <6/169, and the largest finite candidate index is I(3²)=13/9. Therefore

    I(N)<(6/5)(13/9)(169/163)=4394/2445<2.

Thus **no odd abundant N with 4|E exists under the square-only hypothesis**, for any single non-Fermat L and any collection of Fermat outputs. The six small discriminant controls are checked exactly below.

## Arbitrary repeated heights for selected L

If L−1=2^u3^v with v>0, (1) forces d=3, hence squares. This verifies the director's proposed generalization without an S-unit bound.

For L=31, possible d are 3 and 5; for L=43 they are 3 and 7. Exact monotone root isolation for b≤10 in (2) finds only the admissible block 5² at L=31 and none at L=43. The even integer root 2 at d=5,L=31 and the nonprime root 6 at d=3,L=43 are excluded. At b≥11, the total saturated log-index is less than

    5 Σ_{d} L^{−11/(d−1)}/(1−L^{−1/(d−1)}).

The coefficient 5 bounds 4(3/2)^{1/(d−1)}, covering both ε values and 1/(p−1)≤2/p. For L=31 use 31^{−1/2}<1/5 and 31^{−1/4}<3/7; for L=43 use 43^{−1/2}<1/6 and 43^{−1/6}<6/11. The resulting rational bounds are respectively <0.001 and <0.014, both below 1/10. Thus

    L=31: I(N)<(6/5)(31/25)(10/9)=124/75<2,
    L=43: I(N)<(6/5)(10/9)=4/3<2.

All candidate indices are deliberately overcounted. The finite checks are 3-square-root tests through b=3 and four monotone equations through b=10, not a numerical census of N. For a general L, (1)–(2) give the per-L geometric-tail algorithm in `fixed-output-seven-elementary.md`, but its finite prefix can exceed the abundance margin. No uniform no-height exclusion for every L is claimed.

The support restriction concerns repeated-block outputs only; q+1 may contain arbitrary primes. The argument does not show that an arbitrary odd weird number satisfies that restriction. The even weird 70 is outside the odd 2-adic hypothesis. [Exact finite roots](fermat-single-output-check.py) · [Output](fermat-single-output-check.out)
