# Repeated prime-power rows: audit and priority

Let P(W) denote all subset sums of proper divisors of W, Y(W) all subset sums of its divisors, Δ(P(W)) their maximum successive spacing, with Δ({0})=0, S=σ(W) and D=2W−S. For any W≥1, r≥2 coprime to W, and b≥1,

    Δ(P(Wr^b)) ≤ r^(b−1) max{Δ(P(W)), 0, D, rΔ(P(W))−S}.

The exact disjoint-coin identity is

    P(Wr^b) = Σ_{j=0}^{b−1} r^j Y(W) + r^b P(W).

Since Y(W)=P(W)+{0,W}, its gap is at most max{Δ(P(W)),0,W−s(W)}=max{Δ(P(W)),0,D}. For finite endpoint-normalized sets A,B, their Minkowski sum has max gap at most max{Δ(A),0,Δ(B)−span(A)}: the A-translates have overlapping containing spans or else the gap between spans is at most Δ(B)−span(A). Apply this to the lower rows and then the top row. The sharper immediate bound has top-row term

    max{0, r^b Δ(P(W))−S(1+r+⋯+r^(b−1))};

bounding the parenthesized geometric sum below by r^(b−1) gives the displayed formula. Direct bitset replay `python -BI repeated-row-gap-audit.py` checks 539 small coprime cases; it is a control, not the proof.

A restored center alone does not force preservation on raising an exponent: H=15 has [3,6] in P(H), while P(45) misses 7. One sufficient repeated-step criterion is: H=Wv^a, gcd(W,v)=1, a≥1, P(H) contains [g,s(H)−g], and

    v^(a+1) Δ(P(W)) ≤ s(H)−2g+1,
    H ≤ s(H)+v^(a+1)s(W)−2g+1.

The new proper divisors of Hv are the coin H and the top row v^(a+1) times the proper divisors of W. Add the row first using the first overlap inequality, then H using the second. The attained center becomes [g,s(Hv)−g]. These conditions are sufficient, not claimed necessary or automatic from any initial pair restoration.

## Antecedents and exact scope

The closest project antecedent is `../nonexistence/core-pair-repair.md`, section “Two fresh primes can repair a failed single-block step”: under its specific near-perfect core, fringe, and prime inequalities it first repairs the pair and then explicitly raises either exponent arbitrarily, proving Δ(Wp^i)≤p^i by the same overlapping-span argument. It is therefore not limited to singleton-pair restoration. The displayed general bound keeps Δ, D and σ(W) explicit and has broader local hypotheses; the old theorem gives stronger final center persistence in its special setting. `../nonexistence/exact-gap-fold.md` and `../nonexistence/sparse-tail-first-abundance.md` also fold arbitrary repeated prime powers under separate overlap assumptions.

The historical practical-number criterion is a close zero-gap divisor-row analogue: B. M. Stewart, [*Sums of distinct divisors*](https://doi.org/10.2307/2372651), American Journal of Mathematics 76 (1954), 779–785, with independent characterization by Sierpiński. That practical-number result is not a citation for this precise positive-gap proper-divisor inequality. No claim of external novelty is supported by this audit.
