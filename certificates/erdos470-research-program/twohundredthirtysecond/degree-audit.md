# Audit: exterior quotient degrees at first abundance

Let an odd deficient fixed core H be coprime to P = ∏ p_i^{a_i}, let N = HP be abundant, and put λ = log(2/I(H)) > 0. Suppose I(N/q) < 2 for some q^a exactly dividing P. Since σ(q^a) = q σ(q^{a−1}) + 1,

    I(N) < 2 (1 + 1/[q σ(q^{a−1})]),
    0 < E/P < 2H/[q σ(q^{a−1})].

For a primitive abundant N this holds at each exterior base, so the largest denominator may be used. It is at least p = min p_i. At a squarefree first crossing, taking q as the last and largest fresh base recovers the bound E/P < 2H/q.

For each squarefree R dividing the radical of P with ω(R)=j≥1, the divisors hP/R, h|H, are distinct proper divisors of N. Their total over degree j is exactly P σ(H) e_j(1/p_i). In a proper-divisor subset summing to N, the omitted proper divisors total E, so its degree-j contribution is at least P σ(H)e_j − E. Each degree-j coin is at most HP/p^j. Thus the number of degree-j coins used is at least

    p^j [σ(H)e_j(1/p_i) − 2H/(q σ(q^{a−1}))]/H.

The right side is useful when positive; no claim is made that a representation must exist. In particular, this concerns representations of N, not indispensability of the same degrees in a representation of E.

Writing s = ∑1/p_i, abundance gives

    λ < log I(P) ≤ s/(1−1/p),  hence  s > (1−1/p)λ.

An ordered j-tuple of indices has collision weight at most binom(j,2)(∑p_i⁻²)s^{j−2} ≤ binom(j,2)s^{j−1}/p. Therefore, whenever binom(j,2)<pΛ and Λ≤s,

    e_j ≥ Λ^j/j! [1 − j(j−1)/(2pΛ)].

Taking Λ=λ/2 for p≥2 gives a bound uniform in all exterior exponent heights. For fixed H and ε>0, every j≤(1−ε)log p/log log p has e_j≫p^(−1+ε/2) for sufficiently large p, so every such degree is indispensable in any representation of N. This is not a nonexistence or weirdness proof.
