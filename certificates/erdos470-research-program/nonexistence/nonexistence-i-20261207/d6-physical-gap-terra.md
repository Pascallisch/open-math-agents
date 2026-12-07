# A genuine low gap in the deficiency-six two-prime branch

Terra Nonexistence I, 7 December 2026. This is a structural reduction for the original fixed-H first-failure setting, not an existence claim and not an exclusion. The director independently checked the divisor-size gap and singleton residue argument; external review is pending. The inherited old-height/exterior cutoff is from `sparse-control-terminal-audit-terra.md`, the two-prime first-failure setup from `first-abundance/actual-excess-ii/first-failed-fold-deficiency.md`, and the wide-branch perspective from the director's `actual-excess-directive/angular/order/gap-two-row-ordered-endpoints.md`. No prime scan was run.

Let P be a first-failure prefix in that fixed-H setting, with d=2P−σ(P)=6, S=σ(P)=2P−6, T=P/3, and q<r the two remaining fresh bases. The old-height restriction writes P=H_b times preceding exterior prime powers, whose bases all exceed 100088415977033525. Thus the divisors of P at most 315 are exactly those of H at most 315:

    1,3,5,7,9,15,21,35,45,63,105,315.

The first eleven sum to 309. The fixed H includes 3²·5·7, has no further prime below 315, and its variable x height and all preceding exterior bases exceed 315; the displayed list follows by direct divisibility.

For any positive a,b, put N=Pq^a r^b. Deficiency of Pq, primality of q and the fact that T is odd composite give q≥T+2. Put k=q−T and δ=6(k+1)=6q−S>0. Suppose in addition r>315q; this automatically lies in the wide-separation region. Then **no subset of proper divisors of N has sum in**

    (309q+S, 315q).                                      (1)

Indeed, q is much larger than 315, so q²>315q; r>315q. Every divisor ≤315q has exterior q- and r-exponents respectively either (0,0) or (1,0). The entire unit-row mass is S. Any q-row divisor whose P-factor is at least 315 is at least 315q; all remaining q-row divisors together total 309q. This proves (1) without assuming the proper-center theorem or restricting the heights a,b. Its exact number of integer points is δ−1. The gap is intrinsic to all literal divisors, not merely a gap left by a particular interval construction. If the actual positive E lies in (1), N is weird, by the standard equivalence between representing E using proper divisors and representing N by their complement.

## Singletons: one possible true excess in the gap

For a=b=1, the same actual excess satisfies

    E=S(q+1)−δr,        δ=6q−S,
    315q−(309q+S)=δ.

Put L=309q+S and let v be the least nonnegative residue of S(q+1)−L modulo δ. If E lies in the intrinsic gap, then v cannot vanish and necessarily

    E=L+v,    r=[S(q+1)−L−v]/δ.                         (2)

Conversely, for any physical prime pair satisfying the stated hypotheses and r>315q, if v>0 and its r equals the integer in (2), then the actual E is in (1) and N is weird. The quotient is integral by construction; positivity, primality, q<r, the deficient deletions and every first-failure hypothesis still require checking. Since δ is a multiple of 6, this congruence automatically makes E a multiple of 6; the inherited E≡6 mod 12 imposes the additional exact condition on the single candidate L+v. The formula does not force the actual E into the gap and does not prove that any P or prime pair exists.

Thus an attempt to extend the d=18/d=30 interval coverage all the way through qS cannot work in this subregion: the uncovered interval is genuinely unrepresentable. The issue is the fixed-core jump 309→315 together with 6q>S; replacing the proper center by the complementary full-divisor center cannot bridge it. For r≤315q, r-row divisors may intervene and this argument supplies no gap. For other heights, (1) remains valid but the singleton congruence (2) does not automatically transfer.

## A direct floor formula

The director observed that the singleton candidate has an especially simple exact form. Set A=q(S−309), and write A=δm+v with 0≤v<δ. Since S is divisible by 6 and q is odd, A is odd and divisible by 3. Since δ is a multiple of 6, necessarily v≡3 (mod 6). In particular v is never zero. Hence every formal P,q slice determines exactly one candidate in the open integer gap,

    r = floor(q(S−309)/δ),    E = 309q+S+v,    v = q(S−309) mod δ.

The candidate's E is automatically a positive multiple of 6 and falls in the exact gap, but q and r must still be fresh primes and the actual physical P and every inherited deletion condition must hold. Thus this is a compact constructive search criterion and not a claimed odd weird number. The additional inherited condition E≡6 (mod 12) is equivalent to r being odd: T=P/3 is odd, so S=6(T−1) is divisible by 12, while δ=6(q−T+1) is 6 modulo 12. From E=S(q+1)−δr, E≡−6r (mod 12). Thus a candidate prime r>315q automatically passes this congruence.

Finite core arithmetic is checked by `check-d6-physical-gap-terra.py`; it does not verify the first-failure hypotheses, existence, or primality of an unknown pair.
