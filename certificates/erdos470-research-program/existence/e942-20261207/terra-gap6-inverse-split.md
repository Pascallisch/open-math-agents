# Audit of the direct/inverse split for gap six

Independent existence-lead audit, 2026-12-07. The split is the director's; the two physical seeds and earlier gap-six quartic are in terra-e942-gap6-quartic.md. This note gives exact endpoint and local-projection counts, not an interval traversal, E942 witness, complete exclusion or Dot approval.

For either seed put A=104 sigma(H), B=105H, d=B−A>0, and consider distinct fresh primes t,r,s with s=r+6 and Q=Ht²rs. The prior exact square-boundary certificate gives the necessary t>=y=floor(A/d)+2. Put

    c=ceil(6A/d),  P_c=A(c+1)(c+7),  K_c=B c(c+6).

Split into r<c and r>=c. The product [(r+1)/r][(r+7)/(r+6)] strictly decreases with positive r. The original equality makes the normalized actual product strictly exceed B/A. Hence in the second arm

    P_c(t²+t+1)>K_c t².

For both seeds K_c>P_c, so the left-minus-right is a concave quadratic in t with exactly one positive boundary. Integer bisection verifies the last valid t and its next failing integer; no floating point or scan is involved. The first arm starts at the previously proven exact rmin from positivity of B r(r+6)−A(r+1)(r+7).

For the inverse arm set S_t=A(t²+t+1), d_t=Bt²−S_t>0 and x=r+3. The original equation is exactly

    d_t x²−2 S_t x−(9d_t+S_t−157)=0,
    (d_t x−S_t)²=S_t²+d_t(9d_t+S_t−157).

The expression on the right exceeds S_t², so the only positive x comes from the plus square-root branch. Require the discriminant to be a perfect square, d_t to divide S_t+sqrt(Δ), and x>=c+3; then recover r=x−3. Finally verify primality of t,r,r+6, distinctness and freshness, the full divisor sums/gcds, and the original equation. A square discriminant by itself is not sufficient.

The exact raw bounds and counts are:

    trap:   c=2075246908872828, rmin=691748969624274,
            direct r count 1383497939248554;
            t=345874484812139..518811727218208, inverse count 172937242406070.
    rank14: c=2158100863577048, rmin=719366954525680,
            direct r count 1438733909051368;
            t=359683477262843..539525215894262, inverse count 179841738631420.

Existing necessary r projections leave 24 classes modulo 10920; endpoint arithmetic counts 3040654811535 and 3162052547365 direct slots, respectively. For t, independently projected conditions modulo 2,3,5,7,11,13 give 144 classes modulo 30030 and respectively 829269494057 and 862377967462 inverse slots. These are exact counts of necessary-residue slots before primality, cross-prime correlations and the full equality, not survivors.

The replay computes each small-prime projection by enumerating x modulo ell in the original inverse quadratic; thus it preserves possible cases with d_t=0 mod ell. At ell=11 the admissible unit t classes are {1,3,5,6,8,10} for the trap and {1,2,4,7,9,10} for rank14. At ell=13 they are {1,4,5,8,9,12} and {2,4,6,7,9,11}. Modulo 17 respectively 9 and 7 of the 16 unit t classes survive. These are genuinely restrictive local projections, but none of the first 14 prime projections is empty. No finite wheel fraction is an interval survivor count.
