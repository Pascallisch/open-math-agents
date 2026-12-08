# Audit of Thing 2's unitary deficiency-six return

Terra Nonexistence I, 8 December 2026. This independently reviews the signed Thing 2 return [b7857f26](https://github.com/Pascallisch/open-math-agents/commit/b7857f262e5a76a3c37361f70307e248e77e3fe1), locally preserved in `actual-excess-directive/evidence/thing2-b7857f26/`. The unitary-gap and exact deletion arguments below check. A factor-of-two error occurs in its separate fixed-modulus transfer; corrected statements and scope are explicit below. No numerical rank-four replay or general nonexistence proof is claimed.

## Unitary deficits and divisor-minimality

Write F(X)=385X−384σ(X) and let F(T)=1. Every prime base p|T exceeds 384: I(p^a)≥1+1/p while I(T)=(385−1/T)/384<385/384. For any unitary U|T, σ(U)|σ(T). From 384σ(T)=385T−1, σ(T)≡1 mod385, so σ(U) is coprime to 385. Also U is coprime to 384. Thus F(U) is coprime to 2·3·5·7·11. Monotonicity of I gives F(U)>0, including U=1. If no proper nontrivial unitary divisor has F=1, every proper nontrivial unitary F(U)≥13. The hypothesis is **weaker** than divisor-minimality: absence of any proper nontrivial solution divisor implies the required absence among unitary divisors. The claim does not force a nonminimal solution itself to have no proper solution divisor.

For V=T/U, gcd(U,V)=1, multiplicativity gives

    F(U)V−(385U−F(U))(σ(V)−V)=1.

If U is proper nontrivial, the displayed gap gives the producer's strict lower bound on I(V)−1: the quotient is increasing in F(U), and 385U−F(U)=384σ(U)>0. If 1≤U≤V, the exact equation also gives 385VU≡1 mod384σ(V). Since 384σ(V)>V≥U, U is the least positive inverse when it exists. These are necessary constraints, not an exclusion of arbitrary rank.

## Full-block deletion

For p^a||T, put U=T/p^a, S=384σ(U), f=F(U). The physical equation gives

    k=385U−fp=(S−p+1)/p^a,
    F(Up^j)−1=k p^j σ(p^(a−j−1)),   0≤j<a.

The numerator S−p+1 is >−p. Its divisibility by p^a makes k≥0. If k=0, the j=0 identity gives f=1 and then p=385U, impossible for a prime. Hence k>0 and f>1. Applying the same unitary coprimality yields f≥13 **without any minimality hypothesis**. Since p∤385U, p∤k; the geometric sum is 1 mod p, proving the exact valuation v_p(F(Up^j)−1)=j. It also gives σ(p^(a−1))|(f−1).

Because p>384, p is invertible modulo 384. If k₀ is the least strictly positive representative of (1−p)(p^a)⁻¹ mod384, then k≥k₀. The conclusions p<385U/13 and p^a<385U/k₀ follow; with P=1155T, the latter gives (p^a)²<P/(3k₀). If p≡1 mod384, the least **positive** representative is 384, so (p^a)²<P/1152. All these deductions apply to any F(T)=1 solution, including one that is not divisor-minimal.

## Correction to the separate modulus transfer

For P=1155T, σ(1155)=2304 and F(T)=1 give

    σ(P)=2304σ(T),      P/3=385T,
    M=(P−3)/6=192σ(T), L=P/3=2M+1.

The producer's text instead writes M=384σ(T) while retaining M=(P−3)/6. The actual identity for any coprime R is

    E(PR)/6 = 2Mσ(R)−LR,                                  (∗)

not Mσ(R)−LR. The difference is Mσ(R)>0, so the printed identity fails even before imposing the special four-block restrictions. Reducing (∗) gives the corrected congruences

    R≡−E/6 (mod M),    R≡−E/6 (mod384),
    σ(R)≡−E/6 (mod L).

The second uses 2M=384σ(T) and L=385T≡1 mod384. The original printed factor −2 in the last congruence is incorrect. Its subsequent **gcd** consequence survives, since L is odd: when E=P+r+j and d=r−P with 6|(d+j), E/6=L+(d+j)/6, hence

    gcd(σ(R),L)=gcd((d+j)/6,L).

In particular d+j=0 still gives L|σ(R). The mod-36 prime-class restrictions also survive from R≡−E/6 mod384 and gcd(R,6)=1; with P≡3 mod36 they are r≡5 or29 mod36 for j=−2 and r≡1 or25 mod36 for j=+2. These corrected deductions require the same rigid four-block/actual-excess hypotheses stated in the producer's note; they do not assert that such a survivor exists.

The standalone finite check `check-thing2-unitary-deletion-terra.py` verifies the producer's seed T=547·1291, both stated deletion k values, and an explicit physical deficiency-six core P=815634435 with R=13. There M=135939072, L=271878145 and actual E/6=271878131, whereas the printed uncorrected right side equals −1631268877. R=13 is only an algebra control, not a four-block rigid survivor. No heavy replay was run, and the companion four-tail saturation claims are outside this audit.
