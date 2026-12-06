# Uniform prime-power separation in the twin cancellation family

Fix odd k≥1. Work on the exact J=0 twin branch, with distinct odd primes q,r=q+2 and

    U=kP,     σ(U)=2kQ,     P=2(q+3)²−1,     Q=2(q+2)²−7.

The results apply without limits on the rank of U, and as the marked prime and its exponent vary. They do not force any hypothetical odd weird number into the twin branch. [Exact branch](../hundredeightyeighth/mixed-exponent-near-pair.md) · [Prior 7-block obstruction](../hundredninetieth/seven-quotient-pell-obstruction.md)

Write H=q+4 and Δ=2U−σ(U)=8kH. For every exact block X=p^e||U one has the explicit bound

    X < (8kH)^(4/3).

For large q this can be strengthened uniformly, with constants depending only on k, to

    X ≪_k q^(4/3)/(log q)^(1/46875).                       (1)

The square block has the potentially tight exponent 4/3. A fourth-power block is O_k(q^(6/5)). Each fixed prime separately satisfies the stronger X≪_(p,k) q/(log q)^(1/25600), regardless of its exponent parity.

## Two opposing bounds from an exact block

Let V=U/X, F=σ(p^e) and B=σ(V). Since I(U)<2, the integer d=2V−B is positive. The identity

    d=2V(1−X/F)+Δ/F

and X/F>(p−1)/p give X<2U/p+Δ. The earlier block identity gives B=(p−1)Δ−jX, with j=2(p−1)V−pB not divisible by p. Because ((p−1)Δ)²>2U, positivity and B<2U/X imply X<(p−1)Δ. Hence

    X < 8k pH,          X < 4k H²/p+8kH.                 (2)

The competing bounds work without any hypothesis on other primes. Moreover v₂σ(U)=1. It follows that U has exactly one odd exponent, at a prime 1 mod4, and that exponent is 1 mod4. To see the last detail, the geometric sum for p≡1 mod4 is e+1 mod4, which must be 2. A prime 3 mod4 at odd exponent would instead contribute a multiple of 4. In particular e=3 cannot occur.

For e=1, (2) gives p<9kH by solving the quadratic inequality. For e=2 and p≤H it gives p³<12kH². For p>H the second bound alone gives X<12kH. For e≥4 the first bound yields X<(8kH)^(e/(e−1))≤(8kH)^(4/3). These prove the explicit uniform estimate. For e≥5 the same argument already gives X≤(8kH)^(5/4).

There is also a simultaneous version for any nonempty product W of whole blocks of U, with supporting prime set S:

    W < Δ + 2U Σ_(p∈S) 1/p.

Indeed the integer deficiency of U/W is positive, and multiplying it by W gives Δ+σ(U)(1−W/σ(W)). For each marked block the inverse index is greater than 1−1/p. Apply the product inequality 1−∏(1−1/p)≤Σ1/p. Thus several very large prime bases cannot simultaneously take up an arbitrarily large share of U.

## Square blocks: a uniform squarefree quintic

For e=2 put F=p²+p+1 and y=2(p+1)r+2F. Eliminating V from the exact identity gives

    k y² = k(4p⁴−8p³−6p²+4p+2) + d p² F(p+1).          (3)

For example, before completing the square the equality is 2k(FP−p²Q)=d p²F. The degree-five polynomial in (3) is squarefree for every positive rational α=d/k. The discriminant of the polynomial divided by k is eight times

    3α⁷−206α⁶+6480α⁵−107606α⁴+942720α³−2287040α²+552960α+401408.

A rational root would have denominator dividing 3. Modulo 5 the values at the five residues are 3,4,2,4,3, hence none is zero. This proves the squarefreeness without any search over d. Applying the verified rational specialization of the effective hyperelliptic bound to (3), of degree five with multiplier k and coefficients O_k(1+d), gives log p≪_k(1+d)^31250. On the other hand d≪_k q²/p³+q/p² by the exact inequality above. When p≥√q the second term is bounded, so q²/p³≫_k(log q)^(1/31250) for large q. This yields (1) for p². When p<√q, p²<q is already stronger. [Effective height theorem and rational specialization](../literature/fixed-exponent-height.md)

## Fourth powers: an elementary spacing obstruction

For e=4 suppose q≤η p^(10/3), where η>0 is sufficiently small depending only on k. We can restrict to large p. Since B<2U/p⁴ whereas (p−1)Δ is much larger in this range, the exact j is positive. Put c=j/(8k), so c≥1/(8k) and c<(q+4)/p³≤2η p^(1/3) for large p. The exact output equation simplifies to

    r+2 = c p⁴/(p−1) + (r²/2−7/4)/(p⁵−1).

Define

    r0 = c p³ + c p² + (c+c²/2)p + c+c²−2.

Its denominator divides 2(8k)². Let G(y)=y+2−c p⁴/(p−1)−(y²/2−7/4)/(p⁵−1), so G(r)=0. The fixed lower bound on c gives r0≥c(p³+p²+p/2) once p is large. Therefore (r0²/2−7/4)/(p⁵−1)>(c²/2)p+c², and G(r0)<0. Furthermore −G(r0) is at most a constant times (1+c)³/p uniformly in c≤2η p^(1/3). To see this, write r0=c(p³+p²)+O((1+c)²p), square and subtract c²p⁶+2c²p⁵. The residual is O((1+c)³p⁴), since c≤p, and the remaining geometric-tail term c/(p−1) obeys the same bound after division. On the interval between r0 and r we have G'≥1/2 for large p since both endpoints are O(p^(10/3)). Hence

    0<r−r0≪(1+c)³/p.

Choose η so small that for large p the bound is less than 1/[2(8k)²]. This contradicts r integral and the denominator bound for r0. Thus q≫_k p^(10/3), proving p⁴≪_k q^(6/5). Combining this with (3), e=1 and e≥5 proves (1). No limiting argument assumes fixed j in the fourth-power step.

## Any fixed prime, both exponent parities

For completeness the original block quotient yields another bound uniform over e for fixed p. Set K=k(p−1) and use j as above. Completing the square gives

    4K[r−(pX−1)]²=(4Kp²−pj)X²+(8Kp+j)X+2K.             (4)

The leading coefficient cannot vanish since p∤j. The discriminant in X is j²+24Kp j+32K²p², nonzero for rational j because its discriminant in j is 448K²p². Write X=s z², where s is 1 or p according to exponent parity. The quartic in z in (4) is squarefree. The bracket is nonzero because r is odd and pX−1 is even. So the degree-four effective bound gives log z≪_(p,k)(1+|j|)^12800. From B=(p−1)Δ−jX and B<2U/X, one has |j|≪_(p,k)(q/X+(q/X)²). If X≤√q the claim is automatic. Otherwise log z is comparable to log q, and the first inequality of (2) ensures q/X is bounded below by a positive constant depending only on p,k. Substitution yields X≪_(p,k)q/(log q)^(1/25600). This specializes to the earlier 7 estimate, without its separate exact sign cutoff.

[Exact symbolic replay](audit-block-identities.py) · [Output](audit-block-identities.out). The director derived the uniform block estimates, quintic discriminant argument, rational spacing, and joint inequality. Team Nonexistence independently checked the block inequalities, parity and fixed-prime quartic. Team Existence independently checked the quintic algebra, discriminant and fourth-power spacing step. The general existence question is open, and this note does not prove absence even inside J=0.
