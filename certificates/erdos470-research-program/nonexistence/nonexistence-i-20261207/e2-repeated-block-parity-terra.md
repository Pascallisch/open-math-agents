# E2 repeated-block dominance and cofactor parity

7 December 2026. Independent elementary reconstruction of the repeated-block lane, retaining the same actual E=2 and arbitrary rank. The earlier director's even-block theorem is `actual-excess-directive/angular/order/dominant-small-even.md`; the square-cofactor dominant curves and height restrictions have substantial prior coverage in `literature/dominant-height.md` and `literature/fixed-exponent-height.md`. No global novelty claim is made. Independent review pending.

Let N be any odd integer with σ(N)=2N+2. It is strictly primitive abundant: the parity-free deletion proof is recorded in `imprimitive-cubic-e2-audit-terra.md`. For every r^a exactly dividing N with a≥2, write H=N/r^a and F=σ(r^a). There is a positive integer m such that

    σ(H)=m r^a−2r+2,       2H=mF−2r.                    (1)

Indeed F(1−r)=1−r^(a+1), so F is the inverse of 1−r modulo r^a; the actual equation gives σ(H)≡2−2r mod r^a. Positivity and r^a≥r²>2r−2 force m≥1. Substitution gives 2Hr^a+2=(m r^a−2r+2)F=m r^a F−2(r^(a+1)−1), proving (1).

If H is nonsquare then σ(H) is even, hence m is even and H≥F−r>r^a. This establishes strict nondominance for every repeated block with nonsquare cofactor, including all even-height blocks (N is nonsquare because σ(N) is even).

If H≤r^a, (1) similarly forces m=1, since m≥2 would give H≥F−r>r^a. Consequently a is odd, H is square, and

    H=F/2−r,       σ(H)=r^a−2r+2,       (2/r)=1.         (2)

The character condition follows because H≡1/2 mod r is a nonzero square. Thus r≡1 or 7 mod8. These are necessary equations, not an existence result; further restrictions and hyperelliptic curves for this square-cofactor branch are developed in the prior files above.

Hence an E2 input has one of three disjoint positional types: a dominant odd singleton (the earlier odd almost-perfect branch), a dominant repeated odd block with square cofactor and (2), or every full block below √N. At most one full block dominates, since full blocks are coprime and >1. The final all-small case remains unrestricted by this dichotomy. The equations alone do not produce a deficiency-one group, an interval of divisor sums, or a contradiction.
