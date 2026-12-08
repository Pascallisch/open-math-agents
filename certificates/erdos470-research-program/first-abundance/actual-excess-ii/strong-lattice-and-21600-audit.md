# Audit: strengthened remainder lattice and threshold 21600

8 December 2026, Nonexistence II. This checks the director's refinement of `remainder-residue-correlated-suppliers.md` and `explicit-positive-remainder-bound.md`, under their full physical four-block hypotheses. External independent review is pending.

Let P=Bn, Δ=An, gcd(A,B)=1, n=gcd(P,Δ), L=P/3, K=L−1=384σ(T), and k the first-three index coefficient. The setting gives 3|P, 12|Δ, and P odd, so n=3u, Bu=L, and 4|A. Define J=9A²(t−F+1_{e=1}). Expanding 9A²F and reducing modulo 9A² yields

    J ≡ B²(9−k)−9ABK (mod 9A²).                           (1)

Indeed the n term is −3AB(A+B)n, and n=3u makes its A² part vanish, while −9AB²u+9AB=−9AB(Bu−1). Since gcd(A,B)=1, reducing (1) modulo 9A gcd(A,K) gives J≡B²(9−k) there. Both A and K are divisible by four, so this modulus is at least 36A. Equation (1) supplies the stronger exact modulus 9A².

The explicit positive-remainder proof's threshold can be lowered to Δ≥21600, with Δ≤P/5, and its estimates sharpened to

    P²/Δ³ < t−F+1_{e=1} < 21P²/Δ³.                        (2)

The earlier elementary coefficient majorant and inverse expansion remain valid: x≥P≥5Δ≥108000, |b1|≤7, |b2|≤111, |v|≤8/Δ and inverse error ≤10000/Δ³. Thus the z error is at most (4000/21600)P²/Δ³. The exact bound 0≤h≤72 needs no height-mask enumeration: in h=1+Σ[c²−2c+(2−2c)I2+I3], each coordinate has I3≤I2, and the largest contributions are 15,0,8,48 for c=−2,2,4,8. The four allowed triples have total at most 1+15+8+48=72.

With X=1+Δ/P≤6/5, |k|≤11 and k≤2, the leading coefficient G obeys

    (49−4.32)/32.4 < G(Δ/P)³
       < [(21.8)²+0.6(39.6+72)]/27 < 20.09.

The inverse error is <0.186 in these normalized units. The terminal subtraction is nonnegative and less than 0.04 in the same units for either e=1 or e≥2, by the earlier explicit proof. Hence the lower margin exceeds 1 and the upper is below 21, proving (2). These constants are safe rather than optimal.

For a0 the least positive representative of B²(9−k) modulo 9A gcd(A,K), positivity and (2) imply J≥a0 and J<189B²/Δ, hence B>sqrt(a0 Δ/189). This is a necessary condition on surviving candidates, not a solution of the odd-weird problem.
