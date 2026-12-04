# An odd number of excess two cannot have a dominant exact fifth power

Suppose σ(N)=2N+2 for an odd positive integer N. If p⁵ exactly divides N, then **p⁵<N/p⁵**. This holds for every prime p, with no upper bound on its value, the cofactor, or the number of other prime factors. It does not exclude a nondominant fifth power or other odd exponents. An odd N with this excess would be weird, since the only proper divisor ≤2 is 1 and no distinct proper divisors can be omitted to total 2.

## From N to a rational point

Put h=N/p⁵ and S=1+p+⋯+p⁵. Since S divides 2p⁵h+2, multiplication by p gives S dividing 2(h+p). If h≤p⁵ then 0<2(h+p)<2S, so 2(h+p)=S. If σ(h) were even then S would divide N+1 and hence h+p, an impossibility. Thus σ(h) is odd. Since h is odd it is a square, say h=m². Therefore

    2m² = p⁵+p⁴+p³+p²−p+1.

Set X=2p and Y=8m. The resulting smooth genus-two curve Y²=G(X) has G=X⁵+2X⁴+4X³+8X²−16X+32. Its only rational points are infinity and (−2,±8). They cannot give a positive prime p.

## A certificate for the rational points

The literature scout computed a two-descent and a Chabauty calculation. [Full derivation and prior literature](scout-proof.md) Team Nonexistence and the director checked both steps independently. The Selmer computation bounds the rank without assuming the Birch and Swinnerton-Dyer conjecture. PARI's bnfcertify verifies the number-field calculation unconditionally.

* In K=Q[t]/(t⁵+t⁴+t³+t²−t+1), the root of G is 2t. The polynomial for t is irreducible, the field discriminant is 8752 and the class number is one. The monic curve polynomial has discriminant 2²⁴·547. Odd-degree descent embeds J(Q)/2J(Q) in the norm-square classes in K, with even valuations away from 2 and 547. Since the class number is one, units and generators for the primes over 2 and 547 suffice. There are 128 squareclasses before the norm test, and 16 after it.
* There are two primes in K over each of 2 and 547. Stoll's local dimension formula gives local Jacobian image sizes eight and two respectively. At 2 the images of local points with p-coordinate 13 and 3/2, together with the conjugate pair above w²−w−3=0, give eight distinct squareclasses. At 547 the point with p-coordinate 3 gives the nontrivial class. Exact local square tests leave four global classes at 2 and two after both tests. Irreducibility gives J(Q)[2]=0, so the rational rank is at most one. Team Nonexistence's shorter check uses the even-valuation condition already at 547, since 547² does not divide the discriminant. The scout's full descent also tabulates the local Hilbert symbols. [Stoll, section 4, in particular Lemmas 4.3–4 and Proposition 4.6](https://doi.org/10.4064/aa98-3-4)
* Reduction at 3 is good. Direct counting gives #C(F₃)=3 and #C(F₉)=7, whence #J(F₃)=5. Let D be the class of P−∞ for P=(−2,8). The scout used Cantor addition to determine the local class of 5D. The director independently interpolated a function A₄(X)−B₂(X)Y vanishing to order seven at P. In the coordinates z=X+2 at 2P, the sum and product of the two residual z-values are 6 and 3 modulo 9. The reflected residual points specialize to +P with the correct tangent. The Abel map from the symmetric square is étale at 2P, since 2P is nonspecial. For the basis dX/(2Y), X dX/(2Y), integration in the two symmetric coordinates gives log(5D)/3=(1,0) modulo 3. In particular D has infinite order, and the rank equals one.
* For the local linearization, let c₀=1/16 and c₁ be the coefficient of z in 1/(2Y) at P. The linear parts of the two integrals at 2P are c₀s₁−c₁s₂ and −2(c₀s₁−c₁s₂)−c₀s₂. In the integral smooth coordinates s₁,s₂, terms of total degree n≥2 on (3Z₃)² have valuation ≥n−v₃(n)≥2, by radial integration of the regular differential. This justifies computing the logarithm modulo 9 from these linear parts.
* A primitive regular differential annihilating J(Q) therefore reduces to X dX/(2Y) at 3. It is nonzero at both finite F₃ points and at the single point at infinity (use the parameter X²/Y there). Its integral takes any fixed value at most once in each disk. Indeed on the disk the first coefficient is a unit, and all subsequent integrated terms have strictly larger valuation than the linear term in the difference between any two points. There are three disks, each already occupied by one of the three displayed rational points. This proves completeness, including points with denominators divisible by 3.

The scout traced the curve to the Bruin–Stoll solvability dataset. That dataset records an infinity witness for this curve. The exclusion here uses the full rational-point calculation above.

## Reproduction and credit

Run the following in this directory. The first two programs are the scout's. The third and fourth are the director's independent implementations. Team Nonexistence wrote the final dyadic check, which exhausts residue squares modulo 8 without p-adic library calls. The Python calculation needs SymPy.

    gp -fq descent.gp
    gp -fq chabauty.gp
    gp -fq audit_five_rank.gp
    python -BI audit_curve_five.py
    python -BI check_genus2_dyadic.py

Team Nonexistence derived the reduction from the excess-two equation and supplied a second check of the local logarithm and descent. The literature scout computed the rational points. The director independently reproduced the finite-field counts, two-descent and local logarithm, including a separate interpolation method. Dot's external referee review is pending. The existence of an odd weird number remains open.
