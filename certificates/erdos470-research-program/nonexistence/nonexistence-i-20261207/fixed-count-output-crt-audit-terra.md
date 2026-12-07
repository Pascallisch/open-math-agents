# Director's fixed-count output CRT: independent arithmetic audit

7 December 2026. The director supplied the fixed-count congruence synthesis; this checks its algebra and compatibility with exact odd output valuations and omissions. The progression coloring and primitive crossing are prior project inputs (`nonexistence/primitive-congruences.md`, `nonexistence/coprime-extension.md`); the simultaneous dense-shell semiperfect construction is separately being audited. No such semiperfect witness is independently established in this note.

Let M=2^v M₀, M₀ odd. Let S,T be disjoint finite sets of odd primes, with required positive L_ℓ at ℓ∈S and required omission at t∈T. Choose a seed prime p by the mutually compatible conditions

    p≡ℓ^{L_ℓ}−1 (mod ℓ^{L_ℓ+1})  for ℓ∈S,
    p≡1 (mod t)                    for t∈T,
    p≡−1 (mod 2^v).

For v≤1 the last condition is just oddness. All specified residues are units and the prime-power moduli are coprime, so CRT and Dirichlet permit p arbitrarily large. Choose all other distinct singleton primes r≡1 modulo the common multiple of M and the primes in S∪T. If R is the total number of blocks, then for every ℓ∈S, v_ℓσ(K)=L_ℓ, and every t∈T is omitted from σ(K). These statements do not require any comparison between L_ℓ and v_ℓ(M).

The count condition

    R≡2 (mod ord_{M₀}(2)),   R≥v

implies σ(K)≡2(p+1) and K≡p modulo M₀, hence E(K)=σ(K)−2K≡2 mod M₀. Also 2^v|σ(K) and K≡p≡−1 mod2^v, so E(K)≡2 mod2^v. When M₀=1 take the order to be 1. This remains valid when a prescribed output valuation is smaller than, equal to, or larger than the corresponding exponent of M; in particular no assumption that σ(K) vanishes mod M₀ is needed.

The arithmetic is compatible with the director's earlier 2-adic actual-excess amplification. Choose H≥max(2,v+1), refine the seed condition to p≡−1−2^(H−1) mod2^H and the tail conditions to r≡1 mod2^H, and choose the rank R also sufficiently large. The seed has v₂(p+1)=H−1; two tail blocks already ensure v₂σ(K)≥H+1. Consequently

    E(K)≡2+2^H (mod 2^(H+1)),  so E(K)≥2+2^H

for positive E. The count R can simultaneously be required to lie in the displayed fixed residue class. This is only a compatibility statement at the congruence level: producing a single strictly primitive abundant, globally coprime and semiperfect input with all these properties additionally requires the separately audited fixed-count/dense-shell crossing and an actual proper-divisor representation. The 2-adic argument alone supplies no such representation.

A concrete two-block control exercises both inequalities between required output and modulus valuations as well as omission at a modulus prime. Take M=3²·5·7³=15435, p=349 and r=30871≡1 mod M, both prime. Then R=2,

    K=10773979,  σK=10805200,  gcd(K,σK)=1,
    v₃σK=0,  v₅σK=2>v₅(M)=1,  v₇σK=1<v₇(M)=3,
    E(K)=−10742758≡2 mod M.

This is a literal deficient two-block arithmetic control. It does not exhibit the primitive-abundant crossing or semiperfection.
