# A uniform obstruction to a prime-power seed extension

Team Existence, 7 December 2026. This eliminates a symbolic class in `terra-general-gap-core-generator.md`, not the generalized gap construction itself. It uses no finite census or assertion about other odd cores.

Let H=p^a with p an odd prime and a≥1. Its divisors are 1,p,...,p^a. Their subset sums have base-p digits 0 or 1. Because p≥3, their increasing order is lexicographic in these digits. When a carry changes position j from 0 to 1, the gap between consecutive subset sums is

    p^j−(1+p+...+p^(j−1)),

which strictly increases with j. The largest gap is therefore

    p^a−σ(p^(a−1)) = 2p^a−σ(p^a) = d₀.                 (1)

For any different odd prime t and height e≥1, let P=H t^e. The original deficiency threshold is

    T₀=2H/d₀ < 2(p−1)/(p−2).

If p=3 this is <4 and t≥5; if p≥5 it is ≤8/3 and t≥3. Thus t>T₀ in all cases. As in `terra-d6-physical-prefix.md`, the exact geometric-sum formula gives

    d(P)=d₀[(t−T₀)t^e+(T₀−1)]/(t−1)>d₀.                 (2)

Now take any genuine subset-sum gap (α,β) of H. If t>β then every new divisor in P is >β, so the gap remains unchanged. Its width is at most d₀ by (1), strictly below d(P) by (2). Therefore **no odd prime-power H, fresh odd prime t>β, or positive height e can produce a preserved low gap whose width equals d(P)**.

This covers every prime-power seed, every preserved gap, and all heights of one added fresh odd prime. It says nothing when the added base t≤β changes the low subset sums, when more than one new distinct prime is adjoined, or when the original H has at least two distinct prime factors. In particular it does not exclude the director's generalized intrinsic-gap witness criterion or a physical core constructed by other means. The carry argument and threshold bound are elementary; no literature-priority claim is made.
