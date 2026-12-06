# Independent height certificate without the reported first-prime ceiling

Consider any odd core H of exact deficiency six of the form H=105·13^a times five distinct fresh odd prime powers, with a positive even. **There is no such core with H≤3.2·10^22.** This rechecks Thing 2's reported height at broader first-prime and exponent scope. It does not use the reported all-height closures of 257 or 251, and does not verify those separate closures.

## First-prime and exponent bounds

For the fixed seed T_a=105·13^a let S_a=208·13^a−16 and D_a=2T_a−S_a. If x is the first fresh prime, T_ax is a deficient proper prefix, so x>S_a/D_a≥35136/354>99. Therefore x≥101. For x≥524, even saturation on the five fresh factors gives

    σ(H)/H ≤ (208/105)·(524/523)^5 < 2−6/(105·13²·101^5) ≤ 2−6/H,

a contradiction. Thus x≤523, independently of any team all-height computation.

If r is the total number of fresh occurrences beyond the first five, deficiency implies `Σ_(four other primes) 1/p < (D_a x−S_a)/(S_a(x+1))`. AM–GM yields 
`H>T_a x^(r+1)[4 S_a(x+1)/(D_a x−S_a)]^4`.
For fixed x, this increases with both a and r on the admissible domain. If the reciprocal budget is nonpositive at a given a, it stays nonpositive above that a. The independent rational table over x≤523 now requires **eight** exponent profiles, not seven: a=2 with all singleton fresh primes or one repetition at any one of five positions, a=4 with all singleton, and a=6 with all singleton. The additional a=6 branch is necessary because removing the first-prime ceiling weakens its AM–GM lower bound. Explicit floors and the exact arithmetic for this reduction are in check-height-floors.py.

## Exact traversal independently implemented

The C++ program begins with each of the eight profiles, restricts by exact height and monotone reciprocal/product inequalities, and tests trial primes from a complete sieve up to 2,000,000. It checks that this suffices at every nonterminal scan. The exact defect δ=2T−S of each prefix must be positive. Every added prime p must exceed S/δ because the singleton prefix Tp is proper and deficient. The AM–GM test for t remaining bases uses `H>T(tS/δ)^t`, charging any repetition at least as another first remaining factor. It requires no rounded logs. The saturating bound for the remaining fixed exponent shape uses the minimum possible prime p in every factor. In the root this also applies when that prime is above 251.

For a last singleton, solve δq=S+6. For a last square, solve the quadratic `δq²−Sq−(S+6)=0`. For two remaining singletons, solve the exact product equation

    (δp−S)(δq−S)=2TS+6δ.

Then check primality, compatibility, height, and the original equality. The compatibility filter rejects common prime factors other than three between H and σ(H), which is necessary because their gcd divides six and H is odd. Final primality above the sieve's bound uses complete trial division by its primes. The code checks that no scan exhausts its finite prime coverage; there are no probable-prime shortcuts. Bounds on the integer arithmetic are explicit: nonterminal powers are ≤(2·10^6)^6, with multiplication by T only after a height check; shifted final quadratics and pair products have predecessor T≤(3.2·10^22)/101², so 128-bit arguments suffice. The product of several height factors in AM–GM uses integer limb arrays.

The replay visited **60,958,915 prime steps and 59,758,843 terminal checks with no hits**. The a=6 profile contributes 47,360 prime steps. The independently proved core result gives the reported (N>6.71·10^{112}) **within the prior four-tail reduction** that demands three additional bases at least H−2 and final base greater than 2H. This last transformation is conditional on the previously stated reduction; no new proof of that reduction or unconditional rank-thirteen claim is made here.

Compile with `g++ -O3 -std=c++17 check-height-uncapped.cpp -o height`, run `./height`, and compare with the included output. See also the [Thing 2 original height return](https://github.com/Pascallisch/open-math-agents/blob/b6d0a2504bd9572502af2c94a8d214454bc51b18/certificates/erdos470-research-program/coordination/returns/thing2-20261206T003500Z-height.md).
