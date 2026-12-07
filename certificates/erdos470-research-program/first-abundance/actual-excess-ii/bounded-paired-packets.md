# Bounded two-row packets at the actual excess

Nonexistence II, 7 December 2026. This gives a sufficient actual-divisor construction under the complete normalized core hypothesis. It complements the unbounded-rank physical gcd lemma of Nonexistence I and preserves the prior `actual-reserve-complement.md`; it does not prove that the packet hypotheses follow from coprimality.

Let N=KT, gcd(K,T)=1, K deficient, D=2K−σ(K)|K, S=σ(K)/D, E=De>0. Assume that each Dj, 0≤j≤S, is a subset sum of distinct divisors of K. Let x≠y be prime divisors of T; their exponents may exceed one. Put

    F=x+y,    g=gcd(D,F),    m=F/g.

For any positive M|g with mM≤S+1, every integer normalized target in

    0≤e≤S+mσ(M)                                                (1)

is a sum of proper physical divisors of N using the unit row and equal selections in the two prime rows. In particular, an actual excess De with e in this range is represented.

For each d|M, the core integer Dd/g is an actual divisor of K. The two distinct proper divisors xDd/g and yDd/g form a packet of total Dmd. Packets for distinct d are disjoint; both prime rows are disjoint from the unit row by coprimality of K and T. For a subset of packet indices of sum b, the normalized packet contribution is mb, where b ranges over U(M), the subset sums of the distinct divisors of M. The largest gap between consecutive integers in U(M), including the first and last, is at most M: induct on the individual coin insertions, or observe that any gap larger than the largest coin would have to survive adding each shifted earlier sumset. Thus successive normalized intervals [mb,mb+S] meet or touch when mM≤S+1. Their union is the entire integer interval [0,S+mσ(M)]. The construction uses each coin at most once and works for arbitrary factorization rank and spread.

Taking M=1 yields the simple condition m≤S+1 and e≤S+m. At the inherited first variance, where e=S+C with C>0, a missed actual excess therefore forces

    m<C  or  m>S+1                                             (2)

for every pair x,y of exterior primes. More generally it must fail the two inequalities mM≤S+1 and C≤mσ(M) simultaneously for every M|g. This gives an exact bounded-capacity obstruction in the donor regime, provided the complete normalized core hypothesis holds. The earlier 157 construction did not require that hypothesis, so this implication cannot be silently imported into its incomplete-row setting. Coprimality of e to all exterior primes alone does not ensure that any such M exists.

## A genuine unclustered obstruction

Take the actual integer

    N=3⁴·7·19·31·43·67·73·79·103·109
     =62295300628704927,
    σ(N)=125534949343232000,
    E=944348085822146.

It is strictly primitive abundant; the checker verifies deficiency after each immediate prime deletion. With K=1, D=S=1 and T=N, the normalized core is complete and gcd(T,e)=1. Nevertheless all unit and prime-row divisors together have total only 1+3+7+19+31+43+67+73+79+103+109=535, far below this actual E. Thus any proposed representation theorem using only the unit and two singleton prime rows fails at this genuine input even under gcd(T,e)=1. This example has e>qS and does not refute a theorem that also requires the small-excess condition e≤qS. It has a 10-term proper-divisor representation of E, printed and verified by `two-row-packet-control.py`, so it is not weird; mixed rows are essential for that witness. No finite census is used.

Oddness is not needed for (1): for the even weird number 70 with K=D=S=1, e=4, prime pairs have m≥7>S+1, so no M satisfies the sufficient condition. Its missed excess is therefore consistent with the theorem. [Targeted checker](two-row-packet-control.py) · [Output](two-row-packet-control.out)
