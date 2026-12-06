# Closing the second early saturation crossing

Retain the established rank-thirteen odd weird multiple-of-1365 case with an all-singleton, nine-prime deficiency-six core H>3·10^32. At this point the 13 block is 13². The exhaustion here is **only for first saturation crossing at the second fresh prime**. With earlier work it leaves one possibility in this scoped family, the first crossing at p=101.

## Independent second-lane coverage

The exact cut is determined by the saturated ratios 104(p+1)/(105p) and 104(p+1)(q+1)/(105pq). When the first is below one, the second prime in a possible completion must satisfy 104(p+1)(q+1)^4>105pq^4, and the second crossing requires 104(p+1)(q+1)>105pq. Equality is impossible for these fresh primes. An independent count regenerates all 551 eligible crossing pairs and their proper actual deficient prefixes.

For a fixed such prefix, of size M₀ and divisor sum S₀, the next prime r must satisfy
$$
S_0(r+1)^3+6\ge2M_0r^3,\qquad (2M_0-S_0)r>S_0 .
$$
The first inequality is an initial interval after division by r³, and the second follows by actual proper deficiency. The independent profile traverses every eligible prime r in this interval, **without using** the narrower quadratic pole filter. It considers 177,305 prime positions. Set M=M₀r, S=S₀(r+1), d=2M−S. The final ordered pair u<v needs
$$
v=\frac{S(u+1)+6}{du-S},\qquad du>S,\qquad v\ge u+2.
$$
The last inequality defines the exact conservative integer upper endpoint using a square root. The product uv decreases over the full feasible u-interval, as is seen by differentiating the right-hand expression multiplied by u. Proper height therefore supplies exact outward bounds on uv.

For the paired product lattice put x=169, w=13x−1, m=M/x and C=8(p+1)(q+1)(r+1), with R=uv and W=(u+1)(v+1). The deficit-six equation is equivalent to
$$
xk+3=CW,\qquad wk+39=mR .
$$
Together with 4|W, the bounds for R, and v<Mu/6 from the rank-thirteen seed, these give 3,267 exact nonempty progressions. This Python rebuild matches every original CRT record and independently rejects the only three state deletions, each using an impossible root mask modulo 11, 73 or 8. Team Existence checked all six eliminated slots literally. The 3,264 surviving states represent 6,206,742,495,991 formal progression slots. Those are *not* search visits.

## Independent exact certificates

For a surviving prefix, gcd(2M,S)=6. With D=d/6, s=S/6 and t=M/3, the exact positive hyperbola is
$$
(Du-s)(Dv-s)=ts+D .
$$
The first factor F=Du−s must be a positive divisor strictly below the square root of the resultant because u<v. Every resultant was factored and every prime independently proven by recursive full n−1 Lucas witnesses. The independent verifier regenerates all smaller divisors, checks both inverse residues and ordered endpoints and rejects any integral pair, even if its entries are composite. No valid ordered pair survives. It certifies all 3,264 states, traversing 18,839 small divisors and 18,860 distinct prime proofs. The coverage verifier has no missing records, timeout placeholders or unchecked virtual-slot claims.

To replay beside the supplied compressed archive:

    gzip -dk early-second-factors-3e32.ndjson.gz
    python -BI verify-second-profile.py
    python -BI verify-second-factors.py

The profile can be rebuilt standalone without the first-lane data. When those larger files are present the program additionally compares every original second-lane affine record. Source paths and exact receipt hashes are provided in R328. [Replay inputs](../threehundredtwentyeighth/verify-second-profile.py) · [Verification result](../threehundredtwentyeighth/verify-second-factors.out) · [Independent source audit](../threehundredtwentyeighth/existence/second-verifier-and-101-sieve-audit.md)

The first crossing at p=101 and other exponent profiles, ranks and supports remain open. Credit Thing 2 for the inherited exponent and late/early separation, Team Existence for independent scope and modular verification, and the director for exact certification of this specific second lane.
