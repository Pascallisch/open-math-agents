# Joint positive-index separation for the exact deficiency-eight core

Fix an integer affine pair \(q=x,\ r=ax+t\) with \(a>0\) and \(3\nmid a\). Assume both distinct fresh primes occur to exponent 312 in the exact core \(C=B\prod p_i^{312}\), \(\sigma(C)=2C-8\), where \(B=9\cdot313\cdot17047^4\cdot2159636974787^2\). Put \(L(X)=(X(aX+t))^{312}\) and \(F(X)=F_{312}(X)F_{312}(aX+t)\), where \(F_{312}=1+X+\cdots+X^{312}\). Then the cofactor of both blocks has the uniform bound
\[
\frac{C}{L(x)}\gg_{a,t} L(x)(\log x)^{1/(50\cdot624^4)}
\]
for large \(x\) in the stated family. There is no height or complementary-rank bound in the hypotheses and no exceptional fixed index. The log exponent is weak, but this is a separation for the **joint input product**, which does not follow from the previously checked separate one-block bounds. The constants are effective. [One-block result](../hundredeightyfifth/marked-block-quotient.md)

## The actual reduced family selects the polynomial

Let \(D=|\operatorname{Res}(L,F)|\). It is a 3-adic unit whether or not it is odd, since the two polynomials have full degree modulo 3 and \(F_{312}(z)=1\) for every \(z\) in the prime field. In particular neither root of the reduced \(L\) is a root of the reduced \(F\). The Sylvester adjugate and evaluated coprimality give \(P,Q,J\) by the same [direct affine-marked identity](odd-resultant-affine-blocks.md), now using 3-adic rather than 2-adic invertibility. Thus \(T=P/D\) is the reduced inverse of \(L\) modulo \(F\), and
\[
W(X)=8P(X)+JF(X),\qquad W(x)=626D V^2,
\]
since the complement \(U=C/L(x)=313V^2\). It is also divisible by 3. Set \(\lambda=J/(2D)\); modulo 3 the polynomial \(W/(2D)\) is \(T+\lambda F\). The observed residue \(x\) is a unit, as is \(ax+t\). At this residue \(F(x)=1\), so \(\lambda=-T(x)\) in the prime field, not arbitrary.

There are eight applicable combinations of \(a,t,x\) modulo 3. Exact finite-field arithmetic gives the following degrees of the reduced polynomial and its gcd with its derivative. The second replay uses separate Euclidean routines from Team Existence's earlier check.

| \(a,t,x\) mod 3 | \(\lambda\) | degree | gcd degree |
|---|---:|---:|---:|
| 1,0,1 | 2 | 624 | 1 |
| 1,0,2 | 1 | 624 | 3 |
| 1,1,1 | 1 | 624 | 2 |
| 1,2,2 | 1 | 624 | 2 |
| 2,0,1 | 2 | 624 | 0 |
| 2,0,2 | 2 | 624 | 0 |
| 2,1,2 | 0 | 622 | 1 |
| 2,2,1 | 2 | 624 | 1 |

A degree-\(n\) polynomial with derivative gcd degree \(g\) has at least \(n-2g\) simple roots over the algebraic closure. Indeed, each root of multiplicity \(m\ge2\) contributes at least \(m-1\) to the gcd degree and \(m\le2(m-1)\). This also works in positive characteristic. All the displayed reductions therefore have at least **618 simple roots**, including the degree-drop row. [First replay](stage-pencil-mod3.py) · [Exact output](stage-pencil-mod3.out) · [Independent implementation replay](replay-pencil-native.out)

## Lift the simple-root count despite the degree drop

Factor \(W=A\prod g_i^{m_i}\) in integer content \(A\ne0\) and distinct primitive irreducible polynomials \(g_i\). Its reduction is nonzero, and reduction of a primitive factor is nonzero, though it may be constant. Any simple root of the reduction belongs to the reduction of a factor with \(m_i=1\). Counting degrees of those factors shows there are at least 618 characteristic-zero simple roots. No claim about a discriminant being a unit is needed. In particular write \(W=A f H^2\), with squarefree \(f\) of degree at least 618 and at most 624, and with \(f,H\) integral.

At the actual \(x\), \(H(x)\ne0\) since \(W(x)>0\). Therefore
\[
(626D) A f(x)=\left(\frac{626D V}{H(x)}\right)^2.
\]
The right side is the square of a rational number and the left side is an integer. A rational square root of an integer is an integer, so this is an integral hyperelliptic equation with a squarefree polynomial.

Uniformity in \(J\) follows without an effective factorization. At fixed \(a,t\) the coefficients of \(W\) are \(O_{a,t}(1+|J|)\), and for \(J\ne0\) the leading coefficient is exactly \(J a^{312}\), since \(\deg P<624\). The Cauchy root bound thus confines its complex roots to a fixed disk. For \(J=0\) the polynomial is fixed. Its integer factor \(Af\) has leading coefficient bounded by that of \(W\) in absolute value, since the leading coefficient of \(H^2\) is a nonzero integer. Its roots are a subset of those of \(W\), so elementary symmetric sums bound every coefficient of \((626D)Af\) by \(O_{a,t}(1+|J|)\). Apply the [effective hyperelliptic height theorem](../literature/fixed-exponent-height.md) for degree at most 624 to obtain \(\log x\ll_{a,t}(1+|J|)^{50\cdot624^4}\). Positivity and \(\deg P<\deg F\) ensure \(J\ge0\) for large \(x\). The log estimate forces \(J\) to grow, after which \(2DU=8P(x)+JF(x)\gg J L(x)\) proves the claim. This does not extend to \(3\mid a\) without a different control, does not cover unrestricted pairs with varying affine coefficients uniformly, and does not rule out the exact core.

Attribution: Duet proposed the paired exact setting, Team Existence found the initial modulo-3 residues, and the director derived the full pencil check, root-lifting argument and effective joint separation. Team Nonexistence independently checked the lift, squarefree specialization and uniformity; the two exact output replays agree.
