# Mod-nine nonintegrality for further rank-three terminals

Let \(D\) be a fixed positive integer coprime to three. Let \(C\) be a deficient odd core with \(d(C)=D\), and \(k=\prod_{i=1}^3p_i^{e_i}\) on three distinct odd prime bases above \(C\). Suppose \(|d(Ck)|\le D\). Set \(P=\sum_i p_i\), let \(n_1\) count the singletons, and write \(\eta_i=\mathbf1_{e_i\ge2}\), \(\kappa_i=\mathbf1_{e_i\ge3}\), \(t=\sum\eta_i\), \(S_\eta=\sum\eta_i p_i\), and \(M=1+2t+\sum\kappa_i\). As in [R213](../twohundredthirteenth/critical-gap-inversion.md), put \(F=D(P+n_1+3)-18C\). Write \(W=mB\) for the width with primitive gap diameter \(B\) and dilation \(m\).

The [quadratic polynomial part](#the-quadratic-part) \(C_*\) of the rational core inverse satisfies the following congruences for sufficiently large \(C\).

- If \(3\nmid P\), then \(9FC_*\equiv3D^2(n_1+M/2+n_1S_\eta/P)\pmod9\). There is **no** divisibility assumption on \(F\).
- If \(n_1=0\) or \(3\), then \(9FC_*\equiv3D^2M/2\pmod9\), **including** \(3\mid P\).

A nonzero residue implies that \(C_*\) is nonintegral and forces \(W\gg_D C^{3/5}B^{-6/5}\) at arbitrary width. In particular this holds for **all exterior squarefree rank-three terminals** here, and when there are no singletons except possibly if exactly two exponents are at least three. This is a spacing restriction on these signed terminals, not their elimination. The case \(D=4\), \(d(Ck)=2\), keeps its original hypotheses and includes more profiles than the older \(D=5\), \(d(Ck)=4\) result.

## The quadratic part

For actual-centered \(z_i=p_i-P/3\), put \(V=\sum z_i^2\), \(U=\sum z_i^3\), \(s_\eta=\sum\eta_i z_i\), \(E_\eta=\sum\eta_i z_i^2\), \(v=(F-D(n_1+3))/3\), and \(K=-36+12n_1-n_1^2+3M\). Apply R213 with offsets \(nz_i+v\) and evaluate its polynomial part at \(n=D\). This is equivalent to evaluating on the primitive gap shape at \(n=Dm\). In its rational polynomials, the required coefficients are

\[
P_2=V/6,\quad P_1=-Ds_\eta/3,\quad P_0=F^2/18-DF+D^2K/18,
\quad Q_3=-U/36,\quad Q_2=(D(3V/2+3E_\eta)-3vV)/36,\quad H_4=V^2/432.
\]

The square and fourth-power sums of a centered triple give \(\sum z_i^4=V^2/2\), and the polynomial part of \(P/F+Q/P+FH/P^2-FQ^2/P^3\) gives the displayed coefficients directly. At \(n=D\), after collecting terms, the exact identity is

\[
\begin{aligned}
9FC_*={}&(3D^2/2)V-3D^2s_\eta+D^2K/2-F^2/4 +(3/4)DF(2n_1-3)\\
&+(9/2)DF E_\eta/V-(3/2)DFU/V-3DFUs_\eta/V^2-(3/2)F^2U^2/V^3.
\end{aligned}
\]

## The unit-sum calculation

Write \(A=3\sum p_i^2-P^2\), \(Z=\prod(3p_i-P)\), \(L=3S_\eta-tP\), \(J=\sum\eta_i(3p_i-P)^2\). Then \(V=A/3, U=Z/9, s_\eta=L/3, E_\eta=J/9\). If \(P\) is a unit at three, so is \(A\), and the exact formula becomes

\[
9FC_*=D^2(A/2-L+K/2)-F^2/4+(3/4)DF(2n_1-3)+(3/2)DFJ/A-DFZ/(2A)-DFZL/A^2-F^2Z^2/(2A^3).
\]

All primes exceed three. Thus \(A\equiv-P^2\), \(Z\equiv2P^3\pmod9\), and \(J/A\equiv-t\pmod3\). Substitution leaves, modulo nine,

\[
D^2(-P^2/2-3S_\eta+tP+K/2)+7F^2/4+DF(P+6+n_1-6S_\eta/P).
\]

Since \(D\) is a unit, use \(P\equiv -n_1-3+F/D\pmod9\). In the first bracket, the constant at \(-n_1-3\) is \(3(n_1+M/2-S_\eta)\pmod9\), its linear correction gives \(6DF\), and its quadratic correction gives \(-F^2/2\). The remaining \(F^2\) terms cancel modulo nine, leaving \(3D^2(n_1+M/2-S_\eta)-6DF S_\eta/P\). Reducing its bracket modulo three and using \(F/D\equiv P+n_1\) proves the claimed form. No step required \(F\) to be divisible by three or nine.

## Zero prime sum when all masks agree on singletons

If \(P\equiv0\pmod3\), the actual \(z_i\) are 3-integral and \(V\equiv0\pmod3\), since the three \(p_i\) are units. For \(n_1=0\) or \(3\), \(s_\eta=0\), \(E_\eta/V\) is zero or one, and \(3\mid F\). For the centered triple after removing its common three-power, either one residue is zero and two are opposite units, or all three are equal units. In the first case \(v_3(V)=0\), \(v_3(U)\ge2\) at that primitive scale. In the second case \(v_3(U)=1\) since \(U=3\prod z_i\), and \(v_3(V)=1\): writing the primitive coordinates \(a+3b_i\), their zero sum gives \(V\equiv-3a^2\pmod9\). Upon restoring the scale, \(v_3(U/V)\ge0\) and \(v_3(U^2/V^3)\ge-1\). The exact expression for \(9FC_*\) now has every term divisible by nine except possibly \(D^2K/2\). For \(n_1=0,3\), this term is \(3D^2 M/2\pmod9\). This closes the zero-sum case of the stated masks. It does not treat mixed singleton masks with zero prime sum.

## Spacing and the remaining masks

If \(W\ge\varepsilon C\), the width bound is immediate. Otherwise \(p_1=O_D(C)\): the exact index equation gives \(I(k)-1=D(1-\delta/(Dk))/(2C-D)\gg_D C^{-1}\) for \(\delta=d(Ck)\), whereas saturation at the three distinct bases gives \(I(k)-1<3/(p_1-1)\). Thus all three bases are comparable to \(C\) in the narrow relative-width range, and the [general variance bounds](../nonexistence/all-rank-terminal-variance.md) give \(F\asymp_D W^2/C\), with \(F\ge1\). For small enough \(\varepsilon\), the same [uniform remainder proof](../twohundredeighteenth/variable-width-shape-bound.md) gives \(|C-C_*|\ll_D F^2/W\): the quartic reciprocal truncation uses only the exponent classes, with all index degrees at least four uniformly bounded by \(O_D(C^{-4})\). The coefficients above in primitive shape coordinates have a common denominator \(O_D(F B^6)\), just as for R218. A nonintegral reconstruction therefore forces \(W\ll_D F^3 B^6\), which gives the stated width bound.

For unit \(P\) the only masks **not screened by this congruence** are in the following table, where \(h=\sum\kappa_i\). The table records only residue conditions, not existence of integer terminals.

| Singletons | Condition for zero residue |
| --- | --- |
| 0 | \(h=2\) |
| 1 | \(h=1\) and the singleton is \(-P\pmod3\), or \(h=2\) and the singleton is \(P\pmod3\) |
| 2 | the repeated base is \(-P\pmod3\) if squared, or \(P\pmod3\) if its exponent is at least three |
| 3 | none |

Director derivation; Team Nonexistence independently extracted the polynomial part and verified the all-\(F\) congruence, the zero-sum masks, and the valuation split. The [director's exact replay](replay-rank-three.py) checked 6,704 arithmetic controls, including 4,047 with unit \(F\), and [Team Nonexistence's separate symbolic extraction](replay-rank-three-independent.py) checks the unit-prime-sum identity directly. These are synthetic controls rather than genuine terminal candidates.
