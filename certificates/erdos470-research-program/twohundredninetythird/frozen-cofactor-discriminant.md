# Finite dyadic decision at a frozen square cofactor by a quadratic norm

Consider the exact excess-two equation \(N=Uq^a\), where \(U>1\) is a fixed odd square, \(S=\sigma(U)\), \(q\nmid U\), and \(a\ge3\) is odd. For an actual solution the cofactor must be deficient. Indeed if \(S\ge2U\), then \(S P_a(q)-2Uq^a\ge2U(P_a(q)-q^a)>2\). The cofactor 1 alone cannot make an odd prime power abundant. Put \(\delta=2U-S>0\), an odd integer. We give an effective finite test for **any specified dyadic unit cell modulo eight**, including the only height regime that remained unresolved for a frozen actual cofactor in [R292](../twohundredninetysecond/other-odd-height-dyadic-cells.md). This does not classify the union over all possible even cofactors given only their modulo-eight cells.

Write \(P_a(X)=1+X+\cdots+X^a\) and
\[
 F(X)=2U X^a-S P_a(X)+2,\qquad
 G(X)=(X-1)F(X)
       =\delta X^{a+1}-2U X^a+2X+S-2.
\]
Set \(A(X)=\delta X-2U\) and \(B(X)=2X+S-2\). The following elementary identity reduces the derivative test, despite the unbounded odd height, to a quadratic:
\[
 XA\,G' - (aA+\delta X)G=-2J_0(X),\qquad
 2J_0(X)=((a+1)\delta X-2Ua)B(X)-2XA(X).
\]
Both terms on the left are divisible by 2 coefficientwise, because \(a\) is odd. The quadratic \(J_0\) has odd leading coefficient \(a\delta\), and negative constant \(-Ua(S-2)\).

**The integer \(R=\operatorname{Res}(J_0,G)\) is nonzero.** For \(r\ge0\), \(G(-r)=\delta r^{a+1}+2Ur^a-2r+S-2>0\). For \(0\le r\le1\), this follows from \(S\ge5\); for \(r\ge1\), the second term dominates \(2r\). On the positive axis, \(G\) has the simple root \(1\) since \(F(1)=2U-S(a+1)+2<0\), and another root greater than 1 since its leading coefficient is positive. Descartes' rule gives at most two positive roots counted with multiplicity; both are therefore simple. Any repeated nonreal root would, by the displayed identity, be a root of \(J_0\), but the quadratic has one real positive and one real negative root. Finally \(G\) has no root at \(0\) or at the zero \(2U/\delta\) of \(A\), so every common root of \(G,J_0\) would be repeated. This proves the claim.

Let \(r=v_2(R)\) and \(M=\max(2r+1,r+3)\). For a specified odd residue \(u\bmod8\),
\[
 F\text{ has a 2-adic root in the cell }u\bmod8
 \quad\Longleftrightarrow\quad
 F(x)\equiv0\bmod2^M
 \text{ for a residue }x\equiv u\bmod8.
\]
To see sufficiency, choose such an integer \(x\). Since \(v_2(G(x))>r\), the usual integer resultant Bézout identity gives \(v_2(J_0(x))\le r\). Use the half-scaled derivative identity and the fact that \(x,A(x)\) are units to obtain \(v_2(G'(x))\le r+1\). Since \(G'=(X-1)F'+F\) and \(v_2(F(x))>r+1\), necessarily \(x\ne1\) and \(v_2(F'(x))\le r\). Strong Hensel applies because \(M>2r\), and the root shift has valuation at least \(M-r\ge3\), so the cell is preserved. Necessity follows by reduction. Testing \(F\) rather than \(G\) is essential to avoid the extraneous root \(1\).

## Computing the bound in degree two

Modulo \(2^b\), normalize \(J_0\) to a monic polynomial \(X^2+DX+C\) using its odd leading coefficient. Compute \(X^a\) and \(G\) in this quadratic algebra by repeated squaring. If the remainder of \(G\) is \(v_0+v_1X\), its norm is
\[
 v_0^2-Dv_0v_1+Cv_1^2\pmod{2^b}.
\]
The leading-coefficient factor passing from this norm to \(R\) is odd, so increasing \(b\) until the norm is nonzero gives \(r\) without constructing a high-degree Sylvester matrix. Squarefreeness guarantees termination. This is an effective decision, not a claim that the bound \(M\) is small in all profiles. One can lift roots a level at a time and discard empty branches to avoid an unconditional enumeration of every residue.

The result separates a finite modular procedure for **fixed \(U,a\)** from the open task of proving global solvability or nonsolvability while \(U\) ranges over arbitrary odd square cofactors. It also applies without assuming the sign of the odd base. Director derivation, independently checked by Team Nonexistence. [Independent arithmetic replay](check-quadratic-resultant.py).
