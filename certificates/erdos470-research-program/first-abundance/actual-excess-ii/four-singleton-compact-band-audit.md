# Audit: all four singleton menus on compact positive slope bands

8 December 2026, Nonexistence II. This independently reconstructs the director's four-menu polynomial and bounded-denominator obstruction. It uses the prior `integer-slope-accumulation-audit.md`, including irrationality of every positive accumulation slope, and the physical rigid four-block hypotheses. It concerns the special height pattern with all four exterior prime powers singleton; it does not eliminate repeated exterior heights or slopes tending to zero. Prior literature priority and external referee status remain open.

Let L=P/3, Δ=E−2P, x=P+Δ, and the three early primes x+c_i. For the four shapes, c is respectively (2,4,8), (−2,2,4), (−2,2,8), (−2,4,8). Put k=3−Σc_i and W=3Δ+9−k. For terminal singleton t, the earlier actual integer is

    j=(t+1−L)W−9L(L−1),
    t=L−1+[9L(L−1)+j]/W.

With H=∏(x+c_i) and S=∏(x+c_i+1), the actual excess identity is

    (L−1)S(t+1)−LHt−L−Δ/6=0.

Multiplying by 18W and substituting L=P/3 and Δ=x−P produces an exact polynomial F(P,x) with rational coefficients at each fixed integer j. Direct independent symbolic expansion gives degree two in P, with coefficient of P² respectively

    100x+419, 100x+299, 292x+635, 292x+1427.

For its rational root z in each row, write F(P,z)=b(z)P+c(z). The corresponding b(z) can vanish only at j=−55000/62217, −5000/50697, −42632/377397, −298424/1854729, respectively; none is an integer. The companion `check-four-singleton-polynomial.py` independently reconstructs all four results with exact SymPy arithmetic.

Suppose physical solutions existed for unbounded P on a fixed compact positive θ=Δ/P band. The previous integer-rigidity result permits a subsequence with fixed menu and fixed integer j and an irrational limiting slope λ>0. At integer P,x the divided difference

    G(P,x)=[F(P,x)−F(P,z)]/(x−z)

is a rational-coefficient polynomial in P,x, because z is rational. Its denominator is bounded once the menu and j are fixed. Along physical solutions F(P,x)=0 and x/P→1+λ, so

    G(P,x) → −b(z)/(1+λ).

This limit is irrational because b(z) is a nonzero rational and λ is irrational. A fixed bounded-denominator rational lattice is discrete, and cannot converge to an irrational number. This contradiction excludes unbounded P in every fixed compact positive slope band for the all-four-singleton height pattern. The argument does not claim an explicit numerical bound on P or exclude sequences with θ→0.
