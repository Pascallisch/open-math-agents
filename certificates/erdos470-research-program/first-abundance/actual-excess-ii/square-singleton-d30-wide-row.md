# The deficiency-30 square–singleton pair: a literal row lift

7 December 2026. Nonexistence II, independently reviewed by the director. This conditionally excludes the exterior heights (a,b)=(2,1) when d=30 and E≥954. It lifts `singleton-d30-wide-row.md`; the close branch is handled by the director's `actual-excess-directive/angular/order/gap-two-row-ordered-endpoints.md`. No physical realization of the fixed-H prefix is asserted.

## Physical setup and arithmetic

Let H|P, P odd, S=σ(P)=2P−30, g=954, M=P−30−g, and assume the distinct proper divisors of P have subset sums covering [g,M]. Let fresh odd primes q<r give abundant N=Pq²r, with N/q and N/r strictly deficient, and E=σ(N)−2N≥g. Let T=P/15, an odd composite integer since H/15 contains 317. Deficiency of Pq gives q≥T+2; put k=q−T≥2. The earlier near theorem makes N semiperfect if q+2(r−q)≤P−30−1907. Otherwise r>P/2. Abundance, with both prime-power blocks saturated, gives

    0<J=T(q+r−1)−qr=T(q−1)−kr.

As in the singleton proof this yields q<P/13 and r<Tq/2=Pq/30<q²/2, all strictly. The last inequality uses P<15q. These bounds use the physical abundant N and its deficient proper divisor Pq.

## Rows up to qS

The construction in `singleton-d30-wide-row.md` covers every integer in [g,qS] using unit-P, q-P and r-P rows. It depends only on the physical availability of those proper divisors and the same arithmetic bounds, so it remains valid in Pq²r. This is a literal representation statement independent of the singleton excess. In particular, the interval

    A=[qg+g, qM+M]

is supplied by independently chosen unit-P and q-P proper-center subsets. Its W=(q+1)(M−g)+1 integers satisfy W>10q²: indeed q<P/13 and M−g=P−30−1908>10P/13 by the fixed-H control. These representations use only exterior valuations (0,0) and (1,0).

## Lift to q²S

The 14 actual H-divisors

    1,3,5,7,9,15,21,35,45,63,105,315,317,951

sum to 1892, and each coin is at most 10 plus the sum of all its predecessors. Their q²-multiples are distinct proper divisors of N with valuation (2,0), disjoint from A's rows. Because W>10q², successive translates by these q² coins overlap. Starting from A gives an interval from A's start through A's end plus 1892q².

Independently, use full q²-P subset rows and the same A. Choosing a q²-row subset whose sum divided by q² lies in [g,M] gives

    X = A + q²[g,M].

This is a connected interval, because W>q², and it meets the preceding low-coin interval because 1892>g. Choosing instead y=P+y', where y' is a proper-center sum, gives the connected interval

    Y = A + q²[P+g,S−g].

These rows are literal: q²P is proper in N since it omits r, and P can be used once together with the proper divisors representing y'. The start of Y exceeds the end of X by at most Cq², where C=2g+30=1938. Each has width

    W₂ = W+q²(M−g).

The fresh qr·c divisors, for c in the 14-coin list or c=1951, have valuation (1,1), disjoint from all rows in A, X and Y. They are proper because they omit one q factor, even when c=P. The 15 coefficients sum to 3843; all are H-divisors and at most 1951.

* If qr>Cq², use qr alone. The intervals X and X+qr overlap, as do Y and Y+qr, because W₂>q²P/2>qr: the first inequality uses M−g>P/2 and the second uses r<q²/2<Pq/2. The shifted X reaches Y since qr>Cq². The shifted Y reaches q²S since qr>gq² and A's right endpoint is positive.
* If qr≤Cq², use all 15 qr·c divisors. The fixed-H size inequality P−30−1908>1951C gives W₂>1951Cq²≥1951qr, so every successive coin shift overlaps. The full shift is 3843qr>Cq² because r>q and 3843>C; hence extended X reaches Y. The same shift exceeds gq², so extended Y reaches q²S.

Thus the low q²-coin interval, X, Y and their selected qr shifts cover continuously from A's start through q²S. Since A starts below qS, the already represented [g,qS] joins this interval. Every integer in [g,q²S] is represented by distinct proper divisors of this same N. The different constructions are alternatives; no assumption is made that a q² coin is free in a representation that also uses the whole q²-P row.

## The actual excess

N/q=Pqr is strictly deficient, and the literal geometric-sum identity gives

    E(N)=q E(N/q)+σ(Pr)<σ(Pr)=S(r+1).

Because r<q²/2 and q is an odd prime, r+1<q². Hence E<q²S. With E≥g, the represented interval contains the actual excess. Complementing its selected proper divisors within all proper divisors represents N, so N is semiperfect. Consequently no weird N with these physical hypotheses, d=30, heights (2,1) and E≥954 exists. E<954 and other height pairs remain open.

Run `python first-abundance/actual-excess-ii/square-singleton-d30-literal-control.py` from research-race to check the finite H-divisibility, coin steps and size bounds; it passed. The checker does not reprove the inherited center, the near-pair theorem, or the singleton coverage, and is not independent of this lead. The director independently checked the row disjointness, inequalities and the fixed-H controls. External referee review is outstanding.
