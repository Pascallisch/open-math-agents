# Deficiency 30: a literal row induction for all exterior heights

7 December 2026. Nonexistence II, independently checked by the director. This conditional proof awaits external referee review. It strengthens `singleton-d30-wide-row.md` and `square-singleton-d30-wide-row.md`; the close branch is due to the director's `actual-excess-directive/angular/order/gap-two-row-ordered-endpoints.md`. Under the inherited fixed-H center and physical assumptions below, no weird N with d=30 and E≥954 has exactly the two fresh exterior prime bases q<r, at any positive heights. No physical first-failure prefix P is asserted to exist.

Let H|P, P odd, S=σ(P)=2P−30, g=954, M=P−30−g, and assume the proper divisors of P attain every integer in [g,M]. Let N=Pq^a r^b be abundant, with fresh distinct odd q<r, positive a,b, both N/q and N/r strictly deficient, and E=σ(N)−2N≥g. All represented sums below use distinct proper divisors of this same N. The near theorem handles q+2(r−q)≤P−30−1907. In the wide branch, put T=P/15. As shown in the preceding notes, T is odd composite, deficiency of Pq implies q≥T+2, and saturation plus abundance imply

    q<P/13,   r<Pq/30<q²/2,   r>q,   S<30q.                 (1)

Let C=2g+30=1938. The fixed-H lower bound implies

    M−g=P−30−1908>1951C,   M−g>10P/13,   S−g>10P/13.    (2)

The 14 literal H-divisors 1,3,5,7,9,15,21,35,45,63,105,315,317,951 sum to 1892, and each is at most 10 plus the sum of earlier coins. Adding 1951, also a literal H-divisor, yields 15 distinct coins with sum 3843 and maximum 1951. The standalone control listed below checks these finite assertions.

## Base a=1: reach S(q+1)

The singleton wide-row proof constructs [g,qS] using a unit-P proper center, q-P rows, and literal r·c offsets. Its two broad q-row intervals have length (q+1)(M−g)+1 and are bridged either by a single r when r>Cq or by all 15 r·c coins when r≤Cq. This construction uses only valuations (0,0),(1,0),(0,1); all remain proper when b>1. In both cases the maximum available shift is greater than Cq: in the first it is r>Cq, and in the second it is 3843r>Cq since r>q. The unshifted final band's right endpoint is q(S−g)+M. Therefore the final shifted endpoint exceeds S(q+1), since Cq>gq+S by S<30q and C>g+30. The band overlap proof from the singleton note applies unchanged, so every integer in [g,Sσ(q)] is represented. These representations use q-exponent at most 1 and, among r-exponent-1 rows, only q-exponent 0.

## Base a=2: reach S(q²+q+1)

The square-singleton wide-row proof constructs [g,q²S] with valuations (0,0),(1,0),(0,1),(2,0),(1,1), valid for any b≥1. Its final broad interval before offsets is Y=A+q²[P+g,S−g], where A is the connected interval formed from unit and q proper centers. The final offset is either qr>Cq², or the full 15-coin shift 3843qr>Cq². Its right endpoint thus exceeds S(q²+q+1), because

    Cq² > gq² + S(q+1),

using S<30q, q≥3, and C>g+40. Both offset constructions overlap their preceding bands by the bounds in the square-singleton note. They use no valuation (2,1). Thus [g,Sσ(q²)] is represented with q-exponents at most 2, and r-exponent-1 rows at q-exponents at most 1. The q²-coin and full q²-center constructions are alternative representations, never simultaneous uses of the same q² divisors.

## Induction for a≥3

Assume the construction for a−1 gives every integer in [g,U], U=Sσ(q^(a−1)), using only q-exponents at most a−1, r-exponents at most 1, and r-exponent-1 rows of q-exponent at most a−2. All these divisors remain proper in the larger N. The interval has L=U−g+1>10q^a: indeed U≥S q^(a−1), S−g>10P/13>10q, and q^(a−1)≥1.

Add the 14 fresh q^a·c divisors, valuation (a,0), successively to this interval. Since L>10q^a, all shifts overlap and yield [g,U+1892q^a]. Alternatively use full fresh q^a-P rows to form connected intervals

    X=[g,U]+q^a[g,M],     Y=[g,U]+q^a[P+g,S−g].

Each center interval connects because L>q^a; X meets the low-coin interval since 1892>g. In Y, the divisor P is used once along with a proper-center representation. Each q^a-P divisor is proper because it omits r. X and Y have width W=L+q^a(M−g), and their gap in starts versus preceding ends is at most Cq^a.

The qr-offsets at this stage are the fresh proper divisors q^(a−1)r·c, valuation (a−1,1). They omit one q, even when c=P; this valuation was not used in the induction hypothesis, and differs from (a,0). Put R=q^(a−1)r. By (1) and (2), W>q^a P/2>R. If R>Cq^a, adjoining R alone gives overlapping translates and bridges X to Y. Otherwise adjoining all 15 R·c divisors works, because

    W>1951Cq^a≥1951R,

and the total shift 3843R>Cq^a since r>q. In either case the shifted Y reaches at least

    U+q^a(S−g)+gq^a = Sσ(q^a).

Thus [g,Sσ(q^a)] is covered, with r-exponent-1 rows used only through q-exponent a−1. The low q^a coins and the full q^a-center rows are alternative constructions, and the offset rows have different valuations. This proves the induction for every a≥3 and every b≥1.

## Apply the same actual excess

For all a,b≥1, strict deficiency of N/r and the prime-power sum identity give

    E(N)=r E(N/r)+σ(Pq^a)<Sσ(q^a).

Since E≥g, the appropriate represented interval contains the actual E. Complementing its selected proper divisors inside all proper divisors of N represents N itself. Thus N is semiperfect. This conditionally eliminates the deficiency-30 two-exterior-base first-failure branch at E≥954. It does not address E<954, other deficiencies, or the existence of the assumed prefix.

Run `python first-abundance/actual-excess-ii/d30-all-heights-control.py` from research-race for the standalone finite coin/divisibility and uniform size checks; it passed. This control does not independently verify the inherited center, the prior near theorem, or the two earlier broad-row base arguments. The director independently checked the base-row endpoints, induction, divisor disjointness, excess identity and finite control. External referee review is outstanding.
