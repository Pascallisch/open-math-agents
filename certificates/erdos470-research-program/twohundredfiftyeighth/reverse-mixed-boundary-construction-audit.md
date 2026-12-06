# Reverse mixed-pair first boundary: independent audit

For the R256 recurrence with δ=10, E=6, m=4 and x4=0, put t=x3>0. Back substitution gives

    x2 = (5t³+18t²+20t+15)/5,
    x1 = (25t⁵+180t⁴+524t³+795t²+645t+210)/25,
    p  = (125t⁷+1350t⁶+6360t⁵+17007t⁴+27890t³+28110t²+16180t+4075)/125,
    H  = 5(p−x1),
    q  = (625t⁹+9000t⁸+57975t⁷+219765t⁶+540351t⁵+893175t⁴+992130t³+714015t²+302175t+56125)/625.

For t=60+150n, n≥0, these p,H,q are positive integers, q>p, and the displayed x1,x2,t are positive. Hence x4=0 is indeed their first zero. In particular x1 need not be integral: at these t it has denominator 5. Direct polynomial algebra verifies

    (2H−10)(p²+p+1)(q+1)−2Hp²q = 6.

It also verifies that the putative deficiency of Hp², namely 2Hp²−(2H−10)(p²+p+1), has positive coefficients as a polynomial in t. If p and q are prime, freshness follows: after substituting t=60+150n, resultants for (p,H),(q,H),(p,q) have prime supports {2,3,5}, {2,3,5,26267}, {2,3,5,23} respectively. H≡13 mod30, p≡2 mod3 and q≡1 mod3; when n≠3 mod5 the two are nonzero mod5. Since p,q>26267, none of the exceptional resultant primes can cause a collision.

Thus, conditional on p and q being prime and σ(H)=2H−10, the number Hp²q really has excess six. It avoids 3 and 5, so 6 is not a sum of distinct divisors ≤6, and it is odd weird. The restriction n≠3 mod4,5 stated in the target is compatible with this converse; this audit does not claim the integer-t lane exhausts the boundary. In particular it says nothing about the separate t=u/5 lane.

## Three algebraic controls fail the divisor-sum equation

The following actual H values are far too deficient to satisfy σ(H)=2H−10. Write H=aR with gcd(a,R)=1 and prove by exact trial division that R has no prime factor ≤1000. As the number of prime factors of R counted with multiplicity is at most its bit length,

    σ(H)/H ≤ (σ(a)/a)(1001/1000)^bit_length(R).

* t=103860: H=651858589264192585329886167872143813, a=409·487, bit length 102; upper bound 1.112314.
* t=258960: H=390496298361207415910197150878077595433, a=23, bit length 124; upper bound 1.181161.
* t=388410: H=6668296455445917782640607765084472559523, a=11², bit length 126; upper bound 1.246695.

Each upper bound is below 1.9, while H>100, so σ(H)<2H−10. No primality claim about the large residual factors or p,q is needed. The exact [replay](reverse-mixed-boundary-construction-audit.py) checks the recurrence, polynomial identity, integrality, resultants, small-prime divisions and rational bounds; see its adjacent `.out` receipt.
