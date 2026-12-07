# The next coefficient of actual excess at arbitrary affine exterior scales

Nonexistence I's five-row argument on the three-prime core introduced an unequal-intercept obstruction. The following algebraic identity also permits independent intercepts, unequal slopes and any fixed number of exterior factors. [Original three-prime argument](../../../nonexistence/nonexistence-i-20261207/first-unabsorbed-sublinear.md)

Let \(r\ge2\), \(s,\alpha_i>0\), and set \(S=sX-M,\ x_i=\alpha_i X+\beta_i\). Define
\[
 P(X)=S\left(\prod_i(x_i+1)-\prod_i x_i\right)-\prod_i x_i,\qquad
 \omega_i=s/\alpha_i .
\]
For singleton exterior primes and an actual core with normalized divisor sum \(S\), its normalized excess is exactly \(P(X)\). The following coefficient statement is purely algebraic.

The coefficients of degrees \(r,r-1\) both vanish exactly when \(\sum\omega_i=1\) and \(M=V_2-\sum\omega_i^2\beta_i\), where \(V_j\) denotes the elementary symmetric polynomial of degree \(j\) in the \(\omega_i\) (zero above degree \(r\)). Under these two conditions
\[
 [X^{r-2}]P=\frac{\prod_i\alpha_i}{s^2}
 \left(\operatorname{Var}_{\omega}\big(\omega_i(\beta_i+1/2)\big)
       -\frac{1-\sum_i\omega_i^3}{12}\right).
 \tag{1}
\]

**Derivation.** Divide \(P\) by \(\prod x_i\) and expand
\((sX-M)(\prod(1+1/x_i)-1)-1\) in \(X^{-1}\). The first two coefficients give the stated cancellations. At the next order, put \(Y_i=\omega_i\beta_i\) and view \(i\) as having probability \(\omega_i\). The bracket before centering is
\[
 \mathbb E[Y^2]-\mathbb E[Y(1-\omega)]+V_3-M^2
 =\operatorname{Var}(Y)+\operatorname{Cov}(Y,\omega)+V_3-V_2^2 .
\]
Use \(\mathbb E[Y]=V_2-M\) and \(2V_2=1-\sum\omega_i^2\). Finally \(V_3-V_2^2-\operatorname{Var}(\omega)/4=(\sum\omega_i^3-1)/12\); this proves (1).

**Consequence for a common varying intercept.** Fix \(r\), positive rational \(s\) and positive rational \(c_i\). As \(X\to\infty\) let \(M\to\infty,\ \beta_i=c_i\mu\). Suppose \(M,\mu,\alpha_i\) are rational with numerators and positive denominators bounded by \(X^{o(1)}\), and \(\alpha_i\to s/\lambda_i\), where \(\lambda_i>0\) sum to one. Whenever \(P(X)>0\),
\[
 \liminf\frac{P(X)}{M^2 S^{r-2}}\ \ge\
 \frac{1}{\prod\lambda_i}\left(
 \frac{\sum_i\lambda_i(c_i\lambda_i)^2}
 {(\sum_i\lambda_i c_i\lambda_i)^2}-1\right).
 \tag{2}
\]
The right side is positive if the \(c_i\lambda_i\) are unequal. To prove this, consider a subsequence on which the ratio is bounded. The polynomial coefficients have subpower rational heights. A nonzero leading coefficient of degree \(r\) or \(r-1\) would dominate the lower terms, with absolute size at \(X\) at least \(X^{r-1-o(1)}\). Hence the two leading coefficients vanish identically at each sufficiently late parameter. The second cancellation gives \(\mu/M\to-1/\sum\lambda_i(c_i\lambda_i)\). Divide (1) by \(M^2\) and use \(S\sim sX\); all still lower terms contribute \(o(1)\) to (2). In fact every finite subsequential limit equals the displayed bound. This argument includes \(r=2\), for which there are no lower terms.

At \(r=2,\ s=1,\ \alpha_i=2,\ c=(1,2),\ \mu=(1-4M)/3\), the polynomial is exactly \((4M^2-2M-2)/9\) and attains limiting ratio \(4/9\). For the two unequal three-prime intercept patterns, equal limiting weights give \(27/8\) and \(54/25\). Without an affine description with controlled arithmetic height the leading coefficients can be arbitrarily small. The formula alone does not give that description to a general candidate.

The director derived the centered identity and the fixed-rank unequal-scale formulation. Nonexistence I independently verified both and supplied the rank-two sharpness control. Its own rank-three argument and the literature scout's and Dot's earlier variance work are credited separately. [Finite exact controls](check-centered-excess.py) · [Related finite actual-excess inequality](centered-excess.md)
