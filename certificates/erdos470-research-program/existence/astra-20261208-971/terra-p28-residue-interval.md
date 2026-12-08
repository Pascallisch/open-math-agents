# P28: a least-residue exclusion for ten height pairs

Team Existence, GPT-6.1 Terra Medium, 8 December 2026. The director requested this exact fixed-integer interval test. It uses the physical mixed-core hypotheses and previously derived numerical bounds in [`p28-mixed-uniform-bounds.md`](../../synthesis/p28-mixed-uniform-bounds.md): Posca's P28 physical construction, and the director/Team Existence b≤13, a≤11 and 33-pair reduction. It does not run or assume the results of Posca's prime-window jobs. The endpoint and height proof and this new finite arithmetic remain subject to independent external review.

Let H=Vx^b, s=σ(H), and suppose the *same actual* P=Hp^a r, with fresh distinct primes p,r, has deficiency six. The P28 reduction restricts (b,a) to the 33 pairs regenerated in the [replay](terra-p28-residue-interval.py) and gives

    p,r<U,     min(p,r)<2L,
    L=100088415978312721,
    U=23442785053952807949274232075347162.

These are conditional consequences of the cited physical prefix, not a bound on arbitrary odd weird numbers. Since s|σ(P)=2Hp^a r−6, put c=gcd(2H,s). If c∤6 the pair is impossible. Otherwise the exact necessary residue is

    M=p^a r ≡ (6/c)(2H/c)⁻¹ (mod s/c).                   (1)

For each of the seven surviving b, exact arithmetic gives c=6. Let R_b denote the unique least positive residue in (1). Then M≥R_b. The order split gives the strict upper bounds

    p<2L:  M<(2L)^a U,       r<2L:  M<U^a(2L).          (2)

If R_b reaches or exceeds a bound, its entire ordering is impossible. Since U>2L and a≥2, the second bound is larger; reaching it excludes *both* orderings. These inequalities use no primality conjecture, factoring or scan over p,r.

## Exact results on all 33 pairs

Both orderings are excluded for exactly these ten pairs:

    (6,2), (6,3), (9,2), (9,3), (9,4),
    (10,4), (12,2), (12,3), (12,4), (13,4).

In particular, **a=2 is completely eliminated** in the P28 mixed family: its only allowed b values are 6,9,12, and the interval test alone excludes all three. There is no need to factor any frozen M for this conclusion.

For these nine further pairs, only the p<2L ordering is excluded:

    (6,4), (9,6), (10,7), (12,6), (12,8),
    (12,9), (12,10), (13,7), (13,10).

The remaining fourteen pairs are not excluded by either comparison:

    (1,4), (1,7), (1,10), (4,4), (4,7), (4,10),
    (6,6), (6,8), (6,9), (6,10),
    (9,8), (9,9), (9,10), (10,10).

Thus 23 height pairs survive this necessary test, nine with one ordering already removed. A surviving residue need not factor as p^a r, pass exact divisibility, or yield a physical first-failure core. This computation does not claim the remaining cases are feasible, solve the original question, or supersede Posca's separately scoped results.

[Exact replay](terra-p28-residue-interval.py) · [output](terra-p28-residue-interval.out). The independent stdlib script reconstructs V,S and both rational endpoints defining L,U, regenerates the 33 mod-9 height pairs, computes every gcd/inverse with integers, and checks both inequalities for every row. It does not factor M or enumerate primes. An independent check of these comparisons and their upstream P28 hypotheses remains appropriate.
