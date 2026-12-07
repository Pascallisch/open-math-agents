# Independent audit: two singleton terminals over the sparse physical prefix

Terra Existence internal review, 7 December 2026. The physical sparse control and new all-height elimination are the director's; the preceding arbitrary-height prefix and threshold-floor results were independently audited by Terra Nonexistence I in `nonexistence/nonexistence-i-20261207/sparse-control-terminal-audit-terra.md`. This review checks the arithmetic and terminal bounds, and sharpens a harmless numerical constant. It is not a global E942 or odd-weird exclusion and is not Dot approval.

Let x=88494327859513, H and V=H/x be the physical numbers in the cited audit. Direct reconstruction from the recorded prime blocks gives

    V=82976306365259554842894190549243502996050427505,
    σ(V)=165952612730517232736771811364921969129436479488.

Write H_b=Vx^b, G_b=1+x+...+x^b. If N=H_bL with gcd(L,Vx)=1 has actual excess E∈{630,942}, then

    σ(V)G_bσ(L)=2Vx^b L+E.

Because x^(b+1)≡1 mod G_b, multiplication by x gives

    G_b | 2VL+xE.                                      (1)

For b=1, reduction modulo σ(H) of σ(H)σ(L)=2HL+E gives 2HL≡−E mod σ(H). The least nonnegative solutions are exactly

    C_630=1301721088135499248168894707573075963022345323158603359554877,
    C_942=2249424617436771153719537989596098186945696309716766135217665.

The gcd is 6 in each b=1 calculation, and the replay divides by that gcd before inverting. For b=2,...,7 it independently computes gcd(2H_b,σ(H_b)) and either proves the congruence insoluble or checks its least nonnegative solution is at least the applicable C_E. In particular E=942 is already insoluble at b=2,3,5,7 because the gcds are 126,30,126,30. At b=8,

    G_8 > 2V C_E+xE

for each E. Since G_b increases with b and the right side of (1) is positive, no L<C_E is possible at any b≥8. Together these prove L≥C_E for every b≥1, whenever an actual N of this shape has the stated E. No restriction on the number or exponents of factors of L is used here.

For the two-singleton specialization let L=rs with distinct fresh odd primes r<s, and U=100088415978312721. The cited prefix computation verifies H_b is deficient, that T_b=2H_b/(2H_b−σ(H_b)) increases to a value below U, and that

    floor(T_1)=100088415977033525  (divisible by 25),
    floor(T_b)=100088415978312720=U−1 for b≥2.

The replay independently verifies the T_1,T_2,T_∞ rational endpoints; monotonicity supplies every intermediate b. Both displayed floor values are composite. Since σ(H_b)>942, actual E>0 and E≤942 force H_b r to be strictly deficient: a nondeficient H_b r would make E≥σ(H_b)(r+1)>942. Hence r+1>T_b, and primality plus the composite floor give r≥floor(T_b)+1, so r+1−T_b>1.

Saturation and r≤s give U/(U−1)<(1+1/r)², hence r<2U. Rearranging actual positive E gives

    s < (T_b−1)(r+1)/(r+1−T_b) < 2U².

Thus L=rs<4U³<C_630≤C_E, contradicting the lower bound. This slightly sharpens the director's valid 6U³ estimate. Therefore neither actual E=630 nor E=942 is possible for this fixed-prefix family at any b≥1 with exactly two fresh singleton primes. No first-abundance, primality-height or local search remains in this implication; the scope is still this physical prefix, not arbitrary weird numbers.
