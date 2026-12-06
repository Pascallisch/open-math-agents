# Recovering a deficient core from its exterior prime gaps

Let \(R\ge3\), \(D>0\), and \(L>0\) be fixed. Let \(C\) be odd with \(d(C)=2C-\sigma(C)=D\), and let \(k=\prod_{i=1}^R p_i^{e_i}\) consist of distinct increasing odd primes \(p_i>C\) and positive exponents. Assume
\[
 \lvert d(Ck)\rvert\le D,\qquad W=p_R-p_1\le L\sqrt C .
\]
An effective threshold depending only on \(R,D,L\) suffices for the statements below. The exterior exponents need not be bounded.

**Result.** The ordered gap tuple \((p_i-p_1)_{i=1}^R\), the exponent classes \(e_i=1,2,\ge3\), and one positive integer \(F\) in a bounded set determine \(C\) as the unique nearest integer to an explicit rational expression. They then determine every exterior prime exactly. When only the gap tuple and classes are given, the number of possible sufficiently large cores is bounded in terms of \(R,D,L\), not their height. Actual abundancy, primality, the exponents beyond their classes, and the original divisor-gap conditions still require checking.

The bounded integer is the one from the [earlier all-rank variance theorem](../nonexistence/all-rank-terminal-variance.md),
\[
 F=D\left(\sum p_i+n_1+\binom R2\right)-2R^2 C,\qquad n_1=\#\{i:e_i=1\}.
\]
For \(C\) sufficiently large, the earlier theorem gives \(0<F<2DR(W+1)^2/p_1<2DR(L+1)^2\). This step and the earlier square-root separation are not new here. The new recovery uses the terms that remain at the next two half orders.

## Constructing the rational center

Write \(T=2R\), \(z_i=p_i-\frac1R\sum p_j\), \(\eta_i=\mathbf1_{e_i\ge2}\), and \(\kappa_i=\mathbf1_{e_i\ge3}\). The \(z_i\) are determined by the gap tuple with no occurrence of \(C\). Compute
\[
 x_i=D z_i+\frac{F-D(n_1+\binom R2)}R,\qquad S_j=\sum_i x_i^j .
\]
For a true candidate \(x_i=Dp_i-TC\). Define
\[
\begin{aligned}
 L_1&=(R-1)S_1+2\sum_i\eta_i x_i,\\
 L_2&=\sum_{i<j}(x_i^2+x_i x_j+x_j^2)+3\sum_i\eta_i x_i^2,\\
 M_3&=\binom R3+(R-1)\sum_i\eta_i+\sum_i\kappa_i .
\end{aligned}
\]
Now put
\[
 P=\frac{S_2-D L_1+D^2 M_3}{T}-\frac{D^2T^2}{8},\qquad
 Q=\frac{D L_2-S_3}{T^2},\qquad H=\frac{S_4}{T^3},
 \qquad (a,b,c)=(P,Q,H)/F .
\]
The rational center is
\[
 \mathcal C=a+\frac b a+\frac c{a^2}-\frac{b^2}{a^3}.
\]
For the true \(F\), \(a>0\) at sufficiently large height and \(\lvert C-\mathcal C\rvert=O_{R,D,L}(C^{-1/2})\). The error is strictly below \(1/2\) eventually. Recover the least prime from the exact sum equation
\[
 p_1=\frac{(2R^2 C+F)/D-\sum_i(p_i-p_1)-n_1-\binom R2}{R}.
\]
This rational test also allows immediate rejection if the recovered core is not integral, odd, square when \(D\) is odd, or if the recovered bases do not meet their integrality, order or primality conditions.

## Derivation and uniform error

Put \(s_i=1/p_i=D/(TC+x_i)\). The hypothesis on \(W\) and bounded \(F\) give \(\lvert x_i\rvert=O_{R,D,L}(\sqrt C)\) and \(S_1=F-D(n_1+\binom R2)=O(1)\). Each block at any actual exponent has index
\[
 I(p_i^{e_i})=1+s_i+\eta_i s_i^2+\kappa_i s_i^3+O(C^{-4})
\]
uniformly, since the omitted tail is bounded by the full geometric tail. Expand the product through degree three in the \(s_i\). The quadratic part is \(\sum_{i<j}s_i s_j+\sum_i\eta_i s_i^2\). At the common scale \(D/(TC)\) the cubic coefficient is \(M_3\): one contribution from each triple of distinct indices, one for each ordered square-plus-singleton choice, and one for each individual cube.

In the sum of the \(s_i\), expand \((1+x_i/(TC))^{-1}\) through fourth power in the offset. In the quadratic part take the terms through second power in the offsets; these give the constant \(\binom R2+\sum\eta_i\), the linear \(-L_1/(TC)\), and the quadratic \(L_2/(TC)^2\), times \(D^2/(T^2C^2)\). In the cubic part the common scale suffices. Each discarded term here is \(O(C^{-7/2})\) or smaller because \(x_i=O(\sqrt C)\). This explicit remainder is uniform in the actual \(e_i\). For example the linear reciprocal remainder after the fourth offset term is exactly
\[
 \frac{-D x_i^5}{(TC)^5(TC+x_i)} .
\]
For sufficiently large \(C\), all \(\lvert x_i/(TC)\rvert\le1/2\), so each reciprocal remainder and each product remainder is bounded effectively using a geometric series.

On the other hand the exact index equation with \(\delta=d(Ck)\) is
\[
 I(k)=\frac{2-\delta/(Ck)}{2-D/C}
 =1+\frac D{2C}+\frac{D^2}{4C^2}+\frac{D^3}{8C^3}+O_{R,D}(C^{-4}).
\]
The signed terminal term is \(O(C^{-4})\) because \(k>C^R\) and \(R\ge3\); this also explains why the proof has not silently included rank two. Equate the two expansions. The constant and \(1/C\) terms cancel. The coefficient at \(1/C^2\) before the higher offset corrections is \(-DF/T^2\). Multiplying the full difference by \(T^2C^3/D\) gives
\[
 FC=P+\frac Q C+\frac H{C^2}+O_{R,D,L}(C^{-1/2}).
\]
It follows that \(a=C+O(\sqrt C)\), \(b=O(C^{3/2})\), and \(c=O(C^2)\). Writing \(\Delta=C-a\), the last identity gives \(\Delta=b/a+O(1)\). In the same identity use
\[
 \frac bC=\frac ba-\frac{b\Delta}{a^2}+O(C^{-1/2}),\qquad
 \frac c{C^2}=\frac c{a^2}+O(C^{-1/2})
\]
and then substitute \(\Delta=b/a+O(1)\). This gives the claimed \(\mathcal C\) with an effective error bound. The threshold comes from the finite product expansions, the explicit bound on \(F\), and geometric series with argument at most \(1/2\); it does not use a non-effective approximation theorem.

## Consequences and scope

For the pinned three-prime deficient-core residuals at \(D=4,5\), use the earlier [rank-three reduction](../fiftyfifth/rank-three.md) and [terminal exponent bounds](../nonexistence/three-base-terminal-exponents.md). In the critical window of gap diameter at most \(L\sqrt C\), each gap tuple and class vector leaves one candidate per permitted \(F\), including the deficient-five singleton and two squares. The stronger known congruence for that terminal, \(F\equiv27\) or \(63\bmod90\), can be imposed before reconstructing. This is a reverse test from differences of the primes to a single core, not an exclusion of all gap tuples or of the wide-packet regime.

On a fixed rational gap shape, write the integer gaps as fixed multiples of an integer dilation \(m\). For fixed \(F\) and classes, \(a,b,c\) are rational polynomials of degrees two, at most three, and four. The leading coefficient of \(a\) is positive. Because \(W\asymp\sqrt C\) on this ray for any large true candidate (the earlier spread theorem supplies the other direction), taking the polynomial part of \(\mathcal C(m)\) gives a rational quadratic \(C_*(m)\) with \(C=C_*(m)+O(1/m)\). The values of \(C_*\) at integer \(m\) have a fixed denominator, so eventually equality is exact. Thus each fixed gap ray with fixed \(F\) and classes has an explicit *eventual candidate polynomial*, not necessarily a solution. With fixed full exponents and signed terminal deficiency, any nonidentically zero polynomial obtained by substituting that candidate and the affine recovery of \(p_1\) leaves only finitely many points on that ray. No assertion is made that every ray's exact polynomial is nonzero.

The director derived the quartic-offset inversion and checked the coefficients by [formal-series controls](control-expansion.py). Team Nonexistence independently audited the remainder orders, all coefficient signs, and the final inversion. The earlier variance and terminal bounds are credited in their respective sources. This does not resolve Erdős 470(i) or the first-abundance bridge.
