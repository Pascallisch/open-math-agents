# Audit: cumulative odd-support envelope

Fix the odd excess-prime set and hence the admissible prime density ρ≤1/2. Along a subsequence with least input prime x→∞, the cumulative reciprocal masses F_x(t) of odd-height inputs in [x,x^t] have locally uniformly convergent subsequences. Mertens in the fixed progression classes bounds each increment by ρ log(v/u)+o(1), so a limit F is nondecreasing and absolutely continuous on compact t≥1.

The R247 argument on each fixed exponent interval, followed by refinement and ε↓0, yields almost everywhere

    F′(t) ≤ ρ/t                                      (1<t<2),
    F′(t) ≤ (ρ/t)[1−F(t/2)/floor(t)]                 (t>2).

The error control is uniform in the selected early support because BV bounds the sum of absolute residue-class errors. Define A(t)=ρ log t and Kf(t)=∫₂ᵗρf(u/2)/[u floor(u)]du, with Kf=0 below 2. Then F+KF=A−S for a nonnegative nondecreasing S. On bounded functions,

    ||K|| ≤ ρ∑_{j≥2}1/j² = κ < 1.

The same estimate holds uniformly on every compact interval, and the Volterra series also defines the comparison on the unbounded domain pointwise. Let G=(I+K)⁻¹A and h=G−F. Since S is nondecreasing, KS≤κS, so

    h = ∑_{j≥0}K^(2j)(S−KS) ≥ (1−κ)S ≥ 0,
    h = S−Kh ≤ S.

Thus G is the sharp upper envelope for this differential relaxation, with quantitative stability in its slack. It is itself admissible: by the method of steps, G′=ρ[1−G(t/2)/floor(t)]/t; inductively 0≤G≤A and ρ log(t/2)<floor(t), so G is nondecreasing and satisfies the upper differential bound with equality. This says nothing about realizability by actual prime supports.

For 4≤t≤5, K³A=0 and

    G=A−KA+K²A,       K²A=ρ³ log³(t/4)/48.

Consequently any all-odd-height abundant family with ρ=1/2 and bounded spread has spread at least the unique b where G(b)=log 2. The estimate is an upper envelope for the relaxation, not a proof that its endpoint is attained by a family of integers.

## A strict gap from weighted collisions

For 3<t<4, an early neighbor r with log r/log x in (t−2,t/2) can be charged weight 1/2 rather than 1/3. If a late q has such a high early neighbor, two further early neighbors would make their product exceed (q+1)/2; otherwise q has at most three early neighbors. Hence every omitted q receives total charge at most one. A fixed cell [u,v) uses the safe early range (v−2+ε,u/2−ε), then takes limits. The extra charge gives

    S′(t) ≥ ρ[F(t/2)−F(t−2)]/(6t)  for almost every 3<t<4.

Both arguments of F lie below 2, where F=A−S. Since S is nondecreasing, integrating gives

    S(4) ≥ D + (1−c)S(2) ≥ D,
    D = (ρ²/6)∫₃⁴ log(t/[2(t−2)]) dt/t,
    c = ρ log(4/3)/6 < 1.

The stability estimate therefore yields F(b)≤G(b)−(1−κ)D for b≥4, strictly below the earlier envelope. With ρ=1/2 and κ≤3ρ/4, D≈0.00215106; the resulting bound is already below log 2 at b=4.22. Thus the all-odd-height abundant coprime family has limiting spread strictly greater than 4.22. The statement does not require the old envelope to be realizable and does not close the large-spread case.
