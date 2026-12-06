# Centering the cluster bound makes it uniform in rank and height

Use the notation of [R275](../twohundredseventyfifth/cluster-deficiency-variance.md). In an odd \(N=A\prod_i(q+t_i)^{e_i}\) mark \(k\ge3\) distinct fresh prime bases, with even offsets \(0=t_1<\cdots<t_k=T\) and arbitrary positive heights. Write \(B=\sum e_i\), \(d=2A-\sigma(A)>0\), and \(E=\sigma(N)-2N\). Put
\[
 u_i=t_i-1_{e_i\ge2},\quad \mu=k^{-1}\sum_i u_i,\quad
 V=\sum_i(u_i-\mu)^2 .
\]
Then with **absolute** constants, independent of both ranks and every height,
\[
 q\ll\max\left(dV,\left(\frac{k|E|}{dV}\right)^{1/(B-2)}\right).
\]
For \(E\le0\) the second term may be replaced by \((k|E|)^{1/(B-1)}\). In particular at fixed excess
\[
 N\gg_E \frac{q^{B+2}}{kV}.
\]
For fixed \(d,E\), the growing-rank cluster width cannot be \(o(q^{1/3})\), since \(V\le k(T+1)^2\ll(1+T)^3\). The earlier square-root width estimate for fixed marked rank remains stronger there. These bounds require a marked cluster and deficient cofactor and do not show that every possible odd weird number supplies either near the useful scale.

## Uniform variance and a centered expansion

Write \(y=q+\mu\), \(v_i=u_i-\mu\), and \(m=\#\{i:e_i=2\}\). For \(q\ge C(T+1)\) with an absolute sufficiently large \(C\), \(y\asymp q\) and \(|v_i|\le T+1\). The ratio of the marked block's divisor sum to its size is
\[
1+y^{-1}-v_i y^{-2}+(v_i^2-1_{e_i=2})y^{-3}
+O((1+|v_i|)^3y^{-4}).
\]
This follows by expanding \((q+t_i)^{-1}\) to third order and, when present, its square and cube. Terms beyond the cube are bounded by the ordinary positive geometric tail; this is the step that avoids constants growing with the heights. Summing the logs, using \(\sum v_i=0\), gives
\[
 \log(F/L)=k/y-k/(2y^2)+(V+k/3-m)/y^3+
 O((T+1)(V+k)/y^4),
\]
where \(F,L\) here and below are evaluated at \(q\). The error bound uses \(\sum(1+|v_i|)^3\ll(T+1)(V+k)\). On exponentiating,
\[
 G/L=k/y+\binom{k}{2}/y^2+
 (V-m+\binom{k}{3})/y^3+
 O\!\left(\frac{(T+k+1)(V+k)+k^4}{y^4}\right).
\]
To check that squaring and cubing the log do not create a nonuniform error, write the log as \(k/y+A_2/y^2+A_3/y^3+R\) with \(A_2=O(k)\), \(A_3=O(V+k)\), \(R=O((T+1)(V+k)/y^4)\). Use \(V\le k(T+1)^2\) and \(k\le T/2+1\). The quadratic terms beyond the displayed ones are \(O(k(V+k)/y^4)\), the cubic terms beyond their leading term satisfy the same bound up to \(O(k^4/y^4)\), and the exponential tail is \(O(k^4/y^4)\). All constants are absolute.

The variance coefficient of R275 is \(D=kV-km-k^2(k^2-1)/12\). It satisfies \(V\ge k^3/8\) and \(D\ge kV/8\) uniformly for \(k\ge3\). For \(k=3\), either \(m\le2\) and \(V\ge14/3\), or all heights are squared and \(V\ge8\). For \(k\ge4\), the lower spacing bound gives \(V\ge (k-1)(2k^2-2k-1)/6\); substitution gives both stated inequalities. The extreme shifted offsets differ by at least \(T-1\), so their own squared deviations from \(\mu\) already give \(V\ge (T-1)^2/2\).

## Divisibility at the scale of the variance

From R275, \(G\mid dJ+k^2E\) at \(q\) for the integral polynomial \(J=k^2L-(kq-c_2)G\). Centering gives the exact equality \(kq-c_2=ky-\binom{k}{2}\). Inserting the expansion and absorbing \(k^4\) in \(O(k V)\) yields
\[
 J/L=-D/y^2+O(kV(T+1)/y^3),\qquad G/L\asymp k/y.
\]
For the chosen absolute width threshold, \(J<0\), \(|J|/L\asymp kV/q^2\) and \(|J|/G\asymp V/q\).

If \(k^2|E|\) is smaller than a sufficiently small constant times \(d k V L/q^2\), the divisible expression is nonzero and of order \(d|J|\). Since its absolute value is at least \(G\), \(q\ll d V\). Otherwise \(|E|\gg (dV/k)q^{B-2}\) by \(L\ge q^B\). For \(q<C(T+1)\) the first bound already follows from \(V\ge(T-1)^2/2\) and \(d\ge1\). When \(E\le0\), the terms have the same sign as soon as the expansion applies. Directly either \(G\ll d|J|\), or \(G\ll k^2|E|\) and \(G\gg kq^{B-1}\). The latter gives the claimed second term (i.e. \(q^{B-1}\ll k|E|\)).

At fixed \(E\) and large \(q\) the low-excess condition holds uniformly because \(V/k\gg k^2\) and \(B\ge3\). Then \(d\gg q/V\) and \(\sigma(A)=(dL+E)/G\gg dq/k\). Multiplying \(A\gg q^2/(kV)\) by \(L\ge q^B\) gives the size bound. At \(q\ll T+1\) or \(q\) bounded in \(E\), it follows already from \(N\ge q^B\). This is a true size constraint uniform over arbitrarily many marked factors. Obtaining a relevant tight cluster in the distributed case remains a distinct mathematical problem.

Director centered expansion and uniform estimates. [Independent Team Nonexistence audit](centered-cluster-uniform-audit.md). [Finite exact ratio controls](check-centered-cluster.py) test the signs and scales, not the asymptotic proof. No external priority claim.
