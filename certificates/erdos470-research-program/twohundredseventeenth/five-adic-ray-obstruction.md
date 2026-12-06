# A 5-adic obstruction to every fixed critical-width ray in the 5→4 terminal

**Theorem.** Retain the pinned three-exterior-prime terminal with \(d(C)=5\), \(d(Ck)=4\), and exterior exponent profile \((1,2,2)\), where the singleton may be any of the three bases. Let \(W=p_3-p_1\), and let \(W=mB\), with \(m=\gcd(p_2-p_1,p_3-p_1)\) and \(B=(p_3-p_1)/m\) the primitive gap diameter. Fix \(L>0\) and restrict to \(W\le L\sqrt C\). For every prescribed primitive gap shape, only finitely many terminals occur, effectively. More uniformly, in this window

\[
m\ll_L B^{48},\qquad C\ll_L B^{98}.
\]

Thus even a shape that varies with \(C\) must have primitive diameter growing at least as a positive power of \(C\). The theorem rules out an *identically satisfied polynomial* on any fixed ray, not every isolated point on that ray, and does not cover the unbounded-width regime with variable variance integer. No result about all odd abundant numbers follows from this alone.

## Polynomial part on a ray

Use the recovered-ray formula of [R213](../twohundredthirteenth/critical-gap-inversion.md) with \(R=3,D=5\), and write the centered gap coordinates as \(g_i m\), \(\sum g_i=0\). One may scale the \(g_i\) by a rational factor if one inversely rescales the dilation variable. Use \(n=5m\), so \(x_i=g_i n+(F-20)/3\), set \(V=\sum g_i^2\), \(U=\sum g_i^3\), and let \(s\) be the centered coordinate of the singleton. The variance integer is \(F=5(\sum p_i+4)-18C\), positive and bounded in the critical-width window; the [earlier residue computation](../nonexistence/singleton-two-squares.md) gives \(F\equiv27,63\pmod{90}\). We only require \(5\nmid F\) for the main obstruction.

Taking the polynomial part of the R213 rational center gives \(C_*(n)=\alpha n^2+\beta n+\gamma\), where

\[
\begin{aligned}
\alpha&=V/(6F),\qquad \beta=5s/(3F)-U/(6V),\\
\gamma&=25/12-F/36-125/(9F)-5s^2/(2V)+5Us/(3V^2)-F U^2/(6V^3).
\end{aligned}
\]

For an algebraic check, in the R213 polynomials \(P,Q,H\), the coefficient lists needed are \(P_2=V/6\), \(P_1=5s/3\), \(P_0=(3v^2-50v-550)/6\), \(Q_3=-U/36\), \(Q_2=((45/2-3v)V-15s^2)/36\), \(H_4=V^2/432\), with \(v=(F-20)/3\). Here \(\sum g_i^4=V^2/2\) for a centered triple. In \(P/F+Q/P+FH/P^2-FQ^2/P^3\) use these coefficients for its quadratic, linear, and constant terms. The exterior base polynomials are

\[
p_i(n)=\frac{18C_*(n)+F-20+3g_i n}{15}.
\]

The exact terminal equation after these substitutions is a rational polynomial equality. If it held identically, at any zero of \(f(n)=C_*(n)-5/2\) it would give

\[
\prod_i (F+25+3g_i n)^{e_i}=4\cdot3^5\cdot5^4.
\tag{1}
\]

Indeed the geometric-sum term is multiplied by \(2C_*-5\), so disappears, leaving \(5\prod p_i^{e_i}=4\). Equivalently, the difference in (1) has zero remainder upon division over the rationals by \(f\). Once \(f\) has 5-integral coefficients and unit leading coefficient, this division is already valid over the rationals integral at 5, and hence in each residue ring used below. For the nonidentity step, the same argument works with any integer terminal target in place of 4 because the right side is still divisible by \(5^4\).

## Why the identity fails

Scale the rational centered shape to have all coordinates integral at 5 with at least one unit. Then \(V\) is a unit, since the reduced quadratic form \(2(a^2+ab+b^2)\) for a centered triple is anisotropic modulo 5. This scaling changes neither identity nor its failure. Thus \(f\) has integral coefficients at 5 and unit leading coefficient.

If one reduced coordinate is zero, rescale the other two to 1 and −1 modulo 5. Then \(V\equiv2\), \(U\equiv0\), and the monic equation for a root reduces to \(n^2-F^2/2=0\pmod5\). This is irreducible. All three factors on the left of (1) are nonzero in its quadratic quotient over the field with five elements, whereas the right side is zero. This excludes that case.

Otherwise the nonzero centered triple has exactly one repeated residue, since three distinct nonzero residues sum to the negative of the omitted nonzero residue. Normalize the unique residue coordinate to be exactly 1. Then the two repeated coordinates are \(-1/2+x,-1/2-x\) with \(x\equiv0\pmod5\). Put \(n_0=-(F+25)/3\). Substituting \(V=3/2+2x^2\), \(U=3/4-3x^2\) shows that \(f(n_0)\equiv0\pmod5\) and \(f'(n_0)\equiv-1/4\pmod5\). The simple root lifts uniquely modulo 625 to \(n_*\equiv n_0\pmod5\). At this root, only the numerator belonging to the unique coordinate can vanish modulo 5. Its valuation, truncated at four, is precisely that of \(f(n_0)\) because \(f(n_0)-f(n_*)=(n_0-n_*)(\alpha(n_0+n_*)+\beta)\), and the bracket is a unit.

- If the singleton is one of the repeated coordinates, the value at \(n_0\) differs from the value for \(s=1\) by
\[
5(s-1)n_0/(3F)-5(s^2-1)/(2V)+5U(s-1)/(3V^2).
\]
Dividing by five and reducing gives \(1/6+1/4-1/6=1/4\). The value for \(s=1\) is zero modulo 25, so the unique coordinate's numerator has valuation one. Its exponent is two, giving total valuation two, in contradiction to (1).
- If the singleton is the unique coordinate, set \(X=x^2\). At \(X=0\) the exact value of \(f(n_0)\) is \(-125/(12F)\). Its first derivative in \(X\) modulo 5 is \(2F/9\): modulo 5 its expression divided by \(F\) is \(V/54+U/(18V)-1/36-U^2/(6V^3)\). The value is congruent to its first-order expansion modulo \(5^{2v_5(X)}\), since all denominators remain units. If \(v_5(x)=1\), its valuation is two; if \(v_5(x)\ge2\), including \(x=0\), its valuation is three. Its exponent is one, so (1) again fails modulo 625.

Thus the terminal polynomial is nonzero for every centered rational shape and every integral \(F\) prime to five. The argument uses only finite residue rings, even in the simple-root lifting step.

## Uniform dependence on the primitive shape

Take the actual integer primitive gap coordinates in \([0,B]\) and subtract their mean. Their denominators divide three, \(V\asymp B^2\), and \(U=O(B^3)\). The critical-width bounds and the prior lower spread estimate give \(W\asymp_L\sqrt C\) in the large range, and finitely many admissible \(F\) depending only on \(L\). The R213 center is within \(O_L(C^{-1/2})\) of \(C\). Its quadratic polynomial part, at \(n=5m\), differs from that center by \(O_L(W^{-1})\), uniformly: write its coefficients in the variable \(W\) using \(g_i/B\), which range over a compact centered set of span one with variance bounded away from zero. The leading coefficient of \(P\) in \(W\) is bounded away from zero, so polynomial division of each rational term has a uniform reciprocal remainder at sufficiently large \(W\). All bounds are effective by the explicit rational coefficients and the original R213 remainder.

The displayed formulas give a common integer denominator \(O_L(B^6)\) for the coefficients of \(C_*(5m)\) and of all \(p_i(5m)\): a fixed constant times \(F(9V)^3\) suffices, using the three-denominator coordinates. Thus either \(W\ll_L B^6\), in which case \(m\ll_L B^5\), or the \(O_L(W^{-1})\) error is smaller than one denominator unit and forces exact equality \(C=C_*(5m)\). In the latter case, the exact terminal polynomial has degree at most twelve. Before denominators are cleared, its factors have coefficients \(O_L(B^2)\). Clearing a common denominator to the sixth power suffices because every term uses at most six factors, including the core. The resulting nonzero integer polynomial has coefficient height \(O_L(B^{48})\); the elementary root bound yields \(m\ll_L B^{48}\). This also bounds \(W\ll_L B^{49}\) and \(C\ll_L B^{98}\). The initially bounded \(C\) range is absorbed in the constants.

[Director's quadratic-ring replay](five-adic-replay.py) compares the terminal remainder with zero modulo 5, 25, 125 and 625 for all unit \(F\) and leaves 36, 900, 1500 and 0 cases. [Team Nonexistence's independent polynomial-division replay](five-adic-independent.py) checks the original admissible residues \(F\equiv2,3\pmod5\) and leaves 18, 450, 750 and 0. The lifting and valuation proof above does not depend on either computation. The director derived the obstruction using the previous critical-ray inversion and the D=5 exponent and residue restrictions credited in those sources. Team Nonexistence independently derived the ray coefficient formulas, checked the nonidentity by its separate replay, and audited the two residue cases and uniform height proof.
