# Audit: sixth-power crossing with linear dependence on true shift

Terra, 2026-12-07. The director supplied the all-profile assembly and the sharper nonresonant (3,2) split. This note checks its algebra and constants against `literature/two-block-denominator-eighth.md`, `actual-excess-directive/angular/order/two-block-true-shift-powers.md`, and `seventh-crossing-true-excess.md`. It does not assert that a rational crossing cofactor is realized by a physical N.

Let p<q be distinct odd primes, P=p^a, Q=q^b, and A,B,C positive integers with A<B, gcd(B,pq)=1, true equation Aσ(PQ)−BPQ=C, and strict deficiency after each single-prime deletion. Set D=B−A, λ=Dp−B, J=Apq−B(p−1)(q−1). Then J≥1, p<2B, λ≠0. The checked assembly gives the explicit uniform form

    PQ < 2²¹ (B⁶+B⁴C).                                        (1)

The exact shift C is essential. For a physical coprime split N=H P Q use g=gcd(σ(H),2H), A=σ(H)/g, B=2H/g, C=E(N)/g; gcd(B,pq)=1 is automatic. This is a restriction, not a same-E subset-sum representation.

The identities

    Q [qAσ(P)−BP(q−1)] = Aσ(P)+C(q−1),
    P [pAσ(Q)−BQ(p−1)] = Aσ(Q)+C(p−1)

have positive integer brackets. If λ<0, the p-prefix deficiency gives P<A<B; the q-crossing gives q<BP<B². Then Q≤Aσ(P)+C(q−1)<(3/2)B²+CB², yielding PQ<(3/2)B³+B³C, well inside (1).

Let λ>0. Then q<Bp<2B². The exact J identity ensures at least one of Q<3Ap, P<3Aq, PQ<3Cpq. In the last case PQ<12B³C. In the first, the P-divisibility identity and σ(Q)<3Q/2 give P<(9A²/2+C)p, so PQ<54B⁵+12B³C. In the P<3Aq branch use the Q-divisibility identity: Q<(9A²/2+C)q.

If C≤B³ and b≥3, q²<9B²/2+C and hence

    PQ < 3B(9B²/2+C)²
       ≤ (243/4)B⁵+27B³C+3B⁴C,

which is within (1). For b=1, PQ<3Aq²<12B⁵. For b=2 and a≤2, PQ<16B⁶. For b=2 and a≥5, p^(a−1)<3AB<3B² and q<Bp<3^(1/4)B^(3/2); consequently PQ<3^(7/4)B^(11/2)<7B⁶. This leaves the separately addressed (3,2) and (4,2) patterns. The earlier b≥3-only theorem `two-block-bge3-true-excess.md` also handles gcd(B,pq)≠1, but its max(B,C)^6 bound is not by itself a linear-C bound.

For C≥B³, the prior denominator-only seventh-power bound PQ<(8B)^7 applies to every exponent pattern except (4,2), and is at most 2²¹ B⁴C. The (4,2) exact three-term split in `two-block-true-shift-powers.md` gives PQ<max(96B⁶,3Cpq); the latter term is <12B³C, so this exception is also within (1). This uses the older bound rather than extrapolating the b≥3 calculation to large C.

## A direct (3,2) shift-linear check

For λ>0 and (a,b)=(3,2), set X=PQ=p³q². If q²<p³, then X<p⁶<64B⁶. Otherwise suppose X≥1024 max(B⁶,B⁴C). Since q<Bp and p<2B,

    p⁵>X/B²≥1024B⁴,       q²>X/(8B³)≥128B³,
    p>4B^(4/5),           q>11B^(3/2).                       (4)

The exact identity yields J<Ap/q²+Aq/p³+C/(p²q). With H₀ as in `seventh-crossing-true-excess.md`, D<2B/p and λ<Bp/q imply

    H₀/p³ < 8B²/p³+4B²/(pq)+2B²/(p²q²)
             +2B³/p⁵+2BC/(p⁵q).

Using (4) and C≤X/(1024B⁴), these terms total less than 1/8+1/11+1/1024+1/512+1/512<1. The earlier true-excess obstruction applies: C>D²pq/λ>D²q²/B, so X<8B⁴C, a contradiction. Therefore X<1024 max(B⁶,B⁴C). This validates the (3,2) component of (1) without fixed D,λ,J.

The director's sharper nonresonant observation also checks. If H₀<p³, q²≥p³ and λJ≠D², then the nonzero integer multiple H₀−λU is at most −p³, hence λU>p³. If q²>2Aλp, the exact U-equation forces C>p²q/(2λ). Therefore X<2λpqC<2Bp²C<8B³C. In the regime X≥16⁶B⁶, p<2B gives q²>2²¹B³; together with λq<Bp this ensures q²>2Aλp. All these inequalities are strict as written and include λ=1. If λJ=D² this nonresonant step does not apply; the separate general bound above remains valid.

The proof is a prose audit of the stated identities and explicit constants. It relies on the independently established (4,2) split and prior denominator-only seventh-power theorem; it is not a separate Lean certification or an actual odd-weird exclusion.
