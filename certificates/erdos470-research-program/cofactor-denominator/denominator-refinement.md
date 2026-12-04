# A quantitative separation for every odd weird integer

Write I(n)=σ(n)/n. For any odd weird N and any exact prime power qᵉ dividing N, let V=N/qᵉ, write I(V)=a/b in lowest terms, and set R=b²(I(N)−2). Then

    R ≥ 1 + (q−1)/q² + 1/q³.

Equality would require e=3, b=(q³+q²−q+1)/2, a=q³−2q+2, and E(N)=2 gcd(V,σ(V)). These conditions are necessary. Whether a weird number ever attains equality remains open. The conclusion applies at arbitrary size, rank and excess, including nonminimal weird integers.

If V is abundant, I(V)≥2+1/b. For b≥3 this gives R>3, enough. For b=1 its integral index is at least 3, giving R≥1+3/q. V is odd, so b is odd. A perfect V would make N semiperfect. Assume henceforth V deficient.

Put g=V/b, d=2b−a>0, D=2b−dq and L=1+q+⋯+q^(e−1). Multiplying the divisor-sum formula gives h=E(N)/g=DL−d>0 and R=bh/qᵉ. Thus D≥1 and d,D have the same parity. The value h=1 makes E the proper divisor g, so N would be semiperfect. The case d=D=1 makes Vq perfect, also impossible. At e=1, h=D−d is even and at least 2. If d≥2 then R=(dq+D)h/(2q)>2; if d=1, then D≥3 and R≥1+3/q.

For e≥2, qᵉ<qL implies R>Ddh/(2(d+h)). For even D, d and h are even, with both ≥2 and d+h=DL≥8, so dh/(d+h)≥3/2. For odd D≥3 and d≥3 this gives R>3/2 too, using dh/(d+h)≥6/5. If d=1 and D≥3, direct subtraction gives 2qᵉ(R−D/2)=(D+D²)L−q−2D>0. In every case R>3/2 suffices since q≥3.

For D=1, d≥3 odd, write d=L−h. Then

    R = h[(L−h)q+1]/(2qᵉ).

This is strictly concave in h. If e≥3 use 2≤h≤L−3. At h=2 this gives 1+(L−2q)/qᵉ, minimized at e=3 with value 1+(q−1)/q²+1/q³. Indeed (L−2q)/qᵉ = 1/(q−1) − (2q+1/(q−1))/qᵉ strictly increases in e. At h=L−3 the value is 3/2+(4L−9q−6)/(2qᵉ)>3/2. Equality consequently requires h=2 and e=3, giving the parameters stated.

At e=2, h is odd and h=3 would make b=(q−1)²/2 even. Thus 5≤h≤q−2, q≥7. The lower of the two endpoint values is achieved at h=q−2, since the difference between the value at 5 and that at q−2 is (2q−1)(q−7)/(2q²). This gives R≥1+(q−1)/q²+(q−7)/(2q), strictly enough for every prime q≥11.

It remains to remove q=7,e=2,d=3,h=5, where b=11 and a=19. The following exact divisor identity due to Team Nonexistence excludes this cell. Since σ(V)=19V/11 is odd, V is a square. Write V=11^(2t)w² with gcd(w,77)=1 and t≥1. Put m=2t+1 and B=1+11+⋯+11^(m−1). Now 7 does not divide σ(V). The order of 11 modulo 7 is three, so 3 does not divide m. The order of 11 modulo 19 is also three. Hence B is coprime to 7·11·19. From B dividing σ(V)=19·11^(2t−1)w² we get B dividing w².

We construct the target 5·11^(2t−1)B from distinct divisors of 49·11^(2t)B and scale by w²/B. The part 5B(11^(2t−1)−1) is the sum of B·49·11ʲ and B·11ʲ for j=0,...,2t−2. The remainder 5B is obtained by partitioning m consecutive powers of 11 into blocks of length two and three. Every odd m≥3 admits such a partition. Within each block use the corresponding shifted identity

    5(1+11) = 49+11,
    5(1+11+11²) = 49+(49+7)·11.

The tile contributions have distinct 7,11 valuations in disjoint ranges of 11 valuations. The B-scaled terms cannot equal them because B>1 and B is coprime to 77. After scaling, all terms are distinct proper divisors of N and sum to E(N)=5·11^(2t−1)w². This contradicts weirdness.

The literature scout introduced the cofactor parameter and the director proved the preceding strict 1/b² bound. Team Nonexistence supplied the coefficient analysis and the equality-cell construction. The director combined them into the displayed estimate and independently checked both arguments. The original problem remains open.

## The excess in a possible equality

Team Nonexistence further observed that equality forces E(N)≥34 and E(N)≡2 modulo 16. Indeed a and b are odd, so σ(V)=ag is odd and V=bg is a square. We have b=1+((q−1)/2)(q+1)²≡1 modulo 8. The squarefree parts of b and g coincide. This common squarefree part t is 1 modulo 8.

If b=x² with x positive and odd, set X=(q+1)/2≥2 and Y=(x−1)/2. Then Y²+Y=X³−X². This is elliptic curve 11.a3. Its rational group has order five; the point at infinity and (0,0),(0,−1),(1,0),(1,−1) exhaust it, so X≥2 is impossible. Thus t>1 is squarefree and congruent to 1 modulo 8. It is at least 17, and E=2g≥34 with g≡1 modulo 8. [Curve equation, rank and torsion](https://www.lmfdb.org/EllipticCurve/Q/11/a/3)
