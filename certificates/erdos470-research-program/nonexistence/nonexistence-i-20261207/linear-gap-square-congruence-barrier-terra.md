# Linear gaps survive the square-unit congruence relaxation

Terra Nonexistence I, 8 December 2026. This examines the same Δ=E−2P in the R365 reciprocal band and the director's all-even square-exterior Jacobi restriction, independently checked in `exterior-square-jacobi-audit-terra.md`. It is a limitation on a proposed route to a sublinear upper bound, not a physical infinite survivor family or an odd-weird construction. The exact accepted core may have unknown support and rank. Independent review pending.

Let T be any **actual** accepted solution 385T−384σ(T)=1, with P=1155T and K=385T−1=384σ(T). Write

    K=2^ν k,   k odd;       ν≥7,   3|k.

Choose the following formal offset variable, depending on this very K:

    b=8k−1,      Δ=6(b−1)=48k−12.                       (1)

Then b≡23 mod24 and gcd(b,K)=1. The number −K−b=1−(2^ν+8)k is 1 modulo 8 and is 1 modulo k. Every odd 2-adic unit congruent to 1 mod8 is a square modulo 2^(ν+1); the residue 1 is a square modulo k. CRT therefore yields an integer z coprime to K with

    z²≡−K−b (mod 2K),     gcd(z,6)=1.                    (2)

Thus a square-unit R=z² satisfies not only R≡−b modK but also the stronger all-even parity congruence R≡−K−b mod2K from `first-abundance/actual-excess-ii/exterior-square-offset-audit.md`. In particular it passes the necessary Jacobi restriction (−K/b)=−1. This construction does not assert that R has the four prescribed exterior bases or that the actual excess of PR equals 6(K+b).

The same formal Δ obeys

    Δ/P=(16−4/k)/(2^ν+1/k)<16/2^ν≤1/8<ρ,
    ρ=(√37−5)/6.

If an unbounded family of accepted solutions T with a fixed ν exists, k→∞ and this ratio tends to the strictly positive constant 16/2^ν; the formal Δ also eventually exceeds (P/196608)^(1/3). Thus the accepted-core deletion conditions, the R365 linear band, the cubic lower bound and even the full all-even **congruence** admit linear formal gaps along any such hypothetical family. This is a conditional non-implication: the existence of an unbounded accepted-core family at fixed ν is not known, and the four-prime shape, primality and exact same-E equation have not been constructed. Core-only inequalities may still eliminate that hypothetical subfamily by some additional argument.

## A physical local control on the known core

For the genuine accepted seed T=547·1291, F(T)=385T−384σ(T)=1. Here

    P=815634435,  K=271878144=2¹¹·132753,
    b=1062023=41·25903,  Δ=6372132,
    Δ/P=2124044/271878145 <1/8.

The prime z=40221557 is coprime to P and satisfies z²≡−K−b mod2K. Thus R=z² is a literal all-even, coprime exterior and the actual integer PR is abundant. Its actual E and the formal target E₀=2P+Δ are nevertheless

    E(PR)=55905533341944618,   E₀=1637641002,
    E(PR)−E₀=12K·17135597.

The physical divisor sum therefore passes the same modulus that the formal E₀ would impose, while emphatically failing E=E₀. This control has only one exterior block, z is below P, and the input is not claimed strictly primitive or weird. It shows why congruence or Jacobi compatibility cannot be substituted for the exact actual-excess equation or the rigid four-base geometry.

The finite checker `check-linear-gap-square-congruence-terra.py` verifies the seed, the prime z by trial division, the square congruence, the two excesses and their difference. It does not prove an infinite family of accepted cores or any prime gap assertion.
