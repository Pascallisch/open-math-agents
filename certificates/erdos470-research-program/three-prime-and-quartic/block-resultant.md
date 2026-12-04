# A bound on every full prime power in the quartic construction

The director obtained the following filter by eliminating the parameter from the full signed divisor-sum equation. Team Nonexistence independently checked the identity. Let T=U²−k>0 and let aσ(T)=bT+cU+d with integer coefficients. Write pᵉ∥T, H=T/pᵉ and V=1+p+⋯+pᵉ. Then

    V | (bH+dp)²−c²p(H+kp).

Indeed V divides σ(T) by multiplicativity and pT≡H modulo V. Thus cpU≡−bH−dp and p²U²≡p(H+kp) modulo V. If e is odd then p+1 also divides (d−bH)²−c²(k−H), by reducing T and U² modulo p+1. These statements apply to every exact prime power and arbitrary rank. A zero right side in the general identity can make the divisibility vacuous.

For T=U²−5 and 3σ(T)=6T−8U+18 the first right side is 4(9H²+38Hp+p²), strictly positive. The odd-exponent remainder is 4(9H²−38H+1). Team Existence previously derived this specialization for the exceptional prime in its quartic-deficiency manuscript. The full Euler-factor identity above covers every prime, including even exponents. Its polynomial in H has discriminant 1408=64·22, so it never vanishes at an integer. Consequently **every exact prime power X=pᵉ in any positive solution satisfies X³<3492 T²**, and in particular X<16 T^(2/3).

* At e=1 the odd-exponent remainder gives p<192H², using H≥1.
* At e=2 the odd V=p²+p+1 divides 9H²−1+(38H−1)p. This last expression is positive. If p≥39H, it is less than p², since 9/39²+38/39<1. Thus X<1521H².
* At e≥3, p≥16H would give V>p³ but 4(9H²+38Hp+p²)≤4(9/256+38/16+1)p²<16p²≤p³. Hence p<16H, and X<V≤4(9H²+38Hp+p²)<3492H².

Multiplying X<3492H² by X² proves the claim. The bound concerns the auxiliary integer T in this construction. Applying it to an arbitrary hypothetical odd weird number would require a separate reduction to this equation.

A complementary local check explains why satisfying the two core congruences can still leave the exact equation far away. [Five prime forms](five-forms.md) · [Arithmetic controls](check_resultant.py)
