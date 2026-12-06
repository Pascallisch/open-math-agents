# Uniform growing gaps and the stronger abundant-side bound

Let C be odd, let q and r=q+t be distinct odd primes occurring to the same exact even exponent e≥2, and write C=Uq^e r^e. Put Δ=2C−σ(C) and assume Δ≠0. It can be odd or even. The rest of the factorization is unrestricted. The sign Δ<0 is the abundant case, the one pertinent to potential weird numbers. We do not assert that an arbitrary odd weird number has this pair or small excess.

## Results

Write b_e=2e²−3e+2. For each fixed e there exist effective positive constants K_e,t_0(e) such that for even t≥t_0(e) and q≥K_e |Δ| t^b_e one has

    C ≫_e |Δ| q^(4e−1) / t^(3e−2),
    C ≫_e q^(4e) / t^(2e²)   if Δ<0.

This allows an unbounded gap. It requires no extra residue class for t. At e=312, b_e=193754, so the uniform power of q permitted for t is small. This is a structural restriction, not a practical threshold for a complete search.

For **two squared blocks** the bounds are explicit and apply to **every even t≥2**. If q≥40 |Δ| t⁴, then

    C ≥ |Δ| q⁷ / (96t⁴),
    C ≥ q⁸ / (16t⁸)          if Δ<0.                         (1)

For example, at fixed positive excess the abundant-side bound applies eventually to all such pairs with t≤q^θ for any θ<1/4. It then gives C≥q^(8−8θ)/16, with denominator 8 when the excess is even. At fixed gap it bounds the product of the two squared blocks by a constant times √C. If Δ is even, the half-excess version reduces the cutoff to q≥20|Δ|t⁴ and improves the abundant-side denominator from 16 to 8.

## Exact congruence and normalization

Put n=e+1, u=x+t, L=(xu)^e, K=(x−1)(u−1), F_x=1+x+⋯+x^e, F_u=1+u+⋯+u^e, F=F_x F_u and M=x^n+u^n−1. The [previous cluster identity](../hundredeightysixth/close-cluster-inverse.md) in its doubled form gives the integer h=(2U M(q)−Δ q r)/F(q), positive in the regime above, and

    hL(q)+ΔK(q)=M(q)σ(U).

If q>t+1 and q>|Δ| then gcd(L(q),M(q))=1. For instance q|M forces q|(r^n−1). It cannot divide F_u(q), since a prime of C dividing σ(C) must divide Δ. Thus q|r−1, impossible since 0<t−1<q. The r-side has the same argument, with r∤q−1. Also M(q)≥q^n, r≤2q, and U≥1. These bounds ensure h>0 under the hypotheses with a sufficiently large K_e (with 40 in the square case).

Let A_t be the rational polynomial of degree at most e satisfying L A_t≡−K mod M. The inverse exists because M does not vanish at 0 or −t. If P_t=D A_t is integral and L P_t+K D has integral quotient by M, exact evaluation yields

    D h ≡ Δ P_t(q) (mod M(q)).                              (2)

When 0<A_t(q) and |Δ P_t(q)|<M(q)/2, positivity gives D h≥|Δ P_t(q)|. More strongly, when Δ<0 the residue is negative, so D h>M(q)/2. This sign gives the abundant-side strengthening.

## The leading coefficient never vanishes in the large-gap limit

Rescale x=t y, v=1/t. The polynomial t^(2e−2) A_t(ty) is the remainder of

    −(y−v)(y+1−v) [y(y+1)]^(−e)

modulo y^n+(y+1)^n−v^n. Here the inverse is taken in the quotient ring. The coefficients are analytic near v=0. One can compute the inverse of y from the polynomial value at 0, the inverse of y+1 from its value at −1, and use long division with leading coefficient 2. The two constant values 1−v^n and −1−v^n stay nonzero near 0. Thus the limit is the remainder of −[y(y+1)]^(1−e) modulo M_0=y^n+(y+1)^n.

The leading coefficient of that limit is exactly

    4 binom(3e−3,e−2) > 0.                                 (3)

To see this, parametrize the roots by z=y/(y+1), so z^n=−1 and y=z/(1−z). The roots are simple, and M_0'(y)=−n/[z(1−z)^(n−2)] there. Lagrange interpolation, accounting for the leading coefficient 2 of M_0, gives (2/n) times the sum of z^(2−e)(1−z)^(3e−3) over z^n=−1. In the expanded polynomial only indices e−2 and 2e−1 survive the root sum. They are complementary in 3e−3. Their binomial signs, together with the signs of the corresponding powers of z^n, both give plus. This proves (3). The analytic coefficients are explicitly computable rational functions, so their continuity bounds and the eventual positivity are effective. It follows uniformly for t≥t_0(e) and q/t sufficiently large that

    A_t(q) ≍_e q^e t^(2−3e) > 0.

## A denominator of growth t^(2e²)

This smaller denominator is important for allowing a growing gap. In ℚ[x]/(M), the identity (u−1)F_u=u^n−1 implies (u−1)/x^e=−x/F_u, and the symmetric identity gives (x−1)/u^e=−u/F_x. Hence A_t≡−xu/(F_x F_u).

Set s_x=F_x(−t), Q_x=(F_x−s_x)/u. Both are integral. Modulo F_x one has s_x≡−u Q_x and M≡u^n. The parity of e thus gives an integer polynomial

    V_x = (u s_x^e−M Q_x^e)/F_x.

Similarly set s_u=F_u(0), Q_u=(F_u−s_u)/x and V_u=(x s_u^e−M Q_u^e)/F_u. Multiplying their defining relations modulo M gives A_t≡−V_x V_u/(s_x s_u)^e. Both V polynomials have degree at most e²−e+1. Reducing their product modulo the degree-(e+1) polynomial with leading coefficient 2 therefore takes at most b_e factors of 2 in the denominator. Consequently

    D=2^b_e [ (t^(2e+2)−1)/(t²−1) ]^e

clears the remainder. It also clears the Bézout identity because M is primitive for even t (leading coefficient 2 and odd constant term), so integer polynomial divisibility follows from the rational one. Thus D≍_e t^(2e²), and |Δ P_t(q)|≪_e |Δ| q^e t^b_e. Under q≥K_e |Δ|t^b_e it is <M(q)/2. Using the two lower bounds for D h in (2), and substituting in U=(h F(q)+Δ q r)/(2M(q)), gives the two bounds claimed. The negative additive term is of smaller order since q/t is sufficiently large. For Δ<0, for example, U≥F(q)/(4D)−|Δ|q r/(2M(q)), whose first term dominates by the hypothesis. All constants here depend on e, not on U, t or Δ.

## Explicit square-pair calculation

At e=2 there is a simpler exact polynomial identity LP_t+KD=M Q with D and P_t as follows:

    D = (t⁴+t²+1)²,
    P_t(x) = 4(t⁴−3t²−1)x²
           +2(2t⁵+t⁴−6t³+3t²−2t−1)x
           +(t−1)(5t⁵+6t⁴−5t³−2t²−3t−4).

The checked quotient Q is integral. All three coefficients of P_t are positive for t≥2, for example by shifting t by 2. For q≥t≥2, the leading term and crude upper coefficient bounds give

    (3/4)t⁴q² ≤ P_t(q) ≤ (4+6+8)t⁴q²,       D≤2t⁸.

Under q≥40|Δ|t⁴ this implies |Δ P_t(q)|<M(q)/2. Hence h≥(3/8)|Δ|q²/t⁴, using the side-independent residue bound. Since F(q)≥q⁴, M(q)≤9q³ and q r/M(q)≤2/q, we get U≥ |Δ|q³/(48t⁴)−|Δ|/q ≥ |Δ|q³/(96t⁴). For Δ<0 use the negative-residue bound to get U≥q⁴/(8t⁸)−|Δ|/q ≥q⁴/(16t⁸). Multiplying by q²r²≥q⁴ proves (1). When Δ is even apply the same argument to h/2 and Δ/2, both integral, to get the stronger abundant constant and cutoff stated above.

## Exact input/output inversion as a follow-on

This same congruence permits writing D h=Δ P_t(q)+J M(q) for an integer J. With Q=(L P_t+K D)/M and T=xu, put W=(TQ−P_t)/K. This is a polynomial over ℤ: K is monic and its two roots have T L=M nonzero, so TQ−P_t vanishes there. Then

    2D U=J F(q)+Δ W(q),      D σ(U)=J L(q)+Δ Q(q),
    L W−F Q=D.

The exact equation therefore has a common integer parameter for both coordinates. On a fixed seed whose input and divisor sum are coprime to the marked outputs and inputs, this yields CRT tests on J without bounding the number of unmarked primes. Those tests are a research direction, not a claimed exclusion beyond the bounds above.

[Direct inverse and symbolic square check](audit-variable-gap.py) · [Output](audit-variable-gap.out) · [Integral denominator checks](check-sharp-denominator.py) · [Output](check-sharp-denominator.out). The director derived the scaling, closed leading coefficient, improved denominator and abundant-side bound. Team Nonexistence independently checked the leading coefficient, refined denominator, sign and uniform size conditions. Team Existence independently checked the explicit square-pair estimates and identified the need to double the congruence for the odd-excess case, which is now included. The original problem remains open.
