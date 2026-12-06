# Audit: third descent at deficiency ten

In the R255 reverse mixed branch set x₀=p+1, u=h/δ, z=l/δ², e=E/δ, and

    F₁(t)=t⁴+(3+e)t³+4t²+3t+1,     F₂(t)=t⁴F₁(−1/t).

The exact resultant relations give (1+x₀u)(1+uz)=F₁(u). Polynomial division verifies

    Q(X,Y)=[F₂(Y)−Y⁴F₁(X)]/(1+XY) ∈ Q[X,Y],    Q(X,0)=1.

Consequently defining y by (1+uz)(1+zy)=F₂(z) gives

    y=z³(1+x₀u)+[Q(u,z)−1]/z.

For fixed δ,E, u and z have fixed bounded denominators, and the polynomial (Q−1)/z has fixed rational coefficients; hence y has a denominator bounded independently of p.

For δ=10,E=6, e=3/5. If y=0, direct substitution gives

    u=z³−3z²+4z−3−e,
    p=z⁵−6z⁴+17z³−27z²+24z−10+e(−z²+3z−4).

If v₅(z)<0, the z⁵ term has strictly smaller 5-adic valuation than every other term, including those with coefficient 3/5, so p cannot be integral. If z is 5-integral, integrality of p requires z²−3z+4≡0 mod 5, impossible because its discriminant is 3, a nonsquare. Thus y≠0.

R255 gives h≫p^(3/5), and its exact l identity gives l∼h²/p, so z→∞. Since F₂(z)>0 and 1+uz>0, the second identity gives y>−1/z. The fixed denominator and y≠0 then imply y is eventually bounded below by a positive constant. Thus 1+uz=F₂(z)/(1+zy)=O(z³), so u=O(z²). Substituting z=l/δ² and l=O(h²/p) yields h=O(h⁴/p²), hence h≫p^(2/3). The prior q<δp²/h gives q≪p^(4/3).

This is a necessary asymptotic restriction for the fixed δ=10,E=6 reverse mixed branch; it does not exclude the branch or resolve other parameter pairs.
