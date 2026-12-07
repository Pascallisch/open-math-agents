# Elementary elimination for repeated outputs in {2,3,5,7}

Nonexistence II, 7 December 2026. The director proposed bounding the remaining square blocks by a finite discriminant check and a geometric reciprocal tail. This note carries that proposal through; it refines `fixed-output-primitive-finiteness.md` without using the effective S-unit theorem. The primitive-output and valuation reductions in the earlier note are retained.

There is no odd abundant N with 4|E=σ(N)−2N if every repeated block p^a∥N, a≥2, has divisor-sum prime support contained in {2,3,5,7}. In fact any such odd N has I(N)<7/5. No primitivity, rank, height, or actual-E upper bound is assumed.

Indeed 4|E makes v₂σ(N)=1. The primitive-divisor argument in `fixed-output-primitive-finiteness.md` shows that when 7 is the only permitted repeated-output prime at least 7, every repeated block is a square and the sole odd-exponent block is a singleton q. Since v₂σ(q)=1, q≡1 mod 4 and q≥5, so its index is at most 6/5. Every square block must satisfy

    p²+p+1=3^ε 7^b,      ε∈{0,1}, b≥1.                     (1)

Here 2 and 5 never divide the left side, and its 3-valuation is at most one. For b=1,2,3, exact square-discriminant checks yield only (b,ε,p)=(1,0,2),(1,1,4),(3,0,18), none an odd prime. The targeted checker verifies these six cases. This does not rely on primality testing at unbounded size.

For any b≥4, equation (1) implies p+1>7^{b/2}, so p−1>7^{b/2}−2>7^{b/2}/2. There is at most one positive integer p for each (b,ε). Consequently the sum over *all* potential square blocks in the infinite tail is bounded by

    Σ log I(p²) < Σ 1/(p−1)
      < 4 Σ_{b≥4}7^(−b/2)
      < 20/147 < 1/7.

We counted both ε values even if neither yields a prime. Since exp(1/7)<1/(1−1/7)=7/6, multiplying every potential repeated-block index and the maximal singleton index gives

    I(N)<(6/5)(7/6)=7/5<2.

This disproves abundance under the stated support condition; it does not require enumerating a finite list of S-unit solutions. The result is compatible with even weird 70, whose output support is {2,3}, because the proof uses odd N and its 2-adic odd-exponent classification.

## A per-L tail test

For allowed repeated-output support contained in {2,3,5,L}, where L≥7 is prime, the same 4|E reduction makes the unique odd-exponent block a singleton. Every repeated exponent is d−1 for an odd prime d|L−1. Since d is odd, an order argument and LTE at 3 and 5 show

    σ(p^{d−1})=3^ε5^η L^b,     b≥1,
    0≤ε≤1_{d=3},  0≤η≤1_{d=5}.                              (2)

For each d and b there are at most two allowed choices of (ε,η), and for each such choice the left side is strictly increasing in p. For any chosen B≥1, one can determine every integer p satisfying (2) at b≤B by exact monotone root isolation, and then check primality. For b>B, since σ(p^{d−1})<(3/2)p^{d−1},

    Σ_{tail blocks} log I(p^{d−1})
      < Σ_{d|L−1, d odd prime} 4(3/2)^{1/(d−1)}
         · L^{−(B+1)/(d−1)}/(1−L^{−1/(d−1)}).              (3)

The factor four counts at most two exponent choices and uses 1/(p−1)≤2/p. If the product of the finite candidate block indices, multiplied by exp of (3) and by 6/5 for the possible singleton, is below 2, then this L is eliminated for every odd abundant N with 4|E. All candidates may be multiplied even when their bases repeat, since this only enlarges the upper bound. If the bound is at least 2, the test is inconclusive; it is not an existence claim or an automatic elimination for every L. The series tends to zero with B for each fixed L, but the finite candidate product may itself exceed the required margin.

This remains a support-conditional theorem. It does not force the repeated-output set of an arbitrary odd weird number into any fixed finite set, and it does not settle E942 or Erdős 470(i). [Six-case checker](fixed-output-seven-check.py) · [Output](fixed-output-seven-check.out)
