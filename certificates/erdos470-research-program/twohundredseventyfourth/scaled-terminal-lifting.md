# Exact local lifting through a finite slab in the terminal equation

For fixed positive exponent vector \(\mathbf e\), write
\[
 R(\mathbf x)=\prod_i x_i^{e_i},\qquad W(\mathbf x)=\prod_i(1+x_i+\cdots+x_i^{e_i}),\qquad
 F=tR-sW-a.
\]
We seek local unit roots of \(F\) at a prime \(\ell\), with \(s\ne0\). The proposition concerns the **full** normalized equation over residue rings, not just the valuation of \(W\). It applies to an arbitrary number of tail bases. Denote
\[
 b=\min_i v_\ell(e_i),\qquad c=v_\ell(s),\qquad d=\min(b,c),\qquad
 u=\begin{cases}1&\ell\text{ odd},\\2&\ell=2.\end{cases}
\]
Fix any unit cell \(\mathbf x\equiv\mathbf x_0\pmod{\ell^u}\).

## The scaled finite test

On the cell, \(F\) is constant modulo \(\ell^{d+u}\). If \(F(\mathbf x_0)\not\equiv0\) at that precision, the cell is impossible. Otherwise put \(\alpha=F(\mathbf x_0)/\ell^{d+u}\), \(\gamma_j=\ell^{-d}\partial_j F(\mathbf x_0)\). In the coordinates \(x_j=x_{j,0}+\ell^u z_j\), the scaled polynomial lies in \(\mathbb Z[\mathbf z]\) and
\[
 \ell^{-d-u}F(\mathbf x_0+\ell^u\mathbf z)\equiv
 \alpha+\sum_j\gamma_j z_j\pmod\ell.
\]
If any \(\gamma_j\) is a unit, the cell contains an exact \(\ell\)-adic unit root, holding the other bases at their chosen representatives. If every \(\gamma_j\equiv0\) and \(\alpha\not\equiv0\), the cell is impossible already one level higher. If both are zero the test need not decide the cell.

Indeed \(v_\ell\binom{e}{k}\ge v_\ell(e)-v_\ell(k)\) by \(k\binom{e}{k}=e\binom{e-1}{k-1}\). For \(k\ge2\), the choice of \(u\) makes \(u(k-1)-v_\ell(k)\ge1\). Thus each nonlinear term from the expansion of one power is divisible by \(\ell^{b+u+1}\), and cross terms between the powers are at least as divisible. The terms from \(sW\) have linear increments of valuation at least \(c+u\), and all its nonlinear coefficients carry \(\ell^{c+2u}\). The resulting mod-\(\ell\) polynomial is affine as claimed. A nonzero scaled partial solves it at the first step, after which the usual simple-root Hensel lemma in that coordinate supplies all higher precision.

## Complete local decisions when the divisor-sum coefficient is deep

Assume now \(\ell\nmid ta\) and \(c\ge b+u\). In the cell test the \(sW\) term disappears at the required precision. Also any exponent of valuation \(b\) gives a scaled unit partial, since \(c>b\). Existence is therefore exactly the condition that \(a/t\) belong to the image of the product of the coordinate power maps on units modulo \(\ell^{b+u}\).

* At odd \(\ell\) the unit group modulo \(\ell^{b+1}\) is cyclic of order \((\ell-1)\ell^b\), and the product power-image is its subgroup of order \((\ell-1)/g\), where \(g=\gcd(\ell-1,e_1,\ldots,e_r)\). The complete condition is \((a/t)^{(\ell-1)/g}\equiv1\pmod{\ell^{b+1}}\).
* At \(\ell=2\) and \(b\ge1\), every input power is \(1\bmod2^{b+2}\), so the complete condition is \(a/t\equiv1\pmod{2^{b+2}}\). This follows from \(x^2\equiv1\bmod8\) for odd \(x\), followed by repeated squaring. When \(b=0\), some exponent is odd and the power-image modulo 4 is all units, so there is always a lift.

At \(\ell=2\) one can lower the coefficient hypothesis to \(c=b+1\). A scaled unit partial is still automatic. If \(b\ge1\), all exponents are even, \(R\equiv1\bmod2^{b+2}\) and \(W\) is odd, so the complete test is \(t-a\equiv s\pmod{2^{b+2}}\). If \(b=0,c=1\) then \(W\) is even and \(sW\equiv0\bmod4\); the odd-exponent coordinate makes any odd target modulo 4 attainable.

In particular if the exponent vector contains a singleton and \(t,a\) are units, **no higher-modulus obstruction remains at any prime dividing \(s\)**. At odd primes the image is full and \(b=0\). At 2 the threshold is \(c\ge1\). In the singleton variable this is also visible directly because its exact coefficient is \(tR_0-sW_0\), a unit, and its target \(a+sW_0\) is a unit. The theorem extends that elementary observation to arbitrary exponent vectors.

## A real boundary to the nonsingular argument at 2

Suppose \(b=c=0\) and \(t,a,s\) are odd. If at least two exponents are odd, an odd-exponent partial has odd product contribution and even divisor-sum contribution, so every solution modulo 4 lifts. With one odd exponent \(e\), its partial modulo 2 is \(1-e(e+1)/2\); all other partials vanish modulo 2. Thus every mod-4 solution also lifts when \(e\equiv3\pmod4\). When \(e\equiv1\pmod4\), all cells are singular. The modulo-4 condition is then exactly \(t-a\equiv2\pmod4\): for \(x\equiv1\) the odd block's sum is \(2\bmod4\), and for \(x\equiv3\) the sum is zero while the product changes sign. All the other sum factors are odd and their input powers are one modulo 4.

The singularity is genuine. Take one exponent \(e=5\), \(t=3,s=1,a=5\). On odd inputs \(x\), \(x^4\equiv1\pmod{16}\), and
\(1+x+\cdots+x^5=(1+x)(1+x^2+x^4)\equiv3(1+x)\pmod{16}\), since \(x^2\) is 1 or 9 and \(1+x\) is even. Hence \(F\equiv-8\pmod{16}\) on every unit, although every unit passes modulo 8. This control is an exact obstruction in a normalized equation, not an odd-weird candidate.

## Singleton tails have few possible local obstructions

There is also an all-rank statement without requiring \(\ell\mid s\). Suppose there is a singleton input \(x\) and another input \(y\) of exponent \(j\ge1\). Freeze any choices of the remaining unit variables and denote their products by \(R_0,W_0\) (or 1 if empty). Writing \(A=tR_0\), \(B=sW_0\), the equation is
\[
 x\left(A y^j-B(1+y+\cdots+y^j)\right)=a+B(1+y+\cdots+y^j).
\]
For an odd prime \(\ell>2j+1\) not dividing \(ta\), both bracket polynomials are nonzero over \(\mathbb F_\ell\). If \(B=0\) this is immediate; otherwise the coefficient polynomial has constant term \(-B\), and the right side has leading coefficient \(B\). Each has at most \(j\) roots, leaving at least \(\ell-1-2j\) choices of unit \(y\) giving a nonzero coefficient and right side. Then the unit \(x\) is determined modulo \(\ell\), has a unit derivative, and lifts.

If \(j\) is odd there is a sharper result **at every modulus coprime to \(ta\)**. Set \(y\equiv-1\) at that modulus. Its divisor-sum factor vanishes and its input factor is \(-1\). The coefficient of \(x\) becomes \(-A\), and the required unit is \(x=-a/A\). In particular any terminal exponent list containing a singleton and a second odd exponent, including the two-singleton list, has no congruence obstruction at any finite modulus coprime to \(ta\). This uses no freedom to change the other exponent heights, but permits input primes arbitrarily large in their chosen congruence classes. It does not let them satisfy the exact equation simultaneously over all integers. In particular any ordered tight size window, or specified input prime, may invalidate the local existence argument.

### Exact dyadic decision for a sole singleton and even remaining heights

In the previously singular case with \(t,a,s\) all odd, suppose the only odd exponent is a singleton and there is at least one even exponent. For the **other** heights put \(b_0=\min v_2(e_i)\ge1\), and define
\[
m=\min(v_2(t-s),b_0),\qquad v_2(0)=\infty .
\]
A dyadic unit solution exists if and only if \(v_2(t+a)>m\).

Indeed the even input product satisfies \(R_0\equiv1\pmod{2^{b_0+2}}\). Every even-height divisor-sum factor is \(1\bmod 2^{b_0}\): for a block \(p^e\), subtracting one gives \(p(1+p+\cdots+p^{e-1})\), with valuation at least \(v_2(e)\) by the two-adic geometric-sum formula. Thus \(W_0\equiv1\pmod{2^{b_0}}\). Both lifts modulo \(2^{b_0+1}\) are attainable by taking all even inputs equal to \(-1\), or by setting a single input of minimum \(v_2(e_i)\) to \(+1\); the corresponding factor changes from one to \(e_i+1\).

The singleton equation is \(Cx=D\) with \(C=tR_0-sW_0\), \(D=a+sW_0\). The minimum possible valuation of \(C\) is exactly \(m\): either \(v_2(t-s)<b_0\) is already fixed, or one of the two lifts of \(W_0\) gives valuation \(b_0\). A unit solution requires \(C+D=C(x+1)\equiv0\pmod{2^{m+1}}\), which is exactly the stated condition on \(t+a\). Conversely choose the even inputs to realize \(v_2(C)=m\). Then \(C+D\equiv0\pmod{2^{m+1}}\), so \(v_2(D)=m\) and \(x=D/C\) is a dyadic unit. This does not resolve the genuinely singular example with odd exponent five above, because it depends on linearity in the singleton.

## Scope and relation to earlier work

In earlier project constructions at [a specific fixed seed](../nonexistence/fixed-283-all-moduli.md), simple local solutions were found by working individually with finite fields and then lifting. The present scaled test diagnoses the full coefficient-divisible regime uniformly, including cases in which all ordinary partials vanish. For any finite collection of primes where the tests give local roots, fixing finite precision, combining each coordinate's unit classes by CRT and using Dirichlet produces increasing distinct primes that meet those congruences. This gives local prime approximations only, not an exact tuple of prime bases solving \(F=0\) over the integers, nor abundance or an excess representation. Missing local obstructions are information about the limits of modular search, not evidence for existence.

Director finite-slab analysis and singular control, independently verified by [Team Nonexistence](scaled-terminal-lifting-audit.md). [Exact finite controls](check-scaled-lifting.py).
