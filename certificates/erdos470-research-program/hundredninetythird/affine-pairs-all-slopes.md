# Effective joint separation for all rational affine slopes

Let \(N=Uq^{312}r^{312}\), with \(q,r\) distinct primes greater than 3 occurring to the exact exponent 312. Suppose that the signed deficit \(\Delta=2N-\sigma(N)\ne0\) is prime to 3, that neither marked prime divides \(\Delta\), and that \(3\mid U\) and \(U=bV^2\) for a fixed positive integer \(b\). For every fixed positive rational affine relation \(r=aq+t\), the joint input \(L=q^{312}r^{312}\) satisfies, at sufficiently large \(q\),
\[
\frac{N}{L^2}\gg_{a,t,b,\Delta}(\log q)^\epsilon,\qquad
\epsilon=\frac{1}{50\cdot624^4}.
\]
The constants are effective. The complementary rank is unrestricted. In Duet's exact D8/312 core the hypotheses hold with \(\Delta=8,\ b=313\), so this removes the earlier slope restriction. There is a quantitative extension to slowly varying rational relations below. No arbitrary odd weird number is known to satisfy the hypotheses.

## Choose the 3-adic orientation and normalize the exact pencil

Take \(R=\mathbb{Z}_{(3)}\), the rationals with denominator prime to 3. By reversing the pair if necessary, write \(q=x,\ r=ax+t\) with \(a,t\in R\), \(a>0\): one of \(a,1/a\) is in \(R\), and \(t=r-ax\) is integral at 3 in the selected orientation. The two marked primes are comparable at fixed relation and large \(x\). Set \(e=312,\ n=2e=624,\ f(X)=1+X+\cdots+X^e\), and
\[
L(X)=X^e(aX+t)^e,\qquad F(X)=f(X)f(aX+t).
\]
These polynomials are relatively prime over \(\mathbb Q\): the only roots of \(L\) are real, while \(f\) has no real zeros. Let \(T=L^{-1}\pmod F\), of degree less than \(n\), and \(S=(LT-1)/F\).

We prove that \(T,S\in R[X]\). When \(a\in R^\times\), both polynomial degrees are preserved modulo 3 and \(f(z)=1\) for all \(z\in\mathbb F_3\). Their reductions are coprime because \(L\) only vanishes at \(0,-t/a\), so the Sylvester determinant is a local unit. The case \(a\in3R\) is handled in the next section. In either case \(F\) has a nonzero reduction. Hence once \(T\in R[X]\), the same holds for the polynomial \(S\): if \(S\) had a denominator divisible by 3, multiply \(F S=LT-1\) by the smallest positive power of 3 clearing it at 3 and reduce for a contradiction in \(\mathbb F_3[X]\).

Let \(D>0\) clear the rational coefficient denominators of \(T,S\), with \(3\nmid D\). With \(P=DT,\ Q=DS\) one has \(LP-FQ=D\). At an actual integer \(x\), the input and output \(L(x),F(x)\) are integers and relatively prime, since any prime in their gcd divides \(\Delta\) and must be marked. Thus
\[
2DU=\Delta P(x)+J F(x)
\]
for some integer \(J\). Write \(\lambda=J/(2D)\). Modulo 3, the exact divisor-value relation \(U=(\Delta/2)T(x)+\lambda F(x)\) and \(3\mid U\) force \(\lambda=-(\Delta/2)T(x)\), because \(F(x)=1\) over the prime field. Hence the normalized polynomial reduces, up to a nonzero scalar, to \(T-T(x)F\).

## Recover the inverse when the slope loses degree

Suppose \(a\in3R\setminus\{0\}\). The actual marked prime \(r>3\) makes \(t\) a local unit. First compute \(T_x=L^{-1}\pmod{f(X)}\) over \(R\) with degree less than \(e\). Here \(aX+t\) is a unit modulo \(f(X)\) locally, so \(T_x\equiv X\pmod3\) using \(t^e=1\) and \(X^{e+1}=1\pmod f\).

In the chart \(Y=aX+t\), the inverse at \(f(Y)\) is \(a^e T_r(Y)\), with \(T_r=((Y-t)^eY^e)^{-1}\pmod{f(Y)}\). This inverse is integral in \(R\), since \(f(0),f(t)\) are units and \(f\) is monic. The correction \(B(Y)\) of degree less than \(e\) is the rational remainder
\[
B(Y)=\frac{a^{2e}T_r(Y)-a^e T_x((Y-t)/a)}{a^e f((Y-t)/a)}
\pmod{f(Y)}.
\]
Its numerator is in \(aR[Y]\) since \(\deg T_x<e\). Its denominator reduces to the unit \((Y-t)^e\) in \(\mathbb F_3[Y]/(f)\). It follows that \(B\in aR[Y]\). The polynomial
\[
T_x(X)+f(X)B(aX+t)
\]
is the desired inverse in both charts and has degree less than \(2e\). To justify the gluing, the two factors \(f(X), f(aX+t)\) are coprime: all roots of the first in an algebraic closure of \(\mathbb Q_3\) are integral, and at each of them the second reduces to the unit \(f(t)\). Thus \(T\equiv X\pmod3\) at a nonunit slope, even though both original degrees drop modulo 3.

The normalized polynomial at such a slope is \(K(X)=X+\gamma f(X)\), with \(\gamma=-x\ne0\) in \(\mathbb F_3\). It is squarefree of exact degree 312 for either \(\gamma=1,2\). Indeed \(Z=(X-1)K=X^2-X+\gamma(X^{313}-1)\) satisfies \(XZ'-313Z=X^2+\gamma\) modulo 3. At \(\gamma=1\), any common root of \(Z,Z'\) has \(\theta^2=-1\), so \(\theta^{312}=1\) and \(Z'(\theta)=2\theta\ne0\). At \(\gamma=2\), the candidates are \(1,-1\); \(Z'(-1)\ne0\), and \(K'(1)=1\) because \(f'(1)=312\cdot313/2\equiv0\pmod3\). This gives 312 simple roots. At a unit slope, the eight admissible reductions were previously checked twice and have at least 618 simple roots. They apply to the present signed deficit by the nonzero scalar and the same residue condition. [Exact singular-chart controls](check-singular-charts.out) · [Unit-slope replay](../hundredninetysecond/positive-index-separation.md)

## Lift and bound the actual joint index

Let \(G\) clear coefficient denominators of \(F\), with \(3\nmid G\). The integer polynomial \(W=G(\Delta P+JF)\) gives \(W(x)=2bDG V^2\). Its reduction differs from the normalized reduction by the local unit \(2DG\). Each simple root in the reduction must come from an exponent-one factor in characteristic zero, by reducing primitive integer factors. This statement is still valid when leading degrees drop. Consequently in an integer decomposition \(W=AgH_1^2\), the squarefree \(g\) has degree at least 312 and at most 624. Since \(W(x)>0\), multiplying \(Ag(x)=2bDG(V/H_1(x))^2\) by \(2bDG\) produces an integer square. This is the same effective hyperelliptic specialization as before, now for every fixed rational affine relation.

For readers wanting a quantitative moving-parameter result, write \(a=A_0/c,\ t=B_0/c\) with \(A_0,c\) positive integers and \(3\nmid c\). Put \(H=2+A_0+|B_0|+c\), \(G=c^e\), \(m=2n=1248\), \(M=2e(m+1)=779376\). The integer polynomials \(GL,GF\) have coefficient heights \(O(H^e)\). Their Sylvester determinant \(D_*\) has height \(O(H^{em})\), and the cofactors have height \(O(H^{e(m-1)})\). Its adjugate gives a scaled integral inverse with denominator \(D_*\); for \(T,S\) the numerators acquire the factor \(G\). Since \(T,S\in R[X]\), stripping the entire 3-part from \(|D_*|\) supplies an allowed \(D\), and both \(P,Q\) have height \(O(H^{em})\). Hence \(W\) has height \(O_\Delta(H^{e(m+1)}(1+|J|))\).

The integer factor \(Ag\) has height at most a fixed degree-dependent constant times that of \(W\). For example its Mahler measure is at most that of \(W\) by multiplicativity and the lower bound one for the measure of a nonzero integer polynomial. The coefficient bound in terms of Mahler measure and the upper bound \(\mathrm M(W)\le\|W\|_2\) give the assertion. Thus the polynomial \((2bDG)Ag\) used in the integral square equation has height \(O_{b,\Delta}(H^M(1+|J|))\). The Bérczes–Evertse–Győry bound yields
\[
\log x\ll_{b,\Delta}\Big(H^M(1+|J|)\Big)^{50n^4}.
\]
At fixed \(a,t\) this already forces \(J\) unbounded along any sequence of solutions with \(x\to\infty\). More generally take \(H\le(\log x)^{\epsilon/[2(M+em)]}\). For \(x\ge2H\), \(r\ge x/(2H)\), so \(|\Delta P(x)|/F(x)\ll_\Delta H^{e(m+1)}/x\to0\). Positivity of \(U\) forces \(J\ge0\), and the height bound forces \(1+J\gg_{b,\Delta}(\log x)^\epsilon/H^M	o\infty\), ruling out \(J=0\) for sufficiently large \(x\). Using \(D\ll H^{em}\) gives
\[
\frac{N}{L(x)^2}=\frac{U}{L(x)}
\gg_{b,\Delta} \frac{J}{D}
\gg_{b,\Delta} \frac{(\log x)^\epsilon}{H^{M+em}}
\ge (\log x)^{\epsilon/2}
\]
up to a fixed positive factor. The growth window is tiny but explicit. It makes no claim about arbitrary varying affine relations. [Effective height source and rational specialization](../literature/fixed-exponent-height.md)

Duet proposed the exact paired-block direction. The director derived and checked the two-chart recovery, the all-slope extension, and the moving-parameter bound. Both team leads independently checked the singular calculation; Team Existence separately computed the two squarefree reductions, and Team Nonexistence audited the quantitative coefficient bounds. Exact rational controls also check integrality of the inverse and quotient at smaller exponents and fractional slopes. The unrelated witness search and final independent referee requirements are unchanged. No solution to the original question is claimed.
