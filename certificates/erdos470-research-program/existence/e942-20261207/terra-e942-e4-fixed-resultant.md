# Fixed-integer resultant packet for the e=4 singleton completion

Internal existence-lead derivation, 2026-12-07. It builds on the director's two-block identity and prior bound. No long traversal, complete factorization, E942 witness, or Dot approval is claimed.

For either certified physical seed H, set A=104 sigma(H), B=105H, d=B−A, y=floor(A/d)+2, g=dy−B>0. In the direct completion by distinct fresh primes r,s with r at height four, define

    x=d r⁴−A(r³+r²+r+1),
    K=B(A−157), T=157d, W=K+Tr.

The director's identity gives x|W, x>g r³>0, r>=y and (r−1)x=(dr−B)r⁴+A. For both physical seeds gcd(K,d)=1. Therefore gcd(x,d)=1. Define the fixed integer

    L=K⁴+157A(K−T)(K²+T²).

This is the reduced resultant. Indeed replacing Tr by −K modulo W in T⁴x gives the exact divisibility W | T⁴x−dL. If x|W, this implies x|dL; gcd(x,d)=1 then forces x|L. The replay also verifies gcd(L,157ABd)=1 for both seeds.

The exact inequality x<=W and x>g r³ bounds r by the largest integer R with gR³<=K+TR. Hence every completion must have a divisor x of L in the explicit interval

    g y³ < x <= K+TR,

followed by an integer solution of the strictly increasing quartic x=d r⁴−A(r³+r²+r+1) in y<=r<=R, prime r, the true terminal divisibility and a distinct fresh prime s, plus the full output/gcd tests. The quartic is strictly increasing there since its normalized defect and r⁴ are both positive and increasing.

For the trap, L has 421 digits, R=59726406922559802838774, and trial division by every prime through 100000 finds only 1187; removing it once leaves a 418-digit cofactor. The admissible x interval has a lower bound with 81 digits and upper bound with 106 digits. For the square seed, L has 653 digits, R=39264632242840641641517725174656502231, and no prime through 100000 divides L; its x bounds have 142 and 164 digits. Full integers and endpoints are in the replay output. These trial factors do not establish primality or exclude any remaining divisor.

This is a finite, disjoint factor-divisor packet complementary to the external first-base traversal. The fixed integers are hundreds of digits and the parameter ranges remain enormous; the elementary checks above do not make either branch a cheap complete finite test. A complete factorization or an independently certified divisor interval would still be needed for a divisor-based closure.
