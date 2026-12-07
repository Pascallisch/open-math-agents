# Uniform (3,2) crossing bound: independent audit

7 December 2026. The director and Nonexistence II supplied the proposed fixed-shift strengthening. This checks their estimates against the integer obstruction in `literature/two-block-denominator-eighth.md`. The earlier general rational-crossing and cubic integer mechanism retain their source attribution there. No earlier computation or rank sweep was rerun; independent review remains open.

Let 0<A<B, C>0 be integers, with gcd(A,B)=gcd(pq,B)=1 and odd primes **p<q**. Suppose the exact crossing

    Aσ(p³q²)=B p³q²+C

has both one-prime deletions strictly below B/A. Put X=16 max(B,C,1). Then

    p³q² < X⁶.                                            (1)

The ordering p<q matters: swapping primes changes the prescribed (3,2) height profile. No claim for unordered labels is made.

Set D=B−A, λ=Dp−B and J=Apq−B(p−1)(q−1)=B(p−1)−λq. Actual abundance and saturation give J≥1. Since p∤B, λ≠0. Saturating both blocks and p<q gives D/B<(2p−1)/p²<2/p, hence p<2B/D≤2B.

If λ<0, the whole-q deletion remains below threshold and gives p³<A/(−λ)<B. The q-axis first-crossing inequality then gives q<Bp³, hence p³q²<B⁵<X⁶. These implications use the actual strict deletions; no separate bound on cofactor rank is required.

Suppose λ>0. The positivity of J gives q<Bp. Assume toward contradiction p³q²≥X⁶. If q²<p³ then p³q²<p⁶<(2B)⁶<X⁶, impossible; thus q²≥p³. Consequently q⁴≥p³q²≥X⁶ and q>C. Also

    p⁵>X⁶/B²,    pq≥X³/√p,    D<2B/p,    λ<Bp/q.        (2)

Expanding the exact shifted equation, not omitting C, gives

    J=Ap/q²+Aq/p³−A/(p³q²)+C(p−1)(q−1)/(p³q²)
     <(B²+B+1)/p².                                        (3)

Use B≤X/16 and (2) to get p>X^(4/5), p<X/8, and λ<p. More explicitly, since B≥2,

    [2D(D+λ)+DJ]/p
      <8B²/p³+4B²/(pq)+2B(B²+B+1)/p⁴
      <1/(32X^(2/5))+1/(64√(8X))+1/(1024X^(1/5))<1.     (4)

For the final integer obstruction define

    U=Jp³−Aq,     H=D²p³−Aλq.

The exact equality gives Uq²=A(p⁴−1)+C(p−1)(q−1)>0. From q²≥p³, q>C, A<Dp we get U<Dp²+p. The identity in the cited eighth-power proof, unchanged at a fixed C because J is unchanged, is

    H=D(D+λ)p²+A[(D+λ)p−λ+J]>D(D+λ)p².

As λ<p, 0<λU<λDp²+p²≤D(D+λ)p²<H. Also H/p³<[2D(D+λ)+DJ]/p<1 by (4). Thus

    0<H−λU=(D²−λJ)p³<p³,

an impossible positive integral multiple of p³. This completes (1). The full proof uses the shift term to obtain U; dropping it would be invalid.

## Transfer to the same actual excess

For an odd strictly primitive abundant N=Kp³q², with p<q, K deficient and gcd(K,pq)=1, put g=gcd(σK,2K), A=σK/g, B=2K/g and C=E/g with E=σN−2N. Then g|E, A,B are reduced, gcd(pq,B)=1, and the one-prime deletions give the strict rational crossing. The bound applies with arbitrary rank and powers inside K. For odd E=2 or E=6, strict primitivity follows automatically (and is already in the earlier project/literature inventory). No conclusion is made for arbitrary odd abundant N at other E unless the needed strict deletion hypotheses are separately established.

A simple coefficient-only form is

    p³q² < [16 max(2K,E)]⁶,

because B≤2K and C≤E. It uses the actual E, not an adjustable or normalized excess. This is a conditional all-rank size restriction for the specified ordered (3,2) block pair, not a bound on all odd abundant inputs, their rank, or the remaining K.
