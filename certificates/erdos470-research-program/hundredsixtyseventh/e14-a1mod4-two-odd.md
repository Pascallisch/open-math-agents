# The a=1 mod 4 supplier: exact all-height two-block replay

This excludes the following E14 template, independently of any height or rank cutoff on the *exponents*: 

    N=3·5^b·7^c·89^d·97^e·q^a·r^f,

where b,c,d,e are positive even, c>=2, 11 and 13 are absent, q,r are distinct fresh primes, a and f are odd, a=1 mod 4, q=±1 mod 7, and q is the unique 7-supplier. No other fresh bases are allowed in this statement. The exact equation is 2sigma(H)−3H=7 for H=N/3. The established core/output conditions imply b>=2,c>=4,d>=2,e>=4, q=r=1 mod 3, q≠4 mod 5, and r+1 avoids 5,7,89,97. We deliberately omit other necessary restrictions below, enlarging the search.

## The small suppliers

The saturated core index is 302155/202752. Under the listed q congruences, the only fresh prime q<181 is 43 or 127. Both are 1 mod 7. The unique-supplier condition forces 7|(a+1); combined with a=1 mod 4, this gives a=13 mod 28 and a>=13.

The minimum core times 43^13 already has index >3/2, so adding the partner cannot produce residual 7. With q=127, b>=4 likewise overshoots; hence b=2. Saturating 7,89,97 and q with 5 fixed at exponent 2 bounds r<34214400/226279<152. Prime/freshness/output checks and the minimum deficient prefix reduce this to r in {73,103,151}. An exact solution has sigma(N) divisible by 16: sigma(3)=4 and both odd fresh exponents contribute even divisor sums. Thus N=1 mod 8; the four-prime core is a square, so 3qr=1 mod 8, or r=3q=5 mod 8. The three possible r are 1,7,7 mod 8, a contradiction. The earlier direct rational rectangles are retained separately in e14-two-odd-allheight-audit.md.

## Suppliers at least 181

Saturating core and q gives

    r < 3/[3−2·(302155/202752)·(181/180)] < 1034.

The exact primality, fresh-base, output and minimum-prefix tests leave 44 r values. For each r, treat f=1 separately from all odd f>=3. A finite exact disjoint-box cover of 5,7,89,97 and, when needed, r computes an upper bound U<3/2 for every possible deficient prefix A r^f. If a prefix minimum reaches 3/2 it cannot precede an E14 solution, since adjoining q gives residual >7. Otherwise a deficient prefix must lie in one of the recorded upper-deficient leaves. For each such leaf,

    q < 3/(3−2U),

because the q block lies strictly below q/(q−1) while the final index exceeds 3/2. The maximum of all resulting bounds is 47443968/5633<8423. This is a derived bound, not a numerical-search cutoff.

The checker enumerates all 116 primes q in [181,8423] satisfying q=1 mod 3, q=±1 mod 7 and q≠4 mod 5; it additionally discards q=−1 mod 49 in the q=−1 mod 7 class, because that q block alone would supply at least two 7s. For q=1 mod 7 it uses the exact progression a=13 mod 28; for q=−1 mod 7 it uses the overinclusive progression a=1 mod 4 starting at 1. Other local restrictions are not used.

Each bounded (r,q,partner mode) case is split into disjoint exponent boxes: an active exponent is either its current value or at least the next allowed value. An exact saturation below 3/2 closes a box; an exact minimum residual 2sigma(H)−3H>7 closes it by monotonicity; a fully fixed nonmatching vector closes directly. The code asserts rather than silently discards any unclassified box or exact equality. Its exact receipt is

    44 r bases; 88 prefix covers; 108 prefix nodes;
    648 endpoint cases; 2808 terminal nodes;
    0 unresolved boxes; 0 exact equalities.

Replay `python3 e14-a1mod4-two-odd.py` with only Python integer and rational arithmetic and trial-division primality. The earlier director/scout computation covers a=3 mod 4 for the same q=±1 mod 7 and two-odd-block template; this result supplies the complementary a=1 mod 4 lane. Together they do not resolve other supplier orders, other exponent-parity patterns, additional fresh bases, or the general odd weird-number problem.
