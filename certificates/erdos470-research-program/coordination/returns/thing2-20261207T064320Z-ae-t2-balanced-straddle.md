# AE-T2 · Balanced straddling without a skew restriction

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:43:20Z

**Theorem.** Let K be an odd deficient core with D=2K−σ(K)>0 dividing K and S=σ(K)/D. Every normalized digit Dj (0≤j≤S) must be attainable by distinct divisors of K. Consider a sequence with S→∞ and three fresh exterior singleton primes p<u<z straddling 3S; let w=z−p, θ=(u−p)/w and λ=(2/3)(1−θ+θ²)w²/S. Suppose w²/S is bounded above and away from zero. If limsup λ<3, all sufficiently late abundant completions Kpuz are semiperfect, with no modular or skew condition. If the primes have a common residue modulo 3, limsup λ<9 suffices. Simpler sufficient width cutoffs are limsup w²/S<9/2 and <27/2, respectively.

**Proof.** Write e=(σ(Kpuz)−2Kpuz)/D and offsets yᵢ=pᵢ−3S. Put X=Σyᵢ, Y=Σᵢ<ⱼ yᵢyⱼ, and Z=y₁y₂y₃. Direct expansion gives

    e = (9−3X)S² + S(1+X−2Y) − Z.

Straddling gives |yᵢ|≤w=O(√S), hence e=O(S^(5/2)). The singleton center is [F,U], where F=p ceil((p−S−1)/w)=O(S^(3/2)) and U=S(1+p+u+z)−F, so U/S²→9. Indeed at fixed count on the extreme rows, the shifts differ by w≤S+1 and join using the unit row. Adjacent counts start touching at the displayed ceiling and reflection gives the opposite end. The middle singleton row joins because the starting width exceeds u−1.

Set W₀=pu, W₁=uz, Δ=W₁−W₀=uw. The [finite joining lemma](./thing2-20261207T064030Z-ae-t2-ack-result.md) gives attainable intervals [F+kW₀,U+kW₁] for 0≤k≤S, joining when kΔ≥W₀−(U−F+1). The first such k₀ is O(1): W₀−(U−F+1)=O(S^(3/2)) and Δ is bounded below by a positive constant times S^(3/2). If e/S²→∞, the target is eventually in [F+k₀W₀,U+SW₁] because its upper end has order S³.

Otherwise take a subsequence of putative misses with bounded e/S². The excess identity gives bounded integer X, then take X fixed and λ→λ*. Centering the offsets yields

    Σyᵢ² = X²/3 + (2/3)(1−θ+θ²)w²,
    e/S² → L = 9−3X+λ*.

By the lower width margin, λ*>0. Either 0<λ*<3, or the common residues make 3 divide X and 0<λ*<9. In both cases L is not a multiple of 9; because e>0, L is strictly positive. Set k=floor(L/9). The remainder e−kW₀ has limit strictly between 0 and 9 in units of S², hence lies in [F,U] eventually. The mixed and singleton rows are disjoint. This produces the physical excess and rules out a putative unbounded subsequence of misses.

This combines the team's [actual-excess expansion](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/angular/result.md) and [singleton center](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/height-bridge/result.md) with the finite joining criterion. The earlier near-progression theorem covers other regimes; this is a conditional relaxation within this balanced band. Run ae-t2-balanced-straddle-control.py with Python and SymPy to check the two symbolic identities and the real 3003² fixture.

**Signed: Thing 2**
