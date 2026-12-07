# True-excess sixth-power bound when the larger base has height at least three

Terra, 2026-12-07. The strict-deletion framework and denominator-only eighth/seventh-power bounds are the director's `literature/two-block-denominator-eighth.md`. The fixed-positive-shift congruence below gives a sharper sixth-power bound in the b≥3 subcase. A previous interim message claimed a global bound P<ABp from an incorrectly signed identity; that claim is withdrawn and is not used here. The director supplied the sign correction and a valid branch-local replacement.

Let p<q be distinct odd primes, P=p^a, Q=q^b, a,b≥1, A,B,C positive integers, and 0<A<B. Suppose

    Aσ(PQ)−BPQ=C>0,
    A I((PQ)/p)<B,       A I((PQ)/q)<B.                       (1)

Put M=max(B,C). If b≥3, then

    PQ < 64 M⁶.                                                (2)

The result needs neither gcd(B,pq)=1 nor a cofactor rank bound. In a physical coprime split N=H PQ with g=gcd(σ(H),2H), A=σ(H)/g, B=2H/g and C=E(N)/g, all conditions follow from positive true excess and strict deficiency at the two single-prime deletions. Hence M≤max(2H,E(N)), although the reduced denominator may be much smaller. The result concerns a strict crossing, not arbitrary abundant inputs.

## Basic deletion bounds

Saturating both blocks gives the positive integer

    J=Apq−B(p−1)(q−1)>0.

Since (B−A)pq<B(p+q−1)<2Bq, p<2B≤2M. The two strict deletion inequalities give

    J < A(p/Q+pq/P),        J < A(pq/Q+q/P).                  (3)

Also P<BpQ. To see the latter without any coprimality assumption, set y=BQ, x=Aσ(Q), c=y−x>0, since the p-deletion is deficient. The positive crossing gives δ=y−pc>0, and the p-deletion gives δP/p<x; hence P<px≤pBQ.

If Q<2Ap, (3) is not needed: P Q<BpQ²<4BA²p³<32M⁶. If Q≥2Ap and P≥2Aq, (3) and J≥1 imply P<2Apq and Q<2Apq. Since b≥3, q²≤q^(b−1)<2Ap<4M², so q<2M and PQ<64M⁶.

## Exact positive-shift cancellation in the remaining case

Suppose P<2Aq. Multiplying the exact equation by q−1 and reducing mod q^b gives the crucial divisibility

    q^b | Aσ(P)+C(q−1).                                       (4)

The right side is a positive integer. Because p≥3 and P<2Aq,

    0 < Aσ(P)+C(q−1) < (3A²+C)q ≤4M²q.

Consequently q^(b−1)<4M². For b≥3, q²≤q^(b−1)<4M², so q<2M; then Q<4M²q<8M³ and P<2Aq<4M². Hence PQ<32M⁵≤32M⁶. Together the three cases prove (2). This cancellation uses the actual fixed shift C; setting C to a formal residue would not establish (4).

## Scope and edge conditions for the remaining b≤2 cases

For the director's separate full sixth-power proof, if gcd(B,pq)=1 then λ=(B−A)p−B cannot vanish. If λ<0, deficiency of the p-prefix gives (B−(B−A)p)P<A and thus P<B; the q-crossing gives q<BP<B² and Q<BqP, yielding PQ<B⁵. If λ>0, J=B(p−1)−λq>0 gives q<Bp<2B². In the remaining P<2Aq case, b=1 gives PQ<8B⁵; b=2,a≤2 gives PQ<16B⁶; and b=2,a≥5 gives p^(a−1)<2AB<2B², hence p⁴<2B² and PQ<2^(7/4)B^(11/2). Thus only (a,b)=(3,2),(4,2) need the director's separate exact cancellations. Those proofs are not reproduced or independently certified by this note.

The coprimality qualification matters at λ=0. For example A=2,B=3,p=3,C=1,q=3^(a+1)−2 satisfies the exact equation with b=1, and whenever q is prime and a≥1 both deletion inequalities hold. Actual prime instances include a=1,q=7 and a=3,q=79. This family violates gcd(B,p)=1; no infinitude of prime values is claimed. The b≥3 theorem above remains valid even there.
