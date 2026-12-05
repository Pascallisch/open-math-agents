# The unresolved single-block escape: a quadratic prime window

In the [single-block continued-fraction theorem](single-block-cf.md), suppose the arbitrary-p large-q branch actually survives. Then a≥2, p≡3 mod 4, N=y p^a q^b is odd strictly primitive abundant, and for some odd g|E,

    y=g(p−1)/2 is a square,     σ(y)=g(p−2).                           (1)

No actual such input is exhibited. The following restrictions hold at **any positive excess** and every rank.

Let H=yp^a. Direct calculation from (1) gives

    2H−σ(H)=g(p^a+p−2)/(p−1)>0.                                        (2)

The continued-fraction escape hypothesis is q≥2αv², where v=(p−1)/2 and α=2p^a/σ(p^a). Abundance and I(q^b)<q/(q−1) give q<2H/(2H−σ(H)). Thus

    (p−1)³p^a/(p^(a+1)−1) ≤ q
        < (p−1)²p^a/(p^a+p−2).                                        (3)

The left side is strictly greater than (p−1)³/p=p²−3p+3−1/p, while the right is strictly less than (p−1)². Therefore every such terminal prime lies in the short, rank-independent window

    p²−3p+3 ≤ q ≤ p²−2p.                                              (4)

It is above p for every possible p≥7 and contains at most (p−1)/2 odd integers, whereas q is of size about p². This is an anti-concentration statement, not a global bound on p or on the rank of y.

## A complete exact-square terminal classification

When a=2 the bounds in (3) become

    L=p²−3p+3−3/(p²+p+1),
    U=p²−3p+6−12/(p+2),          L≤q<U.

The only odd integers in this interval are p²−3p+3 and, when the upper bound permits it, p²−3p+5. The latter is divisible by 3 for every prime p≥7, so

    q=p²−3p+3,     b=1,     E=2g(p−4).                                 (5)

To see b=1, (2) gives deficiency g(p+2) for H=yp², and direct expansion gives excess 2g(p−4)>0 for Hq. A strictly primitive input cannot then contain q to a higher exponent. Conversely (5) is a necessary classification; primality of p and q, the exact divisor-sum condition in (1), coprimality and primitivity still need to be checked. For each fixed E the branch is effective and finite: enumerate odd g|E, set p=4+E/(2g) when integral, then y=g(p−1)/2 and q=p²−3p+3 are determined.

In particular (5) requires v₂(E)=1. It excludes the entire a=2 escape when 4|E. If E is a power of two, the only remaining possibility would be E=2, g=1 and p=5, contrary to p≡3 mod 4; so **all power-of-two excesses exclude a=2 in this escape**. E=6 is also excluded: g=1 gives p=7 and nonsquare y=3, while g=3 gives p=5 of the wrong class. These exclusions make no claim about branches outside the large-q escape.

## Further structure at power-of-two excess

If E=2^k, unitary cancellation gives g=1. Thus y>1 is an odd almost-perfect square, σ(y)=2y−1, and p=2y+1 is prime. Since an odd square not divisible by 3 is 1 mod 3, such a prime p>3 forces 3|y. Consequently p≡19 mod48, and 3∤σ(N); in particular σ(p^a)≡a+1 mod3 is nonzero, so a≠2 mod3. This rules out the complete residue class a≡2 mod3, not just a=2.

When k≥2, v₂σ(N)=1. Since p≡3 mod8, its exponent a must be even, and the q exponent b must be odd with q≡1 mod4 and b≡1 mod4. Also q≡1 mod3, since otherwise its odd-exponent sum would be divisible by 3. Hence q≡1 mod12. Reducing σ(N)≡2^k mod3 gives the additional necessary pairs

    k even:  (a mod6,b mod12)=(0,1) or (4,9);
    k odd ≥3: (a mod6,b mod12)=(0,9) or (4,1).

The existence of the almost-perfect square remains open; these conditions do not eliminate exponents in those remaining classes. The 3-adic and 2-adic restrictions supplement, rather than replace, the earlier local almost-perfect block tests.

`python -BI check-single-block-escape-square.py` checks the rational-window identities for 1,232 finite prime/exponent samples, the a=2 terminal arithmetic, and the E=6 edge. The formal y,σ(y) substitutions used there are explicitly labelled and are not actual almost-perfect controls. The proof above is algebraic and unbounded. [Receipt](single-block-escape-square-check.txt)
