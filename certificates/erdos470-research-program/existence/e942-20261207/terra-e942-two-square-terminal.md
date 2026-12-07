# Exact square-terminal reduction on the rank-14 prefix

Internal existence-lead derivation, 2026-12-07; no E942 witness, Dot approval, rank sweep or all-base exclusion is claimed. The input is the genuine rank-14 three-square prefix H and its complete sigma(H) from terra-e942-three-square-controls.md. The prior two-singleton and one-prime-power closures do not cover the shape H r² s² with distinct fresh r,s.

After adjoining a genuine fresh square r² let

    A_r=104 sigma(H)(r²+r+1),
    x=105H r²−A_r.

Any actual E942 completion by s² must have x>0 and

    x s²−A_r(s+1)=−157.

The condition x>0 follows because A_r(s+1)>157. Reducing modulo s+1 gives h=(x+157)/(s+1), a positive integer, and exact division gives

    A_r=x(s−1)+h.

Since s>942 and x>=1, h<x. Thus h is the least nonnegative remainder A_r mod x and the terminal base is uniquely forced:

    h=A_r mod x >0,   s=floor(A_r/x)+1,
    h(s+1)=x+157.

These three conditions are necessary and sufficient for the displayed integer equation; one must still prove r,s distinct fresh primes and check both full-output gcd filters. The weaker condition h | (x+157) alone is not sufficient: the quotient must equal floor(A_r/x)+2. For an admissible terminal square, s=2 mod 3 and s is odd, so the forced floor is 4 mod 6. This is a targeted construction/rejection rule and does not guarantee an allowed prime.

For any terminal exponent e>=1, the same reduction modulo s+1 gives the necessary conditions s+1 | x+157 when e is even, and s+1 | x+A_r−157 when e is odd. These statements use the actual geometric sums; they make no unique-base claim for e>2.

The replay tests the physical r=359683477262891. Pocklington witness 2, using trial-proven prime factors 72643 and 251467 of r−1 with product above sqrt(r), proves r prime. The actual H r² prefix has x>0 and passes both gcd filters. Its forced s=2650860780120546885579639000 is even, and the exact h(s+1)=x+157 test fails. Thus this specific physical square prefix cannot be completed by one square; there is no claim about other r.

As a positive algebraic control, a deliberately planted different equation uses A=609, B=830, r=5, s=11. The true sums sigma(5²)=31, sigma(11²)=133 obey 609·31·133=830·5²·11²+157, and x=1871, h=169 satisfy the forced-base identity. Its coefficients and bases are not E942, so it is a test of the formula, not a solution of the requested equation.
