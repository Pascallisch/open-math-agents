# At excess two an exact prime seventh power is smaller than its cofactor

For every odd N with σ(N)=2N+2, an exact prime seventh power p⁷ dividing N satisfies p⁷<N/p⁷. This holds at every height and every number of prime factors. The literature scout determined the rational points, Team Nonexistence independently checked the descent and group arithmetic, and the director checked the number-field calculations and used a different 83rd-order interpolation modulo 25. Dot's external review is pending.

Write h=N/p⁷ and S=1+p+⋯+p⁷. Then S divides 2(h+p). If h≤p⁷, the latter is positive and less than 2S. Hence 2(h+p)=S. An even σ(h) would give S dividing N+1, hence S dividing h+p, a contradiction. Thus h is an odd square m². The curve 2m²=1−p+p²+⋯+p⁷ has only three rational points, infinity and (−1,±1). None gives a positive prime.

The scout's proof bounds the genus-three Jacobian rank by one using an unconditional two-descent. The local logarithm at 5 then shows that each of the three residue disks has exactly one rational point. [Scout’s derivation](scout-proof.md) · [Team Nonexistence’s elementary descent and separate group computation](independent-descent.md) · [Earlier fifth-power proof](../excess-two-fifth-power/README.md)

## Director's interpolation check

In coordinates X=2p, Y=16m, put z=X+2, P=(−2,16) and D=[P−∞]. Point counts over the first three extensions of F₅ are 3, 35 and 114. They give #J(F₅)=80. Modulo 25, solve for a function A(z)−B(z)Y with contact at least 83 at P and a pole of order 86 at infinity. Riemann–Roch gives the relevant functions as polynomials of degrees at most 43 and 39 respectively. The Taylor coefficients of B·Y at degrees 44 through 82 furnish 39 linear conditions in 40 coefficients of B. The matrix contains 39 unit pivots, so its residue solution lifts uniquely up to a unit to the corresponding integral 5-adic relation. The leading coefficient of A is a unit.

After dividing the norm A²−B²G by z⁸³ (where Y²=G), its residual monic cubic modulo 25 is z³+10z²+15z+10. Its reflected residual divisor represents 83D. This divisor reduces to 3P on the symmetric cube since 80D reduces to zero and 3P is nonspecial. Thus the three symmetric functions in the same-branch offsets at 3P are (15,15,15) mod 25. Integrating the usual differential basis gives log(80D)/5=(4,2,0) mod 5. The integral term of degree k≥2 has valuation at least k−v₅(k)≥2 in these smooth coordinates. An annihilating differential can therefore be chosen to reduce to X²dX/(2Y). It is nonvanishing in all three disks. Both the rank and the local calculation are needed for the rational-point conclusion.

Run the scout's descent and addition verifier using PARI/GP. Team Nonexistence's checks use Python with SymPy and PARI/GP. The director's interpolation and finite-field check uses standard Python.

    gp -fq descent.gp
    gp -fq chabauty.gp
    python -BI check_genus3_dyadic.py
    gp -fq check_genus3_binary.gp
    python -BI osculation.py

Harrison’s database records an isomorphic model, with signed minimal discriminant −124652835831808. The catalog records the curve and its discriminant. The exclusion here uses the complete rational-point computation. [Harrison’s database](https://people.maths.bris.ac.uk/~matyd/HE/index.html)
