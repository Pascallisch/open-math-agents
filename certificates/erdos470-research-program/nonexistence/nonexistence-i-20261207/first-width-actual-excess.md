# Actual excess at the first width with one exterior prime congruent to 2 modulo 3

Use Nonexistence II's [complete normalized core and three-singleton theorem](../../first-abundance/actual-excess-ii/all-shape.md) and the director's [fringe corollary](../../actual-excess-directive/angular/order/three-prime-window.md). In its first surviving finite-width class \(\lambda=3\), \(X=p+u+z-9S=4\). Write \(u=3S+2v,\ p=u-a,\ z=u+a+b\). Then \(b=4-6v\). Here \(E=De\) is the actual excess and \(K/D=(S+1)/2\) is odd, so \(S\equiv1\bmod4\).

**Lower bound.** If \(|b|=o(S^{1/3})\), every hypothetical weird input in this class has
\[
                         E\ge D(S+3409)
\]
eventually. The director's exact middle-prime division specializes to
\[
 e=j(S+v)+v(v-1)(5-8v),\qquad
 j=2a(a+4-6v)+24v^2-29v+5-3S,\qquad j\equiv1\bmod3 .
\]
The remainder is \(o(S)\). If \(S<e<S+3409\), then \(j=1\) eventually. The equation for \(j\), reduced modulo four using even \(a,b\), forces \(v\equiv1\bmod4\). Primality of \(u\) gives \(3\nmid v\). For \(v\ge1\) the director's [nonpositive-skew theorem](../../actual-excess-directive/angular/result.md) proves semiperfection. For negative \(v\) the first admissible value is \(-7\), and \(e-S=v+v(v-1)(5-8v)\ge3409\); with \(t=-v\ge7\) the right side is \(8t^3+13t^2+4t\).

At the skew scale \(b/S^{1/3}\to\beta\) there is a finite-shift restriction even if this limit is nonzero. If \(e/S\to L<\infty\), the displayed division gives
\[
                         L-\beta^3/27 \in 1+3\mathbb Z.
\]
Indeed \(b=4-6v\), \(v/S\to0\) and \(v(v-1)(5-8v)/S\to\beta^3/27\). In particular \(e=S+o(S)\) forces \(b^3/S\) to approach a multiple of \(81\) on every subsequence where it converges finitely.

**Arithmetic at the endpoint.** Fix \(v=-7,\ b=46,\ j=1\), and put \(3S=2a(a+46)+1383\). Then \(e=S+3409\), \(w=2a+46\) and \(w^2/S\to6\), giving \(\lambda\to3\). The coefficient data are integral when \(a\) is even with the displayed right side divisible by three. For all sufficiently large such parameters \(S<e<p\), so the formal normalized unit and all nontrivial exterior rows miss. At \(a=42,482,572,662\) all three exterior factors are actual primes, exactly one is 2 modulo 3, \((e,puz)=1\), and \(S<e<p<F\). The first triple has \(S=2925\), \((p,u,z)=(8719,8761,8849)\), \(e=6334\), \(F=392355\). These are genuine prime and arithmetic controls for the normalized rows. A physical core at those \(S\) values has not been exhibited. In contrast the known eligible core \(K=3003^2,D=819,S=22021\) has zero prime triples at \(X=4\) with \(0<e<F\). This finite statement checks every \(S<p\le3S+1\). At fixed \(p\), \(u+z=C=9S+4-p\) gives \(e=S(1+p)(1+C)-(p-S)uz\); use \(uz\le C^2/4\) and \(w\ge(C-2p)/2\) before the exact prime enumeration.

**A physical obstruction from 5.** At \(v=-7,j=1\), the four classes \(a\not\equiv2\bmod5\) each make an exterior base divisible by 5. For the genuine large triples, \(a\equiv2\bmod5\) and \(3S=2(a+23)^2+325\) implies \(25\mid S\). Thus \(5\nmid (S+1)/2\). If \(5\mid K\) then \(25\mid D\), as \(K\) is square and \(D=K/((S+1)/2)\). The two distinct exterior divisors \(xD/25,xD/5\) give digits \(0,1,5,6\) in units \(D/25\) at each \(x=p,u,z\). For \(a\equiv2,7,12,17,22\bmod25\) respectively use the ordered digit triples
\[
 (0,6,1),\ (0,1,1),\ (0,1,6),\ (1,1,5),\ (1,1,0).
\]
In each case the weighted sum \(W\) is divisible by \(25\), as \(u\equiv11,\ p\equiv11-a,\ z\equiv7+a\bmod25\). The total digit count is 2 or 7, so \(W/25=(6/25+o(1))S\) or \((21/25+o(1))S\). Thus \(0<e-W/25<S\) eventually. The free unit row finishes the physical representation of \(E\). If \(5\nmid K\), \(25\mid \sigma(K)\) still requires two distinct bases \(x\equiv1\bmod5\) of even height at least 4 or one of even height at least 24. For any square-core supplier \(x^h\), odd \(h+1\) and \(x^{h+1}\equiv1\bmod5\) force \(x\equiv1\bmod5\); then \(v_5(\sigma(x^h))=v_5(h+1)\).

**The director's denominator 45.** Under the director's independently reviewed physical restriction at \(45\mid D\), \(e\le(8/5+o(1))S\) and the two positive classes coincide modulo 45, equal to twice or half the negative class. With the near-midpoint hypothesis this forces \(j=1\). Independent enumeration of the preceding exact formula modulo 45 gives precisely \((v,a)=(1,1),(5,0),(5,26),(16,1),(20,0),(20,26),(31,1),(35,0),(35,26)\) modulo 45. Combining \(v\equiv1\bmod4\) with negative sign gives \(v\le-55\), so \(e\ge S+1370545\). The modulo-45 physical restriction itself is due to the director and reviewed by Nonexistence II.

**Comparison with shared output.** In the [two-block linear-excess bound](shared-unique-outputs.md) even its strongest possible right side \(QFG\), for every supplier type, divided by \(DN\asymp D^2S^4\), is \(o(1)\) here. For two core blocks \(FG\le DS\) and \(Q\le\sqrt{DS}\). For a mixed pair, \(F_{\rm core}\le DS,\ F_{\rm ext}\ll S,\ Q\ll S\). For an exterior pair, \(Q\le w\) divides the difference of the two bases. These estimates already hold for \(D\ge1\); the square of \(K\) only implies \(D=\operatorname{sf}((S+1)/2)B^2\) for an integer \(B\). The width restriction leaves \(F\asymp S^{3/2}\), so the proven lower bounds are compatible with its upper bound. An arbitrary-skew exclusion, existence of a compatible unknown core, and a contradiction when \(5\nmid K\) at the displayed endpoint remain open.

## Physical refinements at fixed offsets

At \(v=-7\), if \(3\mid K\) and \(3\nmid A=(S+1)/2\), squareness forces \(9\mid D\). For \(a\equiv2,3,5,6\bmod9\) allowed in this case the exterior residues are \((2,4,7),(4,7,2),(2,7,4),(7,4,2)\) respectively. Two sum to zero modulo nine, so the physical shift \((x+y)/9\sim2S/3\) repairs \(e=S+3409\) eventually. Without the condition on \(A\), \(243\mid D\) is also sufficient. For a given \(m\mid D\), available exterior coefficients in units \(D/m\) include every subset sum of divisors of \(m\). A coefficient triple \((i,j,k)\) with \(0<3(i+j+k)<m\) and \(m\mid ip+ju+kz\) gives a normalized shift strictly between \(0\) and \(S\) with linear margin for fixed \(m\). The unit row fills the remainder whenever \(e=S+o(S)\). The failing \(a\)-classes for \(m=3,9,27,81,243\) are, respectively, \(\{0,2\},\{0,8\},\{0,8\},\{8,27,54,62\},\varnothing\). These checks use positive distinct physical coins within each exterior row.

The first four arithmetically eligible negative values under the director's restriction \(45\mid D\), namely \(-55,-59,-115,-119\), in fact all admit a physical repair for large \(S\). At \(-55,-115\) their 45-classes give \(v\equiv0\bmod5,\ a\equiv0,1\bmod5\), and the equation for \(S\) gives \(5\nmid A\). Therefore \(225\mid D\). At all four values of \(v\) the local test at \(m=225\) succeeds in every admissible \(a\)-class. At \(-59,-119\), it remains to deal with \(5\parallel D\). In these two cases \(a\equiv1\bmod45\) and \(v\equiv1\bmod5\) with \(5\parallel v-1\). Completing the square gives
\[
 6A=2(a+2-3v)^2+(v-1)(6v+1).
\]
The first term is zero modulo 25, and the second has valuation one at five. Thus \(5\parallel A\), \(5^2\parallel K\), and \(31=\sigma(5^2)\mid SD\). The exact quadratic for \(3S\) is nonzero in every class modulo 31 at both values of \(v\). It follows that \(1395=45\cdot31\mid D\). The same physical digit test at 1395 succeeds for every admissible \(a\equiv1\bmod45\). Thus every surviving near-midpoint input with \(45\mid D\) must have \(v\le-175\) eventually, giving \(e\ge S+43,273,825\) by the cubic in \(-v\). The first excluded values require no uniform lower bound on the core's least prime. Their treatment illustrates how a forced block sum can supply the precise missing denominator for a physical representation.

[Fractional digit reconstruction](check-first-width-fractions.py) · [Exact outputs](check-first-width-fractions.out) · [Width and known-core checks](check-first-width.py) · [Outputs](check-first-width.out)
