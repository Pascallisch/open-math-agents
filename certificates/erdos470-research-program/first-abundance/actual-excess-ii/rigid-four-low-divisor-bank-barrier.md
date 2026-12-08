# Complete physical divisor-bank barrier in the rigid four-block lane

8 December 2026, Nonexistence II. This compares the actual-excess strategy with R366's two-row theorem and low-menu iff (`threehundredsixtysixth/two-row-short-translates.md`). R366's stronger two-hole G-core characterization precedes this observation. The calculation below needs only an odd deficiency-six core and the explicit rigid shapes, not the two-hole property; no external novelty is claimed. The rigid shapes and terminal bounds are prior Thing 2 inputs and are not reproved here.

**General low-bank lemma.** Let N=PQ be odd, gcd(P,Q)=1, P>1, and σ(P)=2P−6. Suppose the actual excess E=σ(N)−2N is positive, E>2P−6, and every prime divisor v of Q with v≤E obeys

    2v>E,    3v>E,    v²>E,
    E−v ∈ {P+2, P−2, P−4, P−8}.                         (1)

Then N is weird. This statement is conditional; it does not assert that such N exists.

Indeed the total mass of all divisors of P is σ(P)=2P−6<E. Every divisor of N that is at most E is either a divisor of P or a single exterior prime v: any two exterior prime factors multiply to at least v²>E for their smaller factor; any nonunit core factor multiplying v is at least 3v>E; and an exterior prime larger than E is unavailable. Also two distinct eligible exterior primes cannot be selected together, since each exceeds E/2. Thus E is representable only as v plus a subset sum of P-divisors.

The proper P-divisors have total P−6. Consequently P−2 and P−4 exceed that total but lie below P, so neither is attainable. A representation of P−8 by proper P-divisors would, on complementing within that bank, represent 2; every divisor is odd and the only divisor 1 occurs once, so 2 is impossible. A representation of P+2 either omits P, exceeding the bank mass, or uses P and represents the impossible residual 2. Hence no target in (1) is attainable and E has no proper-divisor representation. The standard complement identity between an excess representation and a semiperfect representation finishes the proof. Properness is automatic: all affordable divisors are <N, and no N coin appears.

**Application to the four rigid shapes.** In the prior setup let r=P+d, q=r+α, s=r+β, terminal t>E, and E=P+r+j=2P+d+j. The four permitted (α,β,j) are (2,6,−2), (4,6,2), (4,10,2), (6,10,2). The prior mod-36 restriction plus exclusion of E=2P give d+j≥24 and therefore d≥22. With P≥1155, all of r,q,s exceed E/2, all satisfy 3v>E and v²>E; the last exterior prime t and its multiples exceed E. The only three relevant residuals are

    E−r=P+j,    E−q=P+j−α,    E−s=P+j−β.

Across the four shapes they all belong to the four forced holes in (1). The lemma therefore shows that the **entire** actual proper-divisor bank misses E, regardless of the three heights, terminal height, accepted-core rank or other core divisors. The cubic estimate strengthens the lower bound on d but does not open an affordable extra row: increasing d preserves these residuals and the inequalities in (1).

This is an obstruction to the additive proof route, not a proof that a compatible abundant input exists or a resolution of the odd weird problem. It is consistent with R366: that work proves a low-menu iff under the extra two-hole G-core hypothesis, while the present forced-hole implication applies to every odd core with σ(P)=2P−6. To make further progress in this rigid low lane one must challenge existence or derive additional arithmetic restrictions, rather than add more literal rows below the same E.
