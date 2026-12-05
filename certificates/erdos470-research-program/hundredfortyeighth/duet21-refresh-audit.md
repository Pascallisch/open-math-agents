# Independent audit of checkpoint 21 stage refresh

For an odd deficient H with s=σ(H)−H, proper-sum center [F,s−F], and proper-sum maximum gap ≤2, let p be a fresh odd prime. If 2p≤s−2F+1 and (p+1)s−2F+1≥H, then every H p^a inherits the same center radius F and proper-sum gap ≤2. The coin sets decompose exactly as

    P(Hp^a)=P(Hp^{a−1}) + p^a P(H) + {0,Hp^{a−1}}.

Here the final brace is the separately available full-previous-core coin, and the other two terms use distinct proper divisor coins. Write s_prev for the proper divisor sum of Hp^{a−1}; it is ≥p^{a−1}s. The interval of P(Hp^{a−1}) has width ≥p^{a−1}(s−2F+1), so translations by p^aP(H) join. The full-previous-core coin then fits since the current width is ≥p^{a−1}((p+1)s−2F+1)≥Hp^{a−1}. The low sums from P(H) remain available, while the new center and reflection complete the gap ≤2 assertion. Thus one may refresh both center and full proper mass after each complete prime-power block; there is no adjacent-prime ratio requirement.

Apply this to H=906465 times previously processed fresh blocks, with F=92. Index monotonicity gives s(H)/H≥786975/906465, so for p≥3 the full-core coin inequality is automatic. The permissible next prime is 2p≤s(H)−183. This refreshed threshold is larger than Duet 21's proper-906465-row threshold 2p≤786975σ(B_j)−183 by 906465(σ(B_j)−B_j), which is nonnegative. The resulting 53 bound below pertains to the first failure of this later-or-equal refreshed chain, not necessarily to the first failure of the original chain.

A first nondeficient processed prefix is semiperfect. If it is perfect this is immediate; if positive-excess, gcd(2·906465,σ(906465))=210 makes its E≥210>92. At the exact one-prime crossing, E≤σ(previous core)≤s(prefix)−92, so the inherited center represents E. Semiperfection lifts to a multiple. Hence a weird completion must first fail the refreshed test at a deficient H. Put d=H,D=2d−σ(d). Then D is a positive multiple of 210 and D/d≤119490/906465. If p is the first failure and t the number of remaining distinct bases, abundance and saturation give Σ_{tail}1/q>D/(2d), hence t>pD/(2d)>D(d−D−183)/(4d).

The last expression increases in D in the feasible range D/d≤119490/906465<1/2−183/(2d). Thus it is at least its value at D=210, namely 210(d−393)/(4d)≥210(906465−393)/(4·906465)=52.4772385..., and t≥53. This is an all-exponent necessary condition, not an unrestricted exclusion. The earlier Duet bound of 49 is at its own proper-row chain failure; the stronger 53 count follows after additionally adjoining the full previous-core coin at every step.

Checkpoint 21's exact decomposition is sound: the full-Y choices correspond to a subset of the proper divisors of B, so the full-Y coin at scale B is excluded. Its informal phrase “any set of divisors of B except one containing B” should be read as “any subset not containing B”; otherwise it is ambiguous. The signed checkpoint was read from the local duet21-primary copy; no external action was used.
