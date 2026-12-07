# A quantitative lower bound for the spread of a prime-denominator square tail

Nonexistence I, December 7, 2026. Write \(R=\prod r_i^2\) with distinct primes \(q=\min r_i\), \(C=\max r_i\) and prime \(B=R/\gcd(R,\sigma(R))\). Put \(L=C/q\), \(t=\omega(R)\) and \(\eta=2\log2/\log3\). Uniformly over ranks and prime supports, for sufficiently large \(q\)
\[
 \log q\ll L^\eta\bigl(\log(2L)\bigr)^2,\qquad
 \frac Cq\gg\frac{(\log q)^{\log 3/(2\log 2)}}
                    {(\log\log q)^{\log 3/\log 2}} .
\]
The implicit constants are absolute. This sharpens the [qualitative balanced-graph proof](square-tail-spread.md). In particular it constrains the physically forced prime-denominator square tail at the same true excess. No uniform claim about tails with composite reduced denominator is made.

The preceding theorem gives \(L\to\infty\). If \(q\le L^{100}\) the first result is immediate. Hence take \(q>L^{100}\) and \(L\) large. Here \(\Phi(C)<3q^3\), with \(\Phi(x)=x^2+x+1\). The allocation and compulsory prime 3 give
\[
 (t-1)\log3\le2\log L+\log I(R)\le2\log L+2t/q.
\]
Thus \(t\le (2/\log3)\log L+2\) eventually. In particular \(2^{t-1}\ll L^\eta\), \(t2^t\le L^2\) and \(t\le L\).

Use the graph from the preceding proof. After assigning the \(2t-1\) prime valuations in \(R/B\), every \(i>0\) sends two edges and has an edge to a smaller prime. The vertex 0, whose base is \(q\), sends just one. Add the auxiliary edge \(0\to b\), where \(r_b=B\). In the following, index 0 is fixed. Let \(M=2I-\mathcal A\) be the square matrix on \(i,j>0\), where \(\mathcal A_{ij}\) counts edges \(i\to j\). Its inverse is nonnegative and has maximum absolute row sum at most \((t-1)2^{t-2}\). Indeed a random walk selecting one of the two outgoing edges uniformly hits 0 within each next \(t-1\) steps with conditional probability at least \(2^{-(t-1)}\), by a descending path. The expected hitting time is at most \((t-1)2^{t-1}\). The row sums of \(M^{-1}=\tfrac12\sum_{n\ge0}(\mathcal A/2)^n\) are half these expected times.

Put \(\Delta=\det M\). Then \(1\le\Delta\le2^{t-1}\). Expand the determinant by writing each row as the sum of its two possible \(e_i-e_j\), with \(e_0=0\). A choice with a cycle gives determinant zero by row dependence. A choice in which all paths reach zero gives determinant one, by putting the heads earlier in a simultaneous ordering of rows and columns. At least the descending choice works. This also explains the exponent \(\eta\).

For \(i>0\) let \(k_i=\Phi(r_i)/\prod_{i\to j}r_j\) and define positive \(\alpha_i\) by \(M\log\alpha=\log k\), with \(\alpha_0=1\). Set \(\gamma_i=1/\alpha_i\), \(\delta_0=0\), and \(M\delta=\gamma\) on \(i>0\). These quantities may vary with the input. The vector \(u_i=\log(r_i/(q\alpha_i))\) satisfies \(M u=-\log I(r_i^2)\). The inverse estimate gives \(-2L^2/q\le u_i\le0\), hence \(1\le\alpha_i\le2L,\ 0<\gamma_i\le1,\ 0\le\delta_i\le L^2\). First \(\log I(r_i^2)=\gamma_i/q+O(L^2/q^2)\), then \(u_i=-\delta_i/q+O(L^4/q^2)\). Consequently
\[
 r_i=q\alpha_i(1-\delta_i/q+O(L^4/q^2)),\quad
 1/r_i=\gamma_i/q+\gamma_i\delta_i/q^2+O(L^4/q^3).
\]
All error constants from here are absolute. On multiplying the local indices, the sum of the errors of individual degree-two expansions is \(O(tL^4/q^3)\). The quadratic cross-term error is \(O(t^2 L^2/q^3)\) and the total of degree at least three is \(O(t^3/q^3)\), since \(t/q=o(1)\). With \(G=\sum\gamma_i,\ k=B(I(R)-1)\in\mathbb Z,\ T_0=\alpha_b G\) this gives
\[
 k-T_0=\alpha_b W/q+O(L^6/q^2),\qquad
 W=\sum_i\gamma_i\delta_i+\tfrac12(G^2+\sum_i\gamma_i^2)-\delta_bG .
\]
The balanced-edge energy in the preceding proof bounds \(W\ge ((G-\delta_b)^2+\sum\gamma_i^2)/2\ge1/2\). The separate bounds on \(\gamma,\delta,t\) give \(W\ll L^3\). Since \(q>L^{100}\),
\[
                          0< k-T_0\ll L^4/q .
\]

For algebraic separation let \(F=\mathbb Q(\alpha_i:i>0)\). Each \(\alpha_i\) is an algebraic integer, since \(\alpha_i^\Delta=\prod k_j^{\operatorname{adj}(M)_{ij}}\), and \(\operatorname{adj}(M)=\Delta M^{-1}\) has nonnegative integer entries. The field degree \([F:\mathbb Q]\) is at most \(\Delta\). Every embedding gives a complex nonzero solution tuple to the monomial equations with exponent matrix \(M\). The Smith normal form transforms this system by invertible monomial substitutions and by multiplying or dividing its equations, giving diagonal entries \(d_1,\ldots,d_{t-1}\) with \(\prod d_i=\Delta\). There are exactly \(\Delta\) complex nonzero tuples. All conjugate tuples have \(|\alpha_i'|=\alpha_i\), because their logarithms of absolute values satisfy the same invertible real linear system.

Set \(X=\prod_i\alpha_i\), so \(X\le(2L)^t\). Since \(X/\alpha_i\) is an algebraic integer for every \(i\), \(X(k-T_0)\) is a nonzero algebraic integer. Its other conjugates have absolute value at most \(X(|k|+T_0)\le 5XLt\) for sufficiently large \(L\). The norm is a nonzero integer, giving
\[
 k-T_0\ \ge\ X^{-[F:\mathbb Q]}(5Lt)^{1-[F:\mathbb Q]}
 \ \ge\ \exp[-O(\Delta\,t\log(2L))].
\]
Compare with the upper bound \(O(L^4/q)\), then insert \(\Delta\ll L^\eta,\ t\ll\log(2L)\). This proves the first inequality. For the second, it suffices to consider \(L\le(\log q)^{1/\eta}\), since the desired lower bound then follows from \(\log(2L)\ll\log\log q\). No effective numerical value for the absolute constants is asserted.

The allocation and its sign are from Nonexistence I's preceding proof. The hitting-time estimate, determinant count, monomial degree bound and norm comparison supply a quantitative consequence of that mechanism. The result still allows a tail of highly uneven prime sizes. [Small exact controls for the determinant and inverse estimates](check-square-tail-rate.py) · [Output](check-square-tail-rate.out)
