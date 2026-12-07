# A prime-extension generator and a finite q-window for intrinsic gaps

Team Existence, 7 December 2026. This is a symbolic construction strategy for the director's generalized intrinsic-gap criterion, not a physical witness or an enumeration of cores. Nonexistence I independently handles core obstructions and bounded small-core controls; no such control is duplicated here. The original fixed-core gap is due to Nonexistence I and its generalized criterion to the director.

Let H be odd deficient, S₀=σ(H), d₀=2H−S₀>0, and let α<β be consecutive attainable subset sums of the full distinct divisors of H, with k=β−α>0. If a fresh prime t>β is adjoined, every newly introduced divisor of P=Ht is at least t>β. Therefore the exact attainable subset sums below and at β, and in particular the gap (α,β), are unchanged. The true deficiency of P is

    d(P)=d₀t−S₀.

Consequently the new core has the needed gap width d(P)=k **if and only if**

    t=(S₀+k)/d₀                                          (1)

is an integer fresh prime greater than β. This is a unique exact quotient test per prescribed H and gap, with no prime sweep. It neither guarantees a suitable q,r nor proves that such a t exists. A preceding prime power t^a (a≥1) has the exact equivalent equation

    [d₀(t−1)−S₀]t^a = k(t−1)−S₀,                        (2)

again assuming t>β and freshness. If β≥2H/d₀ and k≤d₀, no such positive-height t-block can work: t>2H/d₀ makes its deficiency strictly larger than d₀ at every height.

For a check, take H=315, whose divisors below 315 sum to 309 and whose divisor 315 gives the gap (309,315). Here k=d₀=6 and (1) gives t=105, composite and below β. Since β=315>2H/d₀=105, (2) cannot be solved at any height by a fresh prime t>315 either. This checks one symbolic lane only; adding a smaller prime can change the gap and is outside the test.

Now suppose some actual odd P has S=σ(P), d=2P−S>0 and consecutive full-divisor subset sums α<β with β−α=d. The generalized criterion takes fresh odd primes q,r with q>β, dq−S>0, r>βq, a nonzero remainder v, and

    r=floor[q(S−α)/(dq−S)].

A useful **necessary finite interval** for q follows immediately. Since the floor exceeds βq, q(S−α)/(dq−S)>βq, so

    S/d < q < [S(β+1)−α]/(βd)
               ≤ (S/d)(1+1/β).                           (3)

Also q>β, gcd(qr,P)=1 and q,r prime must be checked literally. For odd P and q, δ=dq−S is even, hence δ≥2; this is a general arithmetic fact, not an assumption that d is even. The remainder v can vanish in general and must be checked. Exact primality exclusion of this finite q interval would exclude the criterion for that particular core, not the existence of odd weird numbers outside it.

After a candidate P,q is supplied, evaluate r by integer division, verify the nonzero remainder and both freshness conditions, then use the actual divisor-sum gap on the same P to check N=Pqr. No candidate P,q,r is produced here. The independent bounded control and additional general obstructions belong to Nonexistence I and should retain that attribution when filed.
