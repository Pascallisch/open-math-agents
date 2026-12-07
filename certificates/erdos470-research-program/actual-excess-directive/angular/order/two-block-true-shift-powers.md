# Two complete prime powers at a specified positive excess

Let p<q be distinct odd primes, P=pᵃ, R=qᵇ with positive exponents, A,B coprime positive integers with A<B and gcd(B,pq)=1. Assume Aσ(PR)−BPR=C>0 and that reducing either exponent by one gives a divisor-sum ratio strictly below B/A. Then

    PR < (16 max(B,C))⁶,  and  PR < max((8B)⁷, 9C²).

In the ordered exponent profile (4,2) one has PR < max(96B⁶,9C²). In the profile (3,2) one has PR < (16 max(B,C))⁶. Thus the former eighth-power exception falls to sixth-power size when the true shift is fixed. No total rank or exponent bound on the underlying cofactor is needed. The seventh-power bound on the other profiles comes from the earlier [two-component rational crossing theorem](../../../literature/two-block-denominator-eighth.md), applied with its numerator 2A and denominator X=B.

## Exact positive-shift identity

Put D=B−A, λ=Dp−B, J=Apq−B(p−1)(q−1). Saturating both prime powers gives J≥1. The exact equation gives

    JPR = A(pP+qR−1)+C(p−1)(q−1).

Since p∤B one has λ≠0. Also p<2B/D, since A[p/(p−1)]²>B. When λ>0, J=B(p−1)−λq gives q<Bp/λ. When λ<0, deficiency after deleting the whole q-block gives λP+A>0 and P<A. With F=σ(P), the positive integer BP−AF and the upper saturation at q give q<BP/(BP−AF)≤BP. For b=2 this last case already gives PR<B⁵.

## The former (4,2) exception

For λ>0 the exact identity gives

    1 ≤ J < Ap/q²+Aq/p⁴+C/(p³q).

At least one term exceeds 1/3. If q²<3Ap then p⁴q²<3Ap⁵<96B⁶. If p⁴<3Aq then q<Bp implies p³<3AB, so p⁴q²<B²p⁶<9B⁶. Otherwise p³q<3C, giving p⁴q²<9C²/p². This proves the bound. In particular any (4,2) crossing with PR≥96B⁶ forces C>p√(PR)/3. This tracks the actual positive shift that was free in the earlier rational examples.

## The (3,2) profile

Write X=16 max(B,C). Suppose p³q²≥X⁶ and λ>0. Then p<2B<X, q>X^(3/2)>C, q²≥p³, and q<Bp gives p⁵>X⁶/B². In particular p>16B^(4/5) and q>16B^(3/2). From the exact identity,

    J<Ap/q²+Aq/p³+C/(p²q)<(B²+B+1)/p².

In the notation of [Nonexistence II's independent local obstruction](../../../first-abundance/actual-excess-ii/seventh-crossing-true-excess.md), H₀=D²p³−Aλq has upper bound 2D(D+λ)p²+DJp. Since D<2B/p and λ<Bp/q,

    2D(D+λ)+DJ < 8B²/p² + 4B²/q + 6B³/p³ < p.

For the last inequality each term is less than p/8, using p³>64B², pq>32B² and p⁴>48B³ respectively. Thus H₀<p³. The exact-divisibility obstruction in the linked proof now gives C>Dq≥q, contradicting q>C. This eliminates the entire assumed size range, including when D, λ and J grow.

## Every other exponent pair

Put M₀=max(B,C) and X=16M₀. The single-block exact identities supply the step that a sign-only crossing misses:

    R · [q Aσ(P) − BP(q−1)] = Aσ(P)+C(q−1),
    P · [p Aσ(R) − BR(p−1)] = Aσ(R)+C(p−1).

The bracketed quantities are positive integers. [Terra Nonexistence II’s separate proof for b≥3](../../../first-abundance/actual-excess-ii/two-block-bge3-true-excess.md) also treats the case where a base divides B. If λ<0, then P<A and q<BP<B² as above, so R≤Aσ(P)+C(q−1)<3M₀³, using σ(P)<3P/2. This gives the result at all heights. Take λ>0 below. We have q<Bp<2B² and p<2B.

The exact J identity forces at least one of R<3Ap, P<3Aq or PR<3Cpq. In the last case PR<12M₀⁴. In the first, P≤Aσ(R)+C(p−1)<(9A²/2+C)p. Thus PR<66M₀⁵. In the middle case R<(9A²/2+C)q. For b≥3 this gives q<3M₀, R<17M₀³ and P<9M₀². For b=1 we have PR<3Aq²<12M₀⁵ directly.

This leaves b=2. For a≤2, PR≤p²q²<16M₀⁶. For a≥5, p⁵≤P<3Aq<3ABp, so q<Bp<2M₀^(3/2) and PR<3Aq³<24M₀^(11/2). The two remaining cases are exactly the (3,2) and (4,2) bounds above. Each branch gives PR<X⁶.

## Transfers to physical problems

For strictly primitive odd abundant N=MPR, take g=gcd(σ(M),2M), A=σ(M)/g, B=2M/g, C=(σ(N)−2N)/g. Both deletions are proper hence deficient, and pq is coprime to B. This includes a least odd weird number at its actual positive excess. If PR≥(8B)⁷, the older classification forces (4,2), and then the true excess exceeds gp√(PR)/3. Whenever E≤2M this gives N=MPR<(32M/g)⁶M. Equivalently M>(g⁶N/32⁶)^(1/7) in that range. This also applies to any odd strictly primitive abundant number there. The hypothesis does not assert that every odd weird number is primitive.

For every odd solution of 104σ(Q)=105Q+157, write Q=MPR with full blocks. Take g=gcd(104σ(M),105M), A=104σ(M)/g, B=105M/g, C=157/g. The exact equation forces g|157, and B is a multiple of 105. By the [strict proper-divisor result](moving-bases-and-proper-divisors.md), every deletion has the required deficient ratio. In particular each marked prime p has 1+1/p<105/104, so neither prime divides 105M. The all-profile bound gives PR<[16 max(105M,157)/g]⁶ even when g=157. The (4,2) bound reduces to PR<96B⁶. These are restrictions in terms of the genuine complementary cofactor; M remains unrestricted.

The original rational crossing theorem and its sharp formal profiles are credited in the linked source. The director proved the fixed-shift (4,2) bound and the quantitative (3,2) size transfer. Terra Existence [independently reconstructed the exceptional-profile proof](../../../existence/e942-20261207/terra-fixed-excess-two-block-bound.md). Terra Nonexistence II derived the (3,2) integer obstruction from the prior saturation identity. Terra Nonexistence I [independently checked the uniform (3,2) transfer](../../../nonexistence/nonexistence-i-20261207/uniform-3-2-bound-audit-terra.md). Terra Nonexistence II used the exact single-block divisibility to eliminate the large-b cases; the director supplied the remaining all-profile assembly and checked the source identities. Terra Existence subsequently [audited the complete exponent split and seven exact controls](../../../existence/e942-20261207/terra-two-block-uniform-audit.md). The director reproduced the controls. The [Lean file](../../../synthesis/ActualExcessCrossing.lean) checks the algebraic multiplier and numerator identities. The inequalities are proved in prose. Separate adversarial review is pending. The conditional theorem does not exclude all two-block decompositions.
