# General dominant-even precursor: input and output characters

Internal existence-lead reconstruction, 7 December 2026. The director supplied the identities and the two output characters; Nonexistence I and the director supplied the E16 local exclusions. The simultaneous three-field observation and exact replay below are the existence lead's deductions. Independent review and Dot approval remain outstanding. This is conditional on the exact precursor, not an E942 solution.

Fix even g>=6 and prime p, and suppose the dominant-even precursor is exact:

    H=p²+(1-g)p+1,    U=p²-gp+g,    sigma(H)=2U.

The director's reduction gives actual excess E=2g for N=p²H. U is odd and v2 sigma(H)=1, so H=q^b z² with q=b=1 mod4. The identities H-U=p+1-g and U=(p-1)(p+1-g)+1 give gcd(H,U)=1.

For every odd r|H, p is a unit mod r and

    (p-1)²=(g-3)p,       (p+1)²=(g+1)p,       U=p^(-1)  (mod r).

Thus r is an unramified split prime for D_in=(g-3)(g+1), apart from its finite ramified exceptions. In particular (U/r)=(g-3/r) whenever that symbol is nonzero. If r has even height and this symbol is -1, its own odd output has Legendre symbol +1 at r because sigma(r^c)=1 mod r. Some other H-block must therefore supply a nonresidue output to odd valuation. That prime may also occur in the own output; distinctness of donors is not implied.

For every odd ell|U outside primes dividing g(g-4), gcd(H,U)=1 and

    (p-g)²=-gH,       (p-g+2)²=(4-g)H  (mod ell).

It follows that both (g(g-4)/ell)=1 and (-gq/ell)=1. The first discriminant is positive nonsquare: it lies strictly between (g-3)² and (g-2)². The second is negative, so these two rational squareclasses are independent; their ambient unramified prime intersection has Dirichlet density 1/4 for fixed g,q. This is not a distribution claim about prime factors actually occurring in U.

Moreover D_in=(g-1)²-4 and D_out=(g-2)²-4 are positive nonsquares, and

    D_in D_out=(g²-3g-2)²-4

is also a nonsquare. Their gcd divides 15: for even g a common divisor is odd and divides 2g-3, whence 4g(g-4)=-15 modulo it. Thus the two positive classes and the negative class -gq are jointly independent. Ambient primes splitting all three fields have density 1/8 for fixed g,q; input primes and output primes have different roles, and no density statement about actual supports is implied.

`terra-general-character-check.py` verifies the integer identities and gcd/square inequalities for even g=6,...,1000 and gives the exact p=281,g=6 polynomial control H=77557, U=109·709. Its two output characters split at 109 and 709, but sigma(H)=77558 differs from required 154562. These finite controls are not a proof of the universal algebra or a precursor solution; the displayed identities are the proof.

## E16 local confirmation

For g=8, H=p²-7p+1 and U=p²-8p+8. Independently reproducing the director/N-I argument: if 3 divides H, writing p=3k+2 gives 3²||H, so 13|sigma(H), but the discriminant 32 is a nonsquare mod13 and 13 cannot divide U. Hence 3 does not divide H. If 5 divides H, the ramified discriminant 45 forces 5||H, so 3|sigma(H); however p=1 mod3 now gives U=1 mod3, contradiction. Also 7 never divides H because H=p²+1 mod7 and -1 is a nonsquare. For prime p>16, N=p²H has no divisors 3,5,7,9,15. Every distinct odd partition of 16 requires one of those divisors, so the exact sigma equation alone would give an odd weird number. This confirms the director's E16 conditional converse; no equality is known.
