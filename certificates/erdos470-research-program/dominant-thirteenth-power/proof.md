# The thirteenth-power curve

4 December 2026. **Independent team checks complete. External referee review pending.** Put \(F(x)=1-x+x^2+\cdots+x^{13}\). The scout's descent and exact interpolation give rational points at infinity and \((-1,\pm1)\) only on \(2m^2=F(x)\). The implication is exclusion of the dominant thirteenth-power excess-two block at any cofactor rank. The genus-six Jacobian has computed rational rank three.

Use the monic curve \(Y^2=G(X)=2^{13}F(X/2)\), \(X=2x,\ Y=128m\). The squarefree odd part of the field discriminant and the local Hilbert pairing have the same role as in the [eleventh-power proof](../dominant-eleventh-power/proof.md). The verified field \(K=\mathbb Q(T)\), \(F(T)=0\), has signature \((1,6)\), power-basis index one, discriminant \(2^{12}\cdot61\cdot10753384771\) with both odd factors prime, and unconditionally certified class number one. The splitting pairs \((e,f)\) over 2 are \((1,1),(2,3),(2,3)\). Every odd-valuation coordinate of a global Selmer class is even away from 2 by Stoll's Proposition 4.6 and Corollary 4.7. With a principal ideal class group this leaves norm-square products of the sign, six fundamental units and the three explicit dyadic prime generators. The norm-sign and norm-valuation conditions leave 256 global classes. [Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*](https://doi.org/10.4064/aa98-3-4) · [Raw generators and local symbols](descent.txt) · [Replay](descent.gp)

The local Kummer images are isotropic for the product Hilbert-symbol pairing. For the degree-one parameter \(r=-13/2\), test \(2(r-T)\). For each listed monic \(q\) of degree \(d\), let \(w\) be a root in its unique degree-\(d\) dyadic field. The replay checks \(2F(w)\) is square in that completion and tests \((-2)^d q(T)\), the class of the trace of the resulting local point minus \(d\infty\). The parameters, in order, are
\[
 -13/2,\quad X^2-2X-2,\quad X^3+2X^2-3X-3,\quad
 X^3+X^2-2X-3,\quad X^3+2X^2+X-3.
\]
The quadratic field is ramified, the three cubic completions are unramified. The five successive cuts leave \(128,64,32,16,8\) masks. The eight survivors in the replay's unambiguous bit order are \(0,37,461,488,723,758,798,827\). Since \(F\) is irreducible and has odd degree, \(J(\mathbb Q)[2]=0\), hence rank at most three. [Creutz–Viray, Theorem 1.7 and Proposition 2.3](https://arxiv.org/pdf/1403.2924)

## Three rational classes and exact arithmetic at 3

Write \(P=(-2,128)-\infty\). In Mumford coordinates use the rational classes
\[
 D=(2^6\Phi_{14}(X/2),\,8X^4),\qquad
 B=(X^4+4X^2+8X+16,\,16X^3-64X).
\]
In each case \(u\mid G-v^2\). In the original coordinates \(B\) lies above \(x^4+x^2+x+1=0\) on \(m=x^3-x\). Reduction at 3 gives \(\#C(\mathbb F_3)=4\), \(\#J(\mathbb F_3)=560\). Exact reduced-divisor arithmetic in the Jacobian over \(\mathbb F_3\) gives the formal classes \(70P\), \(16P+8D\), \(58P+8B\). [Finite-field group arithmetic](reductions.gp) · [Reduction relations](reductions.txt)

For each class \(nP+wD'\) above, put \(w=0\) or \(8\), \(d=\deg u_{D'}\) and \(t=X+2\). Use the one-dimensional space of functions \(A(t)+B_1(t)Y\) with pole at infinity at most \(n+wd+12\), prescribed zeros of order at least \(n+6\) on \(P\), and zeros on the \(w\)-fold effective divisor of \(D'\). To impose the latter condition on the positive-\(Y\) branch of \(D'\), lift \(v_{D'}\) to the unique root of \(Y^2=G(X)\) modulo \(u_{D'}^8\) in \(\mathbb Z/9\mathbb Z[X]\), starting with the known root modulo \(u_{D'}\). Its residue is a unit at every relevant root. Three Newton steps in the \(u\)-adic filtration suffice. The inverse of a unit modulo 9 is obtained by one ordinary Newton lift of its mod-3 inverse. CRT applies to the disjoint supports of \(P\) and \(D'\) at 3. The independent jet/divisibility matrix has full row rank modulo 3 and 76, 70, or 96 rows, respectively. Lifting its kernel once gives the following monic residual factors after removing the prescribed zeros from \(A^2-G B_1^2\):
\[
\begin{array}{ll}
 70P &t^6+3t^4+3t^3+6t^2+6,\\
 16P+8D &t^6+3t^5+3t^4+6t^3+3t^2+6t,\\
 58P+8B &t^6+3t^5+3t^4+6t.
\end{array}
\]
Each reduces to \(t^6\). The involuted residual divisor represents the formal class translated by \(6P\). The divisor \(6P\) is nonspecial since no polynomial of degree at most five has a zero of order six at \(X=-2\) unless it vanishes identically. As in the [genus-five formal calculation](../dominant-eleventh-power/proof.md), the signed elementary symmetric functions of the six offsets and the coefficients of \(X^i/(2Y)\), \(0\le i\le5\), give the formal logarithm modulo 9. Terms of total degree \(k\ge2\) in the primitive have valuation at least \(k-v_3(k)\ge2\). After division by 3 the three rows are
\[
 (1,2,2,2,2,2),\quad(0,2,0,1,1,0),\quad(1,1,1,0,1,2).
\]
They are independent. Consequently the Jacobian has rank three, and an integral annihilator exists reducing to \((1,1,1,0,1,1)\). A separate numerical 3-adic binary Cantor computation on \(560P,560D,560B\) gave compatible annihilation, using a chart at \(6P\); the exact mod-9 calculation suffices. [Exact osculation](chabauty.gp) · [Exact receipt](chabauty.txt) · [Supplementary binary check](binary-check.gp)

The reduced annihilating differential has polynomial \(1+X+X^2+X^4+X^5\), nonzero at both \(X=1,-1\bmod3\), and its top coefficient is one at infinity. All four disks have a unit differential value. Two contain the rational \((-2,\pm128)\), and one contains infinity. In the fourth disk \(X\equiv-1,\ Y\equiv0\), the simple root of \(G\bmod3\) has a unique 3-adic Hensel lift \(W\) on \(Y=0\). Its based Jacobian class is 2-torsion, so its abelian logarithm vanishes. It cannot be rational because \(G\) is irreducible of degree 13. The disk integral based at each stated local point has a unit linear term and every higher term has strictly greater valuation for a nonzero parameter in \(3\mathbb Z_3\). Each local point is the unique zero in its disk, proving the asserted rational inventory. The accompanying independent programs also reproduce the descent and formal rows. [Coleman, *Effective Chabauty*](https://doi.org/10.1215/S0012-7094-85-05240-8)
