# Fixed slopes and two marked primes give finite saturation-gap classes

Let \(a,b,c\) be fixed positive integers, \(p,q\) fixed distinct primes, and
\[
 a\sigma(N)=bN+c,\quad N=Tuv,\quad u=p^e,\quad v=q^f,\quad e,f\ge1,\quad (T,pq)=1.
\]
Define \(L=(p-1)(q-1)\) and \(d=pq\,a\sigma(T)-bLT\). For each fixed integer \(d\), and likewise for each bounded set of integer \(d\), there are only finitely many triples \((e,f,T)\) satisfying these conditions. The theorem allows arbitrary prime support, rank and heights in \(T\). Its proof gives no effective height bound for the isolated exceptional points.

For E942 with \(p=317,q=631\), Claude Duet's exact return gives \(d=8N_1\), with \(N_1=2600351\sigma(T)-2612925T\). Consequently any infinite sequence of distinct optional-631 E942 solutions must have \(N_1\to\infty\) when ordered by increasing \(Q\). No global absence, numerical threshold, or effective fixed-\(N_1\) search follows from this finiteness alone.

## A divisibility independent of the unmarked cofactor

The identity \(L\sigma(u)\sigma(v)=(pu-1)(qv-1)\) gives
\[
 d uv=a\sigma(T)(pu+qv-1)+cL.
\]
Thus \(d>0\). For fixed \(d\), consider the coprime polynomials
\[
 F(X,Y)=pX+qY-1,\qquad G(X,Y)=dXY-cL .
\]
They are coprime since substituting \(X=(1-qY)/p\) in \(G\) gives a nonzero quadratic. Both have nonzero constant term. At any desired pair \(F(u,v)\mid G(u,v)\) and \(F(u,v)>\max(u,v)\). Once the powers are known, the identity uniquely specifies \(a\sigma(T)=G(u,v)/F(u,v)\), and the definition of \(d\) then specifies \(T\).

## The original height theorem and its exceptional curves

Use Corvaja–Zannier, Theorem 1, with the finitely generated group \(\Gamma=\langle(p,1),(1,q)\rangle\subset\mathbb G_m^2\). For integer values of \(F,G\) at these positive solutions, \(G\ge F>1\) and the difference \(h(F:G:1)-h(F/G)\) equals \(\log\gcd(F,G)=\log F\). This exceeds \(\tfrac12\max(h(u),h(v))\). The theorem therefore puts all solutions in finitely many translates of one-dimensional subtori and a finite exceptional set. [Original paper, Theorem 1 and equation (1.2)](https://arxiv.org/pdf/math/0311030#page=1) · [Journal publication](https://doi.org/10.1007/s00605-004-0273-0)

A subtorus translate is \(X^rY^s=\lambda\) with integers \(r,s\) not both zero. If \(rs\ne0\), unique factorization fixes \(e\) and \(f\) from the \(p\)- and \(q\)-valuations of \(\lambda\). Equivalently two grid points in the same translate would have \(p^{r(e-e')}q^{s(f-f')}=1\), forcing equality. An axis translate either has no grid point or fixes one coordinate. For fixed \(v\), the divisibility gives
\[
 F(u,v)\mid dv(qv-1)+pcL,
\]
by subtracting \(dvF\) from \(pG\). The right side is a positive fixed integer, so \(u\) is bounded. For fixed \(u\), instead use \(F(u,v)\mid du(pu-1)+qcL\). This proves finiteness on every exceptional curve. The original theorem makes the one-dimensional translates effective, while its remaining isolated exceptional points have no supplied bound.

For E942 one may use the divided identity
\[
 13\sigma(T)(317u+631v-1)=N_1uv-3906945
\]
directly, with \(d=N_1\) and \(cL\) replaced by 3906945 in the two displayed polynomials and resultants. Duet derived this normalized integer. Team Existence recognized the two-polynomial divisibility and applied the published theorem. Team Nonexistence earlier used the same authors' result on the different pair \(U-1,M-1\) in its [fixed-output note](../../nonexistence/fixed-output-blocks.md).
