# Mixed-parity E14: exact two-fresh-block covers

These independent finite replays cover

    N=3·5^b·7^c·89^d·97^e·q^a·r^f,
    2 sigma(N/3)−3(N/3)=7,

with b,c,d,e positive even, c>=2, 11 and 13 absent, q,r distinct fresh primes, a odd and f positive even. The core/output arithmetic gives b>=2,c>=4,d>=2,e>=4. The q block is the only odd-exponent block of H=N/3. The already-audited reciprocity theorem gives q=19 mod 24, q mod 7 in {2,4,5,6}, and exactly one of q,r supplies 7 to sigma(N), to valuation one. The scripts cover both cases at unrestricted exponent height; they do not allow a third fresh base or different core parity.

## Odd q supplies 7

The prior factorwise theorem gives q=6 mod 7, a=1 mod 4 and q>=7027. Saturating the four core bases and q gives

    r < 2136803328/13560143 < 158.

The even r block cannot add another factor 7 to sigma, and sigma(r^f) must be nonzero modulo 3,5,89,97. For each prime r<158 the replay finds the smallest even f satisfying these necessary conditions; if the minimum raised prefix is already nondeficient, r is rejected. This yields 16 overinclusive (r,minimum f) pairs. All larger even exponents are kept even if they fail those local tests.

Disjoint exact prefix boxes compute a deficient-prefix upper index U<3/2, which gives q<3/(3−2U). Their maximum is 639360000/60451<10577. The overinclusive terminal enumeration uses q=19 mod 24, q=6 mod 7, q≠4 mod 5, q+1 not divisible by 49, and q>=7027; it does not reuse the factorwise splitting signs. Exactly eight (r,q) cases remain: r=149 with q=7027,7867,8707,9043,9547,9883, and r=157 with q=7027,7867. Their exact boxes yield

    16 r floors; 50 prefix nodes; 8 endpoint cases; 58 terminal nodes;
    0 unresolved boxes; 0 exact equalities.

Replay `python3 e14-mixed-q-supplier.py`.

## Even r supplies 7

The prior reciprocity theorem gives q mod 7 in {2,4,5}. Below 163, q=19 is impossible because 5|q+1, and the minimum core times q=67 already exceeds index 3/2. Thus q>=163, and saturation gives

    r < 49268736/17471 < 2821.

The possible supplier orders are exactly:

* r=1 mod 7: f=6 mod 14, minimum f=6;
* r=2 or 4 mod 7: f=2 mod 6, r=2 mod 3, and r³≠1 mod 49, minimum f=2.

For the second row, order 3 forces 3|(f+1); r=1 mod 3 would make sigma(r^f) divisible by 3. Also r³=1 mod 49 would supply at least two 7s. We do not impose the remaining 5/89/97 or exact 7-adic restrictions on higher f, so the subsequent boxes are overinclusive.

The relaxed prime/order/minimum-prefix tests leave 120 r candidates. The 134 prefix nodes give q<639360000/60451<10577. The global q pool contains 58 primes satisfying only q=19 mod 24, q mod 7 in {2,4,5} and q+1 coprime to the four core primes. In particular, the factorwise splitting test on q+1 is not needed. The exact receipt is

    120 r floors; 134 prefix nodes; 210 endpoint cases; 1046 terminal nodes;
    0 unresolved boxes; 0 exact equalities.

Replay `python3 e14-mixed-r-supplier.py`.

## Box coverage

Each active exponent is split disjointly into its current value or at least the next value permitted by the overinclusive progression. Lower indices use the current powers; upper indices saturate all active axes. A prefix with lower index at least 3/2 cannot precede the target equation; a box with upper index below 3/2 is deficient. At endpoints, a minimum residual 2sigma(H)−3H>7 excludes all larger exponent vectors by monotonicity. Fully fixed vectors are compared directly to 7. The scripts assert on any unclassified box, node-cap overrun or exact equality. Derived q caps, rather than numerical search cutoffs, bound the terminal prime ranges.

All comparisons and primality tests in these replays use exact Python rational/integer arithmetic. These are exclusions for the stated exactly-two-fresh-block mixed-parity template, not a resolution of the general E14 or odd weird-number problem.
