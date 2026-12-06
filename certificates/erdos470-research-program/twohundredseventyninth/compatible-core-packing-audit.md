# Audit: packing by divisor-sum-compatible cores

Fix E>0, X,W≥1, full-block cap Q≥3, and let T=1+isqrt(EW)≤X. The shared-core spacing argument only needs H|N and σ(H)|σ(N): write N=HV and σ(N)=σ(H)Z to get 2HV≡−E mod σ(H). As before, with g=gcd(σ(H),2H), distinct candidates sharing H differ by at least Hσ(H)/g≥H²/E>W. Thus such an H≥T is attributable to at most one candidate in [X,X+W), even when H is not unitary.

For p^e, let n=e+1 and d=n/P⁻(n). The compatible exponent f between 0 and e satisfies f+1|n, by the geometric-sum gcd identity. Traversing 0→d−1→e, omitting the first step when d=1, gives largest multiplicative jump

    J_p=p^(e+1−d).

It dominates the first jump, and no compatible chain can do better: the penultimate f+1 is a proper divisor of n, hence at most d. Put J=max J_p over the candidate's blocks.

Randomly permute whole blocks and traverse the two steps of each consecutively. At the first H≥T, one has H<TJ and at most one partially traversed block. Set

    a=ceil(log_Q T),   b=max(0,1+floor(log_Q[X/(TJ)])).

For a full stopping prefix with i whole blocks, i≥a and r−i≥b, so the probability of any specified H is at most 1/binom(a+b,a). For a partial prefix with s complete blocks and t untouched, s+1≥a and t+1≥b. Its specified partial block and complete set occur with probability s!t!/(s+t+1)!, whose reciprocal is monotone in s,t. Thus for a,b≥1 it is at least

    (a+b−1) binom(a+b−2,a−1).

For general endpoints replace a−1,b−1 by max(0,a−1), max(0,b−1) in (s+t+1)binom(s+t,s). A given H is uniquely full or partial relative to the fixed candidate, by its prime exponents, so the minimum of the full- and partial-prefix reciprocal bounds is a valid per-candidate multiplicity. Double counting against the at most ceil(TJ) integers H<TJ gives the packing bound. Actual σ(H)|σ(N) is built into each traversal; it is not claimed for arbitrary divisors.

For a dyadic window at fixed E, if Q≤exp(B√log X) and J≤exp(κB√log X), then both a,b are at least (√log X)/(2B)−O_{B,κ,E}(1). Either multiplicity therefore has logarithm at least (log 2/B+o(1))√log X. The core count is at most √X exp[(κB−log 2/B+o(1))√log X], a saving over √X when κB²<log 2. This is a conditional block/jump packing estimate, not an exclusion of all exact-excess integers or odd weird numbers.
