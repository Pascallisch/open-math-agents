# Unbounded terminal powers by a finite carry graph

Director, following Duet checkpoint 24 and the first-power interval extension. Team Nonexistence independently checked the graph, the fixed-anchor permanence proof and all five applications of its arithmetic conditions. This study concerns proper-divisor subset sums of Hq^k for fixed H and a prime q∤H, and uniformity in k. It is not a verdict on any proposed odd weird number.

Put M=σ(H), s=M−H, Y equal to the set of all divisor subsums of H (allowing H), and P equal to the proper-divisor subsums. The **exact** proper-divisor subsums at height k are

    P_k = Y + qY + ⋯ + q^(k−1)Y + q^k P.

The layer sets of actual divisors are disjoint since q∤H. Set C=⌊M/(q−1)⌋. In the base-q addition, all possible selection carries are at most C, since ⌊(M+C)/q⌋=C. After reading a target digit c from low to high, an old carry i can go to a new carry j exactly when c+qj−i∈Y. The full subset of reachable carries, not only its maximum, is stored.

To decide whether two missing sums at a fixed distance d occur anywhere at any height k≥1 (take 1≤d<q), maintain two reachable-carry sets for x and x+d, plus the digit-addition carry t for adding d and the capacity carry z for using all M at each low layer. Start both sets at {0}, t=d and z=0. At a digit c of x, the digit of x+d is e=(c+t) mod q and the new t is ⌊(c+t)/q⌋. The capacity digit is m=(M+z) mod q and the next z is ⌊(M+z)/q⌋. Track the order of the lower digits of x+d relative to the lower digits of the capacity, overwriting the comparison on a more significant difference. If the current top quotient of x is v, capacity is respected exactly when v+t<s+z, or equality holds and the lower comparison is ≤. The target representations at the top exist exactly when one of v−i (first carry set) and v+t−j (second carry set) belongs to P, respectively. A missing pair is therefore equivalent to a first reachable positive-length state for which both tests fail for an admissible v≥0. Conversely every such state gives literal missing integers and an actual height. The graph is finite, including at arbitrary k, so a complete graph traversal is an exact certificate.

Two distinct exact implementations are included. Interval compression uses all changes of transition membership or comparison to group equivalent input digits. The independent all-digit replay encodes every digit as a bit in a length-q bitset and performs no interval compression. Small truncated direct subset-sum controls include examples where the first missing pair is not at height one. [Compressed code](layer-automaton.py), [all-digit cross-check](check-all-digits.py), [736 direct finite checks](check-small.out).

## Near-cap result for H=906465

Here s=786975 and the previous cap was W=s−183=786792. For every prime in [s−230,s] (16 primes), at **every** k≥1, no two missing proper-divisor subsums of Hq^k have distance 1 or 2. Thus the missing sums are 3-separated throughout the whole range, not just in a low sample. The first odd prime above s is 786979, and the first power already has adjacent holes. Both computations check all 19 primes in [s−230,s+60), no exponent cap. No claim is made that absence of adjacent holes for an arbitrary Hq propagates by itself. For instance H=3,q=5 first develops adjacent missing sums at k=2.

## A sufficient condition to preserve the same short anchor at every power

Suppose Y hits every residue mod q and P_1 contains [F,S_1−F], where S_k is the total proper-divisor sum of Hq^k and S_k=M+qS_(k−1). Assume

    S_1−F ≥ q(F+C)−1,        q(S_1−2F+2) ≥ M+1.

Then [F,S_k−F]⊆P_k at every k≥1. Induct using P_k=Y+qP_(k−1). For x=qv+c, 0≤c<q, choose some c+qj∈Y. Necessarily 0≤j≤C. Thus if F+C≤v≤S_(k−1)−F, then v−j is in the previous center. This gives an interval starting at q(F+C) and reaching at least the discrete midpoint by the second assumption, which persists when S_(k−1) grows. All points from F through q(F+C)−1 already have representations in P_1, whose divisor set is included at every higher height. Reflection about S_k/2 now gives the complete center. If F<q, below F subset sums can only use divisors of H, so the holes in this low fringe are also unchanged.

For H=906465, the first-power replay proves the old entire center [92,S_1−92] for the five **over-cap** primes 786803, 786823, 786833, 786859 and 786881. The old three-layer inequalities prove Y hits every residue, and both new displayed bounds hold by direct integer arithmetic. Thus these five genuinely cross the old cap at **any exponent** without changing the center anchor F=92 or the eight low holes. For the other measured over-cap primes ≤s, 3-separation is proved at all heights, but a usable replacement anchor has not been proved uniformly. This is a concrete repair of some former first failures, not all later jumps.

## A separate automaton for the exact true excess

The same carry formalism gives a finite exact exponent decision with no need to estimate subset-sum density. For fixed H,q, the actual excess at height k is

    E_k=(M−2H)q^k+M(1+q+⋯+q^(k−1)).

The digits on low levels are exactly the capacity digits above. Only one reachable-carry set and the capacity carry z are needed. At the top the canonical quotient is M−2H+z, and a representation of E_k exists just when that quotient minus some reachable carry belongs to P. To distinguish E=0 from E>0, in the possible case that the top quotient is zero, store one additional bit recording whether a low digit has been nonzero. This deterministic state path is eventually periodic and can be exhausted until the first recurrence; the finite graph both decides and records all height classes. [Exact-state replay](decide-excess-heights.py) reproduces the even control H=14, q=5 (weird only at height one) along with direct finite controls. This does not restrict q, replace primality, or constitute a criterion at varying H. It uses the excess complement identity, not the separate terminal-prime lemma under blind review.
