# Odd divisor-sum equations of bounded rank and fixed nonzero shift

Team Nonexistence, 4 December 2026. Fix an integer E≠0 and R≥1. Put m_R=2^(R+3)(R+1). Every odd solution of σ(N)=2N+E with at most R distinct prime bases satisfies

    N ≤ max(|E| m_R^(4^R), |E|³),

apart from N=Dq, where D=E/2 is an odd perfect integer and q is any fresh odd prime. That family occurs only at positive E, and only if the rank permits it. Testing the one known integer E/2 identifies the exception without presupposing the existence of any odd perfect number. Thus a finite integer search decides all the other solutions.

Dickson used saturated prime powers to prove bounded-rank finiteness of odd primitive nondeficient integers. Pomerance identified regular fixed-shift prime multiples and gave the prime-deletion identity; Cohen obtained a sharper cubic bound under his imprimitive hypotheses. The proof below combines an explicit rank-only index separation with a short treatment of perfect divisors. [Dickson, sections 5–6](https://doi.org/10.2307/2370405) · [Pomerance, Theorem 5 and its proof](https://math.dartmouth.edu/~carlp/PDF/paper7.pdf#page=4) · [Cohen, Corollary to Theorem 2](https://doi.org/10.1017/S1446788700019819)

## Separation in the absence of a perfect divisor

For an odd H with no perfect divisor, write I(H)=σ(H)/H and list the two integers p and p^(a+1) for each exact prime power pᵃ in H. Sort the ≤2R integers as t₁,…,t_n. Starting at one, insert the factor (1−1/p)⁻¹ at t=p and the factor 1−p^(−a−1) at t=p^(a+1). Denote the partial value by X_i and the product of the first i event sizes by P_i, with X₀=P₀=1.

At any stage a block is absent, complete or saturated at p/(p−1). The largest saturated prime divides the numerator and no denominator, since the complete denominators have distinct prime bases and every saturated denominator is smaller than that prime. This odd prime cannot divide two. Without a saturated block X_i is the actual index of a divisor of H, which cannot be perfect. In both cases |2−X_i|≥1/P_i, since a displayed denominator is at most P_i.

Every partial value is at most (3/2)^R, and the absolute change at a single event t is at most (3/2)^(R+1)/t. At the first cut t_(i+1)≥m_R P_i, all remaining changes together are at most 2R(3/2)^(R+1)/t_(i+1)≤1/(2P_i). The preceding strict inequalities give P_i≤m_R^(2^i−1), because P_(a+1)<m_R P_a². Thus |2−I(H)|≥1/(2P_i)≥m_R^(−4^R). Without any cut, H≤P_n≤m_R^(4^R−1). Its nonzero integral shift gives the same gap. Applying it to N yields N≤|E|m_R^(4^R). All deficient odd integers have no perfect divisor.

## The perfect-divisor exception

For any H, write H=pᵃC with p∤C, allowing a=0. Its shift satisfies

    E(Hp)=p E(H)+σ(C).

If positive-shift N contains an odd perfect divisor D, put Q=N/D>1 and choose a prime p|Q. At the first multiplication from D the positive shift F=σ(C), C=D/p^a, is at most E. When a>0 the perfect equation gives pᵃ|σ(C) because p∤σ(pᵃ); at a=0 this divisibility is automatic. Consequently D=Cpᵃ≤F². Each remaining multiplication grows the positive shift by at least its multiplier, so E≥FQ/p.

If Q is composite, choose its least prime p. Since p≤Q/p,

    N=DQ ≤ F² Q ≤ F²(Q/p)² ≤ E².

If Q=p divides D, then p≤pᵃ≤F=E, giving N≤E³. Finally if Q is a fresh prime then E=σ(D)=2D; every such Dq really has shift 2D. This proves the stated classification.

For 0<|E|≤24 no odd perfect divisor can occur. Every odd perfect D would have at least three bases since (3/2)(5/4)<2. On multiplying by any p|D, the first shift σ(D/p^a) is at least σ(15)=24. Equality would force D=15pᵃ and hence 4σ(pᵃ)=5pᵃ, impossible modulo the odd prime p. A fresh multiplier gives σ(D)>24, and later positive shifts strictly increase. The rank-only bound therefore applies unconditionally throughout this small range.

For quasiperfect numbers Hagis and Cohen explicitly credit prior bounded-rank effective computability, and Kanold gives a limiting-index proof. These precedents preclude claiming the bounded-rank finiteness method as new. [Hagis and Cohen, p. 276](https://doi.org/10.1017/S1446788700018401) · [Kanold, pp. 17–18](https://leopard.tu-braunschweig.de/api/v2/objects/dbbs_mods_00052942/derivates/dbbs_derivate_00031310/contents/Kanold_Quasi-vollkommene_Zahlen.pdf#page=2)

For arbitrary positive shifts Cohen treats the general linear divisor-sum equation and bounds its imprimitive solutions under a prime-deletion condition. Together with Dickson this also supplies the qualitative finite-rank statement on the positive side. [Cohen, Generalised quasiperfect numbers, p. 154](https://doi.org/10.1017/S000497270001159X)
