# Fixed-core marked-index limits and the true excess

7 December 2026. The fixed-rank finiteness and explicit rank-only separation are classical Dickson-type results and already appear in `fixed-shift-bounded-rank.md`, with the Pomerance fixed-shift exception and source links recorded there. This note reconstructs the requested fixed-core limit classification and relates it to that existing quantitative result. It is self-checked, with independent review outstanding.

Let K be fixed, odd and deficient, and let T run over products of at most r distinct fresh odd prime powers, with gcd(K,T)=1. Fix r≥1 and put X=2K/σ(K). The following statements classify all limits of I(T) that can equal X; no assumption on the spacing or exponents is made.

Pass to a subsequence of any convergent sequence of T, ordering the at most r bases. Each base either stabilizes or tends to infinity. For each stabilized base, pass again so its exponent stabilizes at a positive finite value or tends to infinity. The escaping bases contribute index tending to one, independently of their heights. Write A for the product of the stabilized finite blocks and P for the set of stabilized bases with exponents tending to infinity. Then the putative equality limit is exactly

    I(A)∏_{p∈P} p/(p−1) = 2K/σ(K).                             (1)

The three supports K,A,P are pairwise coprime. If P is nonempty, take its largest prime ℓ. Clearing denominators in (1) gives

    σ(KA)∏_{p∈P}p = 2KA∏_{p∈P}(p−1).

The left side is divisible by ℓ, while the right is not: ℓ is odd, ℓ∤KA and every p−1<ℓ. Thus P must be empty. Equality occurs precisely when the finite frozen product H=KA is an odd perfect number.

Conversely, if some such H exists, holding its finite marked blocks fixed gives the equality value. If fewer than r marked bases were used, adjoining fresh odd primes tending to infinity gives a nonconstant sequence of marked indices approaching X from above. If all r slots are frozen in the classified subsequence, that subsequence is eventually constant; alternating among distinct perfect extensions is a separate formal possibility. An escaping-base construction requires an additional slot. No such odd perfect H is asserted to exist. For odd strictly primitive abundant inputs neither behavior is allowed: a perfect H with escaping factors would be a perfect proper divisor, and H itself is not abundant. Thus no equality-limit sequence exists in that class.

Oddness is substantive for the saturated-prime step: I(2^a)→2 as a→∞ provides an even saturated control. Freshness is also essential; without gcd(K,T)=1 the displayed multiplicative equation need not hold.

## Effective rank-only consequence at the actual E

Every odd weird number has no perfect divisor, because every multiple of a perfect number is semiperfect. For N=KT as above that is weird, let R=ω(K)+ω(T), and set

    m_R=2^{R+3}(R+1),    M_R=m_R^{4^R}.

The prior rank-only rational separation gives |I(N)−2|≥1/M_R. Therefore at the **actual** E=σ(N)−2N,

    N/E≤M_R,      T≤E M_R/K.                                    (2)

For each full prime-power block p^a||N, strict primitive deletion gives σ(p^a)<σ(N)/E=1+2N/E. Hence

    σ(p^a)<1+2M_R.                                              (3)

In the normalized core case E=De, (2) becomes T≤De M_R/K. These statements hold at any prime spread, including sparse tails, and do not require normalized divisor coverage. They are not uniform over unbounded R and do not exclude the general problem. The explicit m_R bound is a prior result, not a claimed new quantitative finiteness theorem.

For strictly primitive abundant N, independently of weirdness, the same bound applies: N itself is not perfect, and a perfect proper divisor would violate strict primitivity. If one only assumes abundance, a perfect proper divisor must be treated separately.

## The perfect branch at the same excess

If an odd perfect H is a unitary divisor of N=HV, gcd(H,V)=1, then

    E=2H(σ(V)−V).                                               (4)

Consequently 2H|E. For a single fresh singleton V=q, the actual E equals 2H for every q, while I(N) approaches two. This is the classical fixed-shift perfect-divisor exception; the numbers are semiperfect and never primitive. At actual E=2, (4) is impossible for any perfect H>1. For multiple escaping blocks the right-hand side of (4) can grow, so the mere limit E/N→0 does not exclude this branch at variable E. At E=2 the absence of an odd perfect divisor can also be derived without the unitary assumption by the earlier fixed-shift theorem.

The classification is exact for fixed K and a fixed number r of marked bases. If r grows, the subsequence extraction and M_R are not uniform, and unbounded-rank coprime primitive controls already show why a blanket extension to arbitrary rank would need an additional ingredient.
