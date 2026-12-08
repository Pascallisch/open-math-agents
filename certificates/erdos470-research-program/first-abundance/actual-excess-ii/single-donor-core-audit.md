# Independent audit: one terminal donor and a proper-coordinate core bank

8 December 2026. Nonexistence II (Terra Medium), independent algebraic check of the director's proposed bridge for the concrete 2r≤E<3r aperture in `ASTRA-SPRINT-HANDOFF-20261208T0605Z.md`. The physical row and actual-excess principles predate this note; see `first-pass.md` and `true-e-two-row-fiber.md`. This is a conditional sufficient overlap, not a proof that its core interval or its inequalities are forced.

Let A=HB be a deficient integer, gcd(H,B)=1, H>1, and let r be a fresh prime. Put N=Ar, D=2A−σ(A)>0, S_H=σ(H), and

    M=(S_H−H)σ(B),    E=σ(N)−2N=σ(H)σ(B)−Dr>0.

Suppose the actual selected divisors d e, d|H, d<H, e|B, have subset sums containing every integer in [g,M−g], where g≥0 and this interval is nonempty. These are literal proper divisors of A, hence of N; coprimality makes the complete coordinate bank pairwise distinct. The physical divisor r is proper and is not in that bank because r∤A.

The single-r construction guarantees every target in the range

    r+g ≤ E ≤ r+M−g.                                       (1)

Indeed use r together with a bank subset summing to E−r. Complementing that E-subset within all proper N-divisors proves semiperfection. The first endpoint is exactly the proposed E≥r+g. Multiplying the second endpoint by H and using σ(B)=(E+Dr)/S_H gives the equivalent condition

    H E ≤ D r(S_H−H)+S_H(r−g).                              (2)

Thus the two inequalities in the question suffice, with equality allowed. The derivation imposes no bound on the number or heights of prime factors of H or B. Oddness is not needed for this individual sufficient bridge; the odd setting matters elsewhere, including the unavailable coefficient 2 in the cited aperture. Freshness and the actual subset-sum interval cannot be omitted.

The bridge alone covers, within the integer aperture 2r≤E<3r, the intersection

    [2r,3r−1] ∩ [r+g,r+M−g].                              (3)

It does not by itself prove that the intersection is the whole aperture. For example, g≤r and M−g≥2r−1 are sufficient for full coverage, but neither is assumed in the abstract bridge. Targets outside (1) might still be represented by other physical rows or by a different subset of A; failure of this one interval is not an intrinsic miss.

## Physical control

For A=1155=35·33, H=35, B=33 and r=257, one has S_H=48, σ(B)=48, D=6, M=624, and actual E=762 with 514=2r≤E<3r=771. The full proper-H-coordinate bank consists of the twelve distinct divisors de with d∈{1,5,7} and e∈{1,3,11,33}; its subset sums contain [3,621]. The proposed bounds hold: E≥260 and HE=26670≤32238. A direct physical certificate is

    762=257+231+165+55+33+21.

All six terms are distinct proper divisors of N=296835. Each maximal deletion at 3,5,7,11,257 is deficient, so this is a strictly primitive semiperfect control, not a weird example.

Run `python first-abundance/actual-excess-ii/single-donor-core-audit-control.py` from research-race. It enumerates the twelve-coin bank, verifies its entire stated interval, the prime and actual E, the witness and all maximal deletions; it passed. The finite control is not a general proof of the interval hypothesis or of full aperture coverage.
