# Second dense shell: absorption and the intervening target gap

Consider an odd strictly primitive abundant N. Suppose a first unitary dense shell M₁ at scale Y≥10, with g₁=5Y³ and S₁=s(M₁), has been folded over a coprime prefix B₁ to certify

    [g₁,W₁−g₁],    W₁=σ(B₁)S₁.

Suppose a second unitary dense shell M₂ is supported on all relevant complete blocks in [Z,2Z), disjoint from M₁, with Z≥10. Let B₂ be the complete product of input blocks with bases below Z. Thus B₂ may contain M₁ and earlier folded blocks; if some such block has a base in [Z,2Z), it belongs to M₂ instead. The second shell's S₂=s(M₂), g₂=5Z³ obey S₂≥Z^99/2≥(Z+2)g₂. Every prime base of B₂ is less than Z, so the proper-M₂ rows fold over all B₂ divisors, at arbitrary exponents, to give

    [g₂,W₂−g₂],    W₂=σ(B₂)S₂.

These are actual proper-divisor sums of N. Thus if E belongs to either interval, N is semiperfect. If additionally g₂≤W₁−g₁+1, the two intervals touch or overlap and their union covers [g₁,max(W₁−g₁,W₂−g₂)]. This condition is checkable and makes no claim about how E is distributed.

However the standard certificates alone cannot bridge a first-fold failure followed by a later dense shell. Let q₁ be the first unfurled prime, so q₁g₁>W₁−2g₁+1. Dense-shell size gives W₁≥Y^99/2>4g₁, so q₁>W₁/(2g₁). If every base in M₂ is at least q₁, then 2Z≥q₁ and Z>W₁/(4g₁). Consequently

    g₂=5Z³ > 5W₁³/(64g₁³) > W₁,

because W₁²≥Y^198/4>64g₁³/5 for Y≥10. Thus [g₁,W₁−g₁] and [g₂,W₂−g₂] are necessarily disjoint. This is a barrier to overlapping these particular guaranteed intervals, not proof of a gap in the full divisor-subset sums: cross-shell coins or an independent bound on the actual E could still bridge it. A condition such as E≥g₂ and E≤W₂−g₂ remains sufficient, but neither endpoint follows from the shell counts alone when larger unfurled blocks remain.

The proper-shell interval and coprime row fold are the existing results credited in `dense-dyadic-divisors.md` and `last-dense-shell.md`. This note only records the second-shell absorption criterion and checks the failure of the naive overlap step. It imposes no rank or exponent bound and does not claim an odd weird example.
