# Independent 20,000-cut replay: sparse-prefix square and singleton

Terra Existence independent bounded execution, 7 December 2026. The director proposed the hybrid split; the preceding all-height elimination and threshold certificates are credited in `terra-sparse-square-singleton.md`. This execution uses a different 20,000-position cut, exact integer arithmetic and no factorization. It does not cover unrelated prefixes or other terminal shapes and is not Dot approval.

Let H be the fixed physical sparse prefix, x its indicated exceptional prime, and consider N=(H/x)x^b r²s with distinct fresh odd primes r<s. The prior reviewed bound excludes b≥2 for actual E=630 and 942. For b=1 set n=floor(2H/(2H−σ(H)))=100088415977033525, U=100088415978312721 and P=σ(H)/6. Since n is composite, every physical r is at least n+1; saturation gives r<2U−1. The earlier congruence gives L=r²s=C_E+kP, k≥0, with C_E as in the preceding note.

Near arm: r=n+1,...,n+20000. For each integer r, not only primes, perform Euclidean division in

    s=[σ(H)(r²+r+1)−E]/[(2H−σ(H))r²−σ(H)(r+1)].

The denominator is verified positive at every position. Both E values give zero integral quotients in all 20,000 positions.

Far arm: r≥n+20001. The fractional threshold is below 3/5, so r−T_1>20000. The joint bound from the earlier note gives 20000L<8U⁴, hence k≤16399 for both E. For each of these 16,400 k values put L=C_E+kP and J=(2HL+E)/σ(H), an integer. Since L>16U³+4U², the function

    r²+r+1+L/r+L/r²−(J−L)

is strictly decreasing on 0<r<2U. Its sign is the sign of the exact quartic

    r⁴+r³+[1−(J−L)]r²+Lr+L.

Test the two far endpoints and, if they bracket zero, use integer bisection. For each E, 14,350 k values are ruled out by the lower endpoint; 2,050 are bisected and produce no integer quartic root. The upper endpoint rules out none. Thus there are no far-arm integer roots to pass on to primality or literal-equality checks.

Combining these counts with the previously reviewed b≥2 elimination excludes E=630 and E=942 for exactly this sparse-prefix family at every b≥1 and every pair of distinct fresh odd primes r<s. The b=1 checks include all integer r in the allowed interval; the prime assumption is used to omit the composite lower boundary n. No independently claimed exclusion applies to varying H, a square on the larger terminal, additional exterior factors, or odd weird numbers generally.
