# Exact two-odd-block exclusion over one raised prefix

Let A=5²·7⁴·89²·97⁴ and S=sigma(A)=62222717238639001. There is no exact E14 solution of the form

    N=3 A q^a r,

where q,r are distinct fresh primes, neither is 11 or 13, q=19 (mod 24), q=6 (mod 7), a is positive odd and 4|(a+1). This fixed-prefix exclusion allows every such exponent a and does not assume which block supplies 7. It does not cover additional fresh bases or other raised core exponents.

The equation is

    2S sigma(q^a)(r+1)−3A q^a r=7.                    (1)

As 5|N but 5∤14, sigma(N) is nonzero mod 5. Since Φ2(q) and Φ4(q) divide sigma(q^a), q cannot be 4 mod 5 or ±2 mod 5; q is not 5, so q=1 mod 5. The three congruences imply q=811 (mod 840), in particular q>=811. Also sigma(N) is nonzero mod 3; since r is a singleton, r=1 mod 3.

Set x=2S sigma(q^a)/q^a. Because sigma(q^a)/q^a<q/(q−1)<=811/810, the denominator 3A−x is positive. From (1),

    r < x/(3A−x)
      < (2S·811)/(3A·810−2S·811)
      = 50462623680536229811/679104194663750564 <75.

Freshness and the 11,13 exclusions leave r in {19,31,37,43,61,67,73}. For each of the first six, 2S(r+1)−3Ar>0. Appending any q^a then makes the left side of (1) larger than 7, so these prefixes cannot work.

For r=73, let d=3Ar−2S(r+1)=9176453347103327>0. A repeated terminal q in an exact solution must be the unique integer in

    2S(r+1)/d < q < 3Ar/d = 2S(r+1)/d+1.

The lower inequality follows because the first-q prefix must be deficient; otherwise the next q factor gives residual at least 2S(r+1)>7. The upper inequality follows by multiplying the exact equation by q−1. The unique candidate is floor(2S(r+1)/d)+1=1004, composite. Hence r=73 is impossible too.

This explains a limitation of CRT-only partner generation: with A,q fixed, (1) is affine in r and determines one rational value; matching any finite collection of local congruences does not force that integer equality. For q=811,a=3, the exact rational is nonintegral and less than 75, whereas the certified local control in e14-two-odd-crt.md chooses a much larger partner and is deficient.

Replay `python3 e14-affine-two-odd-obstruction.py`; all arithmetic and primality checks are exact. No weird-number witness is claimed.
