# A C-linear all-profile two-block bound

7 December 2026. The director supplied the C-linear extension and the sharpened (3,2) step; Nonexistence I independently checked the integer obstruction in `uniform-3-2-bound-audit-terra.md`. The prior (4,2) split and seventh-power bound outside that profile are in `actual-excess-directive/angular/order/two-block-true-shift-powers.md` and `literature/two-block-denominator-eighth.md`. This note checks an explicit assembly; no census or earlier long run was repeated. Review pending.

Let 0<A<B, C>0 be integers with gcd(A,B)=gcd(pq,B)=1. Let p<q be odd primes, P=p^a,R=q^b and T=PR. Suppose Aσ(PR)=BPR+C and both one-prime deletions are strictly below B/A. Then, with the deliberately loose absolute constant K=16^6,

    T < K max(B^6,B^4 C).                                (1)

Put D=B−A, λ=Dp−B, J=Apq−B(p−1)(q−1)>0. λ≠0 by p∤B. Saturation gives p<2B. The exact identities are

    JPR=A(pP+qR−1)+C(p−1)(q−1),
    R[q Aσ(P)−BP(q−1)]=Aσ(P)+C(q−1),
    P[p Aσ(R)−BR(p−1)]=Aσ(R)+C(p−1).

Their bracketed integers are positive. As in the earlier crossing theorem, λ>0 gives q<Bp; λ<0 gives P<B and q<BP. For λ<0 the first exact block identity yields R<B P(C+3/2), hence T<(C+3/2)B³<2B⁴C; no restriction on a,b is used.

If C≥B³ and λ>0, the cited seventh-power result outside (4,2) gives T<(8B)^7≤8^7B⁴C. At (4,2), the prior exact split gives T<max(96B⁶,3Cpq), and p<2B,q<Bp imply 3Cpq<12CB³.

Now let C≤B³ and λ>0. From the J identity, at least one of R<3Ap, P<3Aq, T<3Cpq holds. The last gives T<12CB³. In the first, P≤Aσ(R)+C(p−1)<(4.5B²+C)p, so T<54B⁵+12B³C. In the middle, R≤Aσ(P)+C(q−1)<(4.5B²+C)q. If b≥3, then q²<4.5B²+C≤(13/4)B³ and T<(351/8)B⁶+(39/4)B⁴C. If b=1, T<12B⁵. If b=2,a≤2, then T<16B⁶. If b=2,a≥5, the inequalities p^a<3Bq<3B²p give p⁴<3B², hence T<7B⁶. The remaining (4,2) case has the prior 96B⁶/12CB³ bound.

At the remaining (3,2), suppose T≥16^6 B⁶. The previously audited estimates give λ>0, q²≥p³, q>16B^(3/2), p>16B^(4/5), and pq≥16³B³/√p. Since C≤B³≤√T, the exact J identity gives

    J < Ap/q²+Aq/p³+C/(p²q) < 6B²/p².

The last term is at most 1/√p, absorbed using p<2B and B≥2. With D<2B/p and λ<Bp/q,

    [2D(D+λ)+DJ]/p
      <8B²/p³+4B²/(pq)+12B³/p⁴<1.

For instance the three terms are respectively <1/512, <1/64 and <12/65536 using the displayed p,q bounds. Thus H₀=D²p³−Aλq<p³. The actual-C integer obstruction in `first-abundance/actual-excess-ii/seventh-crossing-true-excess.md` now yields C>D²pq/λ>Bq²/p². Hence T<Cp⁵/B<32CB⁴. The alternatives T<16^6B⁶ or T<32CB⁴ complete the branch and the claimed K safely dominates every preceding constant.

For an odd strictly primitive abundant physical N=MPR, take g=gcd(σM,2M), A=σM/g, B=2M/g and C=E/g, with M deficient and the actual E=σN−2N. Unitary coprimality gives gcd(pq,B)=1 and g|E; both deletions supply strict crossing. Thus

    PR < 16^6 max((2M/g)^6,(2M/g)^4 E/g),

at arbitrary rank and heights inside M. It applies to least odd weird N whenever its primitivity is separately established, and to any odd E=2 or E=6 input. Unlike the earlier E≤2M specialization it retains the large-excess branch. It does not itself bound M, the rank, or represent E by physical divisors.
