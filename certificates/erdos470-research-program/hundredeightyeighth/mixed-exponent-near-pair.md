# Growing-gap inversion for unequal exponents

Let C be odd. Suppose two distinct odd primes x and u=x+εt occur to exact exponents a and b, with 1≤a<b fixed, ε∈{1,−1}, t≥2 even, and q=min(x,u). Put C=U x^a u^b and Δ=2C−σ(C)≠0. No restriction is placed on the other prime blocks. This uses the doubled exact identities and neither assumes that U is nonsquare nor divides σ(U) by two.

## General variable-gap theorem

For each a,b there are effective positive thresholds depending only on the exponents such that, for sufficiently large t and

    q ≥ K_(a,b)|Δ| t^(2ab−2a−b+2),

one has

    C ≫_(a,b) |Δ| q^(2a+2b−1)/t^(2a+b−2).

When Δ ε^b<0 this strengthens to C≫_(a,b) q^(2a+2b)/t^(2ab). In particular, for an abundant C either orientation gives the stronger bound if b is even. For any fixed nonzero excess this permits unbounded even gaps below a small power of q. Small bounded gaps require separate sign checks.

Put τ=εt, and now use x as a polynomial variable and u=x+τ. Define M=x^(a+1)+u^(b+1)−1, L=x^a u^b, K=(x−1)(u−1), T=xu, F_x=Σ_(j=0)^a x^j, F_u=Σ_(j=0)^b u^j, and F=F_x F_u. Let A be the rational remainder of −K/L modulo M. Evaluations are at the singleton or lower-exponent base x, which is q+t when ε=−1. The [prior parity-free identity](../hundredeightyseventh/variable-gap-inverse.md) has the same derivation here:

    h=(2U M−ΔT)/F=Tσ(U)−2UK,       hL+ΔK=Mσ(U).

For q>max(t+1,|Δ|), the gcd of L and M at the marked bases is one. If a marked prime divides M, it divides the other base to its exponent plus one minus 1. The geometric-sum factor cannot contain the marked prime, since it would divide both C and σ(C), and hence Δ. The remaining possibility would require one of the even signed gaps minus 1 to be a nonzero multiple of a marked prime. The inequalities rule it out. For sufficiently large K_(a,b), h is positive by its defining expression, since M≫q^(b+1) and |Δ|T≪|Δ|q².

### Invert after removing the singular factor

Set z=u/t and v=1/t. The scaled modulus is monic and tends to z^(b+1):

    M/t^(b+1)=z^(b+1)+v^(b−a)(z−ε)^(a+1)−v^(b+1).

Simply scaling −K/L would leave a singular factor z^b at v=0. First use u^(b+1)=1−x^(a+1) in the quotient ring. Then A/t^(2−2a) is the remainder of

    (z−ε−v)(z−v)z / [(z−ε)^a ((z−ε)^(a+1)−v^(a+1))].

The denominator at v=0 is a unit modulo z^(b+1), and the modulus is monic. Its remainder coefficients are rational functions regular near v=0 (invert a finite-dimensional multiplication matrix). The limit is the Taylor truncation of z²/(z−ε)^(2a) through degree b. Its leading coefficient is ε^b binom(2a+b−3,b−2), which is nonzero. For t and q/t sufficiently large, therefore, |A(x)|≍_(a,b) q^b t^(2−2a−b), with sign ε^b. The coefficient estimates and thresholds are effective.

The same integral-denominator transfer works despite the unequal exponents. Set s_x=F_x(−τ), Q_x=(F_x−s_x)/u, and define

    V_x=(u s_x^b−(−1)^b M Q_x^b)/F_x.

This is an integer polynomial since modulo F_x, s_x=−uQ_x and M=u^(b+1). Symmetrically put s_u=F_u(τ), Q_u=(F_u−s_u)/x and V_u=(x s_u^a−(−1)^a M Q_u^a)/F_u. In the quotient by M, A is the remainder of −V_x V_u/(s_x^b s_u^a), using −K/L=−xu/(F_x F_u). Since M is monic, D=|s_x^b s_u^a| clears both the remainder and its integer Bézout quotient. Thus D≍_(a,b)t^(2ab), and the exact congruence is D h≡Δ D A(x) mod M. The hypothesis makes the centered representative nonzero with absolute value <M/2. Positivity gives h≥|Δ A(x)|. If Δ ε^b<0, it gives D h>M/2. Substituting in 2U=(hF+ΔT)/M, with F/M≍q^(a−1), proves both bounds. The ΔT correction is smaller in the stated regime. No modulo or height condition on the rest of the factorization was used.

## Explicit singleton/square result, including the twin exception

Set a=1,b=2. For every even t≥2 use D=(τ−1)²(τ²+τ+1) and the integer numerator

    P=(τ²−2τ−2)x²+τ(2τ²−4τ−7)x+(τ−1)(τ³−3τ²−6τ−1).

The exact polynomial identities LP+KD=MQ and LW−FQ=D hold with integral Q=(LP+KD)/M and W=(TQ−P)/K. In particular J=(D h−ΔP)/M is an integer and

    2DU=J F+ΔW,         Dσ(U)=J L+ΔQ.                       (1)

The checked identity LP+KD=MQ gives the congruence independently of whether F is invertible at an evaluation. Only the earlier gcd(L,M)=1 is used. If q≥32|Δ|t², then q≥64t. The leading coefficient of P has absolute value at least (3/8)t² and is positive except for τ=+2. Bounding the other two coefficients by 6t³ and 7t⁴ gives

    t² q²/4 ≤ |P(x)| < 3t²q²,     D≤3t⁴,
    |ΔP(x)|<M/2,                q³≤M≤3q³.

Thus h≥|Δ|q²/(12t²). With F≥q³ and T≤2q², the complementary cofactor satisfies U≥|Δ|q²/(72t²)−|Δ|/q≥|Δ|q²/(144t²). This yields the explicit signed bound

    C ≥ |Δ| q⁵/(144t²).

For abundant C and τ≠+2 the centered residue is negative. Then U≥F/(4D)−|Δ|/q≥q³/(24t⁴), so

    C ≥ q⁶/(24t⁴).

The same abundant lower bound holds at τ=+2 unless J=0. In that orientation x=q and u=q+2, and P=−2q²−14q−17. For Δ<0, ΔP is strictly between 0 and M/2, hence J≥0. J≥1 gives the stronger bound. In the remaining case let E=−Δ>0. The exact reductions in (1) are

    D=7,   Q=7−2(q+2)²,   W=1−2(q+3)².

Because q+2 is prime and exceeds 7, integrality of σ(U) in (1) forces 7|E. Integrality and oddness of U then give E=14k with k odd, and the exact cofactor equations are

    U=k[2(q+3)²−1],          σ(U)=2k[2(q+2)²−7].

Here v₂(σ(U))=1, so U≡1 mod4: there is a single odd-exponent block and its prime is 1 mod4. The first expression then forces k≡3 mod4. Moreover no prime p≡3 mod8 can occur to odd exponent in k, since 2 is nonsquare modulo p and thus p does not divide 2(q+3)²−1. Such a prime would occur to odd exponent in U and force 4|σ(U), a contradiction. In particular the only positive k<7 allowed by k≡3 mod4, namely k=3, is impossible. This removes the exceptional orientation **for every excess E<98** covered by the gap and excess hypothesis. It does not exclude the explicit cofactor equations when these necessary conditions hold. Their two quadratic factors have gcd one, since their difference is 4(q+4) and the first is 1 modulo q+4. Consequently gcd(U,σ(U))=k in any solution of this exception, a further constraint for an exact search or proof.

[Exact polynomial, signed orientation and integer controls](audit-mixed-pair.py) · [Run receipt](audit-mixed-pair.out). The director derived the regular rescaling, monic inverse, explicit singleton/square constants and twin exception. Team Nonexistence independently checked the mixed-exponent proof and exact orientation. Team Existence independently checked the explicit small-excess exceptional analysis. None of these statements assumes that all odd weird candidates have nearby singleton and square prime factors. The original question remains open.
