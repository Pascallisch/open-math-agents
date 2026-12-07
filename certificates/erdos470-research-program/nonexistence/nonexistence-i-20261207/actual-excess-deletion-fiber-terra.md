# Actual-excess prime deletion and a rank-free cofactor fiber

7 December 2026. Independent Nonexistence I continuation, at the true physical E, without assuming a normalized core or least weirdness. The general prime-deletion identity is classical Pomerance; the equivalent full-block equality already occurs in `nonexistence/absolute-small-axes.md`. Earlier project estimates include `rank-adaptive-deletion-terra.md` and `actual-supply.md`. The bound and exact two-control comparison below are consequences at the same fixed parameters, not a priority claim. No rank escalation was run; review pending.

Let N=Kq^aT be odd abundant with E=σ(N)−2N>0, q odd prime, a≥1, and K,q^a,T pairwise coprime. K may be any deficient unitary core; no divisibility D|K is assumed. Write S=σ(K), F=σ(q^a), H=KT and

    U=qσ(H)−2(q−1)H=2H−q(2H−σ(H)).

The exact identity is

    Uq^a=σ(H)+E(q−1),        2H=UF−Eq.                   (1)

It follows by multiplying the geometric sum identity by q−1. Its right side in the first equation is positive, so U>0. Also U≡2H mod q, hence q∤U. Consequently

    a=v_q(σ(H)+E(q−1)),
    σ(H)≡E(1−q) mod q^a, with no lift to q^(a+1).       (2)

The one-occurrence deletion identity E=q E(N/q)+σ(H) retains only the first q-adic digit; (2) is its exact full-block refinement. If q∤E, then q∤S and

    σ(T)≡E(1−q)S^(−1) mod q^a,

again with failure at modulus q^(a+1). This holds for every odd q at E=2 and every q≠3 at E=6, without an assumption on the number or sizes of the other blocks.

If q|E, write e=v_q(E), b=v_qσ(H). Both are positive. When b≠e, (2) gives a=min(b,e); when b=e, cancellation may give any a≥e. Thus a>e forces b=e. In particular when e=1 and a≥2, the other full blocks together contain exactly one q in their divisor sums: one supplier block contributes valuation one and every other contributes zero. This is an output count, not a claim about which block supplies it.

## Physical cofactor lower bound

Let g₀=gcd(S,2(q−1)). It divides U, since g₀ divides both σ(H)=Sσ(T) and 2(q−1). Multiplicativity and the actual equation give

    σ(T)=(2Kq^a T+E)/(SF)<2T+E/(SF).

Combining this with (1), U≥g₀ yields the rank-free bound

    T > [g₀ q^a−E(q−1)−E/F]/(2S).                       (3)

It may be negative and then is vacuous. If T is deficient, σ(T)<2T and the sharper bound removes E/F. At fixed K,q,E, the bound is asymptotic to g₀ q^a/(2S), so arbitrarily high q-block height forces a proportionally large remaining cofactor. No restriction on the rank or powers in T is used, and the bound does not force T or q to be bounded.

For E=2 or 6 every odd abundant input is strictly primitive, so every proper T is deficient. A short independent argument is that an odd nondeficient number has at least three distinct prime bases: the largest possible two-base saturated index is (3/2)(5/4)<2. If N/q is nondeficient, H=N/q^a therefore has at least two odd prime bases and σ(H)≥(3+1)(5+1)=24, whereas E=qE(N/q)+σ(H)≥24. In fact the literature gives stronger odd nonprimitive thresholds; see `literature/fixed-excess-nonprimitive-priority.md`.

When N/q is deficient, (1) also gives σ(H)=E+q d(N/q), where d(N/q)>0. If E is even, d(N/q) is even when H is nonsquare and odd when H is square; hence σ(H)≥E+2q in the former case and ≥E+q in the latter. This refines the previously used E<σ(H) but in regimes where exact η=E/σN is already tracked it does not by itself repair the first-width determinant slack documented in `rank-adaptive-deletion-terra.md`.

## Same-parameter actual controls

Both numbers below are genuinely strictly primitive abundant, have actual E=6, and are semiperfect via 1+5:

    N₁=8925  =7·3·(5²·17)=7·5²·51,
    N₂=32445 =7·3²·(5·103)=7·5·927.

They share the same unitary deficient K=7, D=6 and may be viewed with q=3 or q=5. Their prime-deletion deficiencies, in increasing base order, are respectively (1486,114,318,58) and (1662,2162,1158,6). At q=3, E has valuation one: N₁ has a=1 and v₃σ(H)=2, supplied by 17+1=18, while N₂ has a=2 and v₃σ(H)=1, supplied by 5+1=6. For q=5, E is a unit and S=8; (1) simplifies to σ(T)+3=5^a w, 5∤w. The first has σ(51)=72, a=2, w=3; the second has σ(927)=1352, a=1, w=271. They realize different q-heights at exactly the same (E,K,D,q), and both have g₀=gcd(8,8)=8. The sharper (3) reads T>(5^a−3)/2.

As a separate exact fiber exclusion with the **same** E=6,K=7,D=6,q=3, consider the actual deficient squarefree H=35 (T=5). It has σ(H)=48 and U=4>0, so the saturation direction and the one-digit condition σ(H)≡E mod3 both hold; the formal deletion deficit (σ(H)−E)/3=14 is positive even. But (1) would require 4·3^a=48+12=60, i.e. 3^a=15, impossible. Its actual first q-axis crossing is 35·3³=945, with excess 30. This demonstrates the information in the full-height equation, while the two actual E6 controls show it cannot uniformly fix the exponent when the remaining tail varies.

Equivalently, for any independently known T≤T₀, (3) gives the effective height cap

    g₀q^a < 2S T₀ + E(q−1) + E/(q+1).

At E=2 or 6 the last summand may be removed. This is a conditional fixed-cofactor cap: it does not bound an unrestricted T or rank. The physical exact divisibility in (2) can be applied before any exponent enumeration and, when T itself is fixed, determines the only possible exponent outright.
