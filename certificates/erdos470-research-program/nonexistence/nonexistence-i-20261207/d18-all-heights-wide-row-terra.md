# Deficiency 18: all-height physical row induction

Terra Nonexistence I, 7 December 2026. Conditional proof, independently checked by the director. This transfers Nonexistence II's `first-abundance/actual-excess-ii/d30-all-heights-wide-row.md` to d=18, using the complementary-unit-row bridges in `singleton-d18-wide-row-terra.md` and `square-singleton-d18-wide-row-terra.md`. The director supplied the d=18 all-height induction target; the near branch uses the director's `actual-excess-directive/angular/order/gap-two-row-ordered-endpoints.md`. No assumed physical prefix is asserted to exist. External referee review remains open.

Let H|P, P odd, σ(P)=S=2P−18, g=954, M=P−18−g, and suppose proper divisors of P represent every integer in [g,M]. Let N=Pq^a r^b be abundant, with distinct fresh odd primes q<r, positive a,b, both N/q and N/r strictly deficient, and actual E=σ(N)−2N≥g. In the wide branch 2r−q>P−18−1907, the singleton derivation gives

    q<P/7,     r<Pq/18<q²/2,     r>q,     S<18q.

Let C=2g+18=1926. The fixed H gives

    M−g>1951C,     M−g>6P/7,     S−g>10P/7.

The 14 distinct H-divisors 1,3,5,7,9,15,21,35,45,63,105,315,317,951 sum to 1892, and each is at most 10 plus the sum of predecessors. With the additional divisor 1951 the 15 coefficients total 3843, each ≤1951. The finite replay below verifies the inputs.

## Base a=1

The companion singleton proof physically covers [g,qS] using the unit, q and r rows; it works for any a,b≥1 because those literal divisors remain proper. Its low bridge uses both complementary unit-row centers and only the first 13 q-coins before adding the unused 951q; it does not assume the false bound M−g+1>10q. Its last broad band has unshifted right endpoint q(S−g)+M. The construction shifts it by either r>Cq or all 15 r-coins with total 3843r>Cq. These shifts are disjoint from the unit and q rows. As S<18q and C>g+18, the final endpoint exceeds S(q+1). Therefore [g,Sσ(q)] is represented. The employed r-row divisors all have q-exponent 0.

## Base a=2

The companion square–singleton proof covers [g,q²S] using unit, q, r, q² and qr rows, all proper for any b≥1. Its low q² lift first expands both complementary A,B bands with the first 13 fresh q²-coins; after these bands overlap, the extra width q(P+18) makes 951q² a legal fresh shift. In particular no W>10q² assertion is used. Its final unshifted band is A+q²[P+g,S−g], and its final shift is either qr>Cq² or 3843qr>Cq². This endpoint exceeds S(q²+q+1) since

    Cq² > gq²+S(q+1),

which follows from S<18q, q≥3 and C>g+24. Thus [g,Sσ(q²)] is represented. All r-exponent-1 rows used have q-exponent at most 1; the full q² row and the preliminary q²-coin construction are alternative representations.

## Induction a≥3

Assume [g,U], U=Sσ(q^(a−1)), is represented by proper divisors using q-exponents at most a−1, r-exponents at most 1, and r-exponent-1 rows with q-exponents at most a−2. These remain proper at height a. The number L=U−g+1 of integers in this interval exceeds 10q^a, since U≥S q^(a−1), S−g>10P/7>10q, and q^(a−1)≥1.

Adjoin the 14 fresh q^a c divisors, with q-exponent a and r-exponent 0, in the coin order. Each shift overlaps, giving [g,U+1892q^a]. Alternatively take full fresh q^a-P rows, producing two connected intervals

    X=[g,U]+q^a[g,M],     Y=[g,U]+q^a[P+g,S−g].

They are continuous as L>q^a, X meets the low-coin interval as 1892>g, and both have W=L+q^a(M−g) integer points. The gap between X and Y is at most Cq^a. All q^a-P divisors are proper because r is absent; the low-coin and full-row constructions are alternatives.

Put R=q^(a−1)r. The 15 R c divisors have valuations (a−1,1), absent from the induction hypothesis and the q^a rows, and are proper since they omit one q. The size bounds imply W>q^a P/2>R, using r<Pq/18. If R>Cq^a, the single R shift overlaps each band, bridges X to Y, and shifts Y by more than gq^a. If R≤Cq^a, the 15 R-coins may all be added with overlaps because W>1951Cq^a≥1951R; their total shift 3843R exceeds Cq^a and gq^a since r>q. Either way the shifted Y reaches at least

    U+q^a(S−g)+gq^a=Sσ(q^a).

This proves [g,Sσ(q^a)] with the claimed row-valuation bookkeeping. Every shift within a representation uses fresh literal divisors. A/B, low-coin, X and Y constructions are alternative representations of overlapping intervals, not additive packets to be combined indiscriminately.

For the same actual N, N/r is deficient, so

    E(N)=r E(N/r)+σ(Pq^a)<Sσ(q^a).

With E≥g, the represented interval contains E; the complement among all proper divisors represents N. Thus every N under these hypotheses is semiperfect, excluding the d=18 two-exterior-base first-failure branch for E≥954 at all positive heights. The near branch is included through the cited theorem. E<954, other d and existence of P are outside the claim.

Run `python nonexistence/nonexistence-i-20261207/check-d18-all-heights-wide-row-terra.py` for finite H, coin and uniform-size checks. This is not a replay of the inherited center, near theorem, or interval proof.
