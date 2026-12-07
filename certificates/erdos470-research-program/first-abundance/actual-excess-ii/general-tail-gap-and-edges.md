# Intrinsic gap and exact edges with an arbitrary prime tail

7 December 2026. Nonexistence II. This is a direct arbitrary-rank extension of Terra Nonexistence I's fixed-H literal divisor gap and this lead's `general-literal-divisor-gap.md` and `d6-physical-gap-edges.md`; the proof is the same row-isolation mechanism, not a claim of a new general odd-weird obstruction. No fixed core, bounded rank, bounded exponent height, oddness, or physical realization is assumed in the combinatorial lemma. Independent review is pending.

Let P≥2, let S=σ(P), and let q be a prime. Let T>1 satisfy gcd(P,qT)=gcd(q,T)=1, let a≥1, and define N=Pq^a T. Write ρ for the least prime dividing T. Let α<β be consecutive attainable subset sums of the distinct divisors of P. Assume

    q>β,     ρ>βq,     w=(β−α)q−S>0.                      (1)

Then no sum of distinct proper divisors of N lies in (αq+S,βq), and both endpoints are attained. Below βq, factors of T and q² cannot occur, and every divisor is in the unit-P or q-P row. The total mass of the unit row is S and the q-row coefficient must be an attainable subset sum. Hence coefficients ≤α give totals at most αq+S, while coefficients ≥β already give totals at least βq. The endpoints use, respectively, the complete unit row plus a q-row α subset, and a q-row β subset. All unit and q-row divisors are proper in N because T>1. The conclusion includes arbitrary numbers and heights of prime factors of T.

## Exact edge intersections

Let C(P) be the set of full P-divisor subset sums, and put L=αq+S. For any integer u with 0≤u<q and u≤S,

    L−u is represented by proper N divisors  iff  u∈C(P).   (2)

To see necessity, no T or q² divisor can occur at this target. If its q-row coefficient were at most α−1, even the full unit mass would fall short by q−u>0; if it were at least β, that row alone would exceed L−u. Thus the coefficient is α. The unit sum is S−u, attainable iff u is attainable, by complementation within the full set of P divisors. Sufficiency uses the same α q-row and complementary unit subset.

At the right edge βq+u, membership u∈C(P) always supplies a representation, by the β q-row plus the unit subset. Conversely, for the exact equivalence

    βq+u is represented  iff  u∈C(P),                       (3)

also require ρ>βq+u. Then all T-divisors exceed the target, and q²>βq+u because β<q and u<q. A q coefficient below β is at most α and cannot reach βq with any unit subset; a coefficient above β is at least β+1 and already exceeds βq+u. Thus the coefficient is β and the unit sum is exactly u. Without the extra ρ bound, only the sufficient direction is claimed. In particular, a known full-P subset-sum interval supplies genuinely represented intervals at both edges, rather than merely a count of residues.

## Interaction with the actual excess

Write F=Pq^a, D_F=2F−σ(F), and s(T)=σ(T)−T. Coprimality gives the exact identity for the *same* N:

    E(N)=σ(F)s(T)−D_F T.                                    (4)

If N is strictly primitive abundant, F is a proper deficient divisor, so D_F>0. If the actual right side of (4) lies in the interval of (1), it is positive and N is weird: otherwise a proper-divisor subset sum equal to N would complement to a subset summing to E(N). Conversely, if the actual E equals one of the edge targets in (2) or (3) and the corresponding membership condition holds, N is semiperfect. Equation (4) is an exact constraint on T and its divisors, not a claim that an arbitrary number in the interval can be selected as E. It imposes no rank bound on T.

## Countercontrol for the tail-size hypothesis

Take P=15, q=17, T=19·23, a=1. Then S=24 and 9,15 are consecutive attainable P-divisor subset sums; q>15 and (15−9)q−S=78>0, but the least tail prime is 19<15q. The would-be gap (177,255) contains the literal proper-divisor sum

    180=19+57+95+1+3+5.

Thus the least-prime isolation cannot simply be dropped even for a genuine two-prime tail. The exact excess here is E=−15510, so this control is not claimed to be abundant, primitive or weird. A separate countercontrol to replacing subset-sum gaps by sorted-divisor gaps appears in `general-literal-divisor-gap.md`.

Run `python first-abundance/actual-excess-ii/general-tail-gap-control.py` from research-race to verify the literal countercontrol and exact identity; it passed. The general proof does not depend on a search.
