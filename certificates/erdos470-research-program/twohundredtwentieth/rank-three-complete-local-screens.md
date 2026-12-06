# Complete mod-nine screens and an independent mod-eight screen at deficiency four

Retain the [R219 three-prime terminal](../twohundrednineteenth/rank-three-mod-nine.md) with fixed positive deficiency \(D=d(C)\), distinct exterior primes \(p_i>C\), and \(|d(Ck)|\le D\). Let \(C_*\) be the quadratic part of the core reconstruction, \(F=D(\sum p_i+n_1+3)-18C\), and \(W=mB\) the gap diameter with its primitive diameter \(B\). The mask parameters are \(n_1=\#\{e_i=1\}\), \(\eta_i=\mathbf1_{e_i\ge2}\), \(t=\sum\eta_i=3-n_1\), \(h=\#\{e_i\ge3\}\), and \(M=1+2t+h\). All statements below concern the reconstructed rational \(C_*\), not automatically the actual integer \(C\).

**Results.** The mod-nine formula is now explicit for every rank-three mask and prime residue pattern with \(3\nmid D\). Separately, in the pinned \(D=4,d(Ck)=2\) terminal, exact core recovery requires the two odd primitive centered coordinates at two to be congruent modulo eight, and exactly one of these two coordinates to carry a non-singleton exponent. If either the mod-nine or the mod-eight screen obstructs exact recovery, the uniform argument of R219 gives \(W\gg_D C^{3/5}B^{-6/5}\) at any width. In particular, at \(D=4\), this now holds for **every mask with no singleton or with all singletons**, and for the mixed masks outside the explicit residue gates. Neither local screen rules out a terminal once the gap width is large enough that exact recovery is not forced.

## The remaining mod-nine chart

The prior formula handles \(P=\sum p_i\) a unit at three. Suppose \(3\mid P\), so all primes have the same residue \(\mu\in\{1,-1\}\) modulo three. Set \(\rho=P/3\), \(z_i=p_i-\rho\), and \(w_i=z_i/3^k\) after removing their greatest common three-power. Put \(\Theta=9FC_* /(3D^2)\) as a residue modulo three; the following calculations prove the numerator is divisible by three in the rationals integral at three.

- If the **primitive gap residues modulo three are all distinct**, then \(\Theta\equiv n_1^2+n_1\mu+M/2\pmod3\).
- If the **primitive gap residues modulo three have one repeated value**, let \(j\) be the location of the unique value. Then \(\Theta\equiv M/2+n_1(1-n_1+\eta_j)\pmod3\).

Here primitive gap residues mean the three residues of \((p_i-p_1)/m\), with \(m=\gcd(p_2-p_1,p_3-p_1)\). All three cannot coincide. The two cases include the extreme masks already established in R219. The first uses \(\rho\equiv\mu\), which follows since all \(z_i\) are divisible by three in that case.

To see the formulas, use the exact nine-times identity from R219, setting \(E_\eta=\sum\eta_i z_i^2\) and \(s_\eta=\sum\eta_i z_i\):
\[
\begin{aligned}
9FC_*={}&(3D^2/2)V-3D^2s_\eta+D^2K/2-F^2/4+(3/4)DF(2n_1-3)\\
&+(9/2)DF E_\eta/V-(3/2)DFU/V-3DFUs_\eta/V^2-(3/2)F^2U^2/V^3,
\end{aligned}
\]
where \(V=\sum z_i^2,U=\sum z_i^3, K=-36+12n_1-n_1^2+3M\).

If the primitive \(w\) has one zero and two opposite units modulo three, its differences include a unit and therefore \(v_3(m)=k\). This is the first chart. Its variance is a unit and its third moment is divisible by nine, since \(\sum w_i^3=3\prod w_i\). The actual \(V\) is zero modulo three from the three unit primes and \(P\equiv0\), forcing \(k\ge1\). Thus \(s_\eta\) also vanishes modulo three. All the shape terms in the displayed identity vanish modulo nine. The residue is \(D^2K/2-F^2/4+(3/4)DF(2n_1-3)\). Substituting \(F/D\equiv n_1+3(\rho+1)\pmod9\) gives \(3D^2(n_1^2+n_1\rho+M/2)\), as required.

Otherwise \(w_i=a+3b_i\) with common unit \(a\), and \(\sum b_i=-a\). Put \(G=\sum b_i^2, J=\sum\eta_i b_i\). Then \(A=\sum w_i^2/3=-a^2+3G\), \(T=\prod w_i\equiv-2a^3\pmod9\), \(\sum\eta_i w_i=ta+3J\), and \(\sum\eta_i w_i^2/A\equiv-t\pmod3\). The two scale-dependent terms \(-3D^2 3^k\sum\eta_i w_i\) and \(-(3/2)DF3^k T/A\) vanish modulo nine for \(k\ge1\) and cancel modulo nine for \(k=0\), using \(F\equiv Dn_1\pmod3\). The remaining terms reduce to
\[
D^2K/2+7F^2/4+DF(6+n_1)+3DF(2J/a+tG/a^2)\pmod9.
\]
Substituting \(F/D\equiv n_1+3(\rho+1)\) and dividing by \(3D^2\) gives \(n_1+M/2+n_1(2J/a+tG/a^2)\pmod3\). The residues of \(b_i\) have one repeated value \(b\) and one unique value \(b-a\), since their sum is \(-a\ne0\); hence \(v_3(m)=k+1\) and their repetition pattern is exactly the repetition pattern of the primitive gaps. This gives \(J\equiv tb-\eta_j a\) and \(G\equiv ab+a^2\pmod3\), so the remaining expression is \(M/2+n_1(1-n_1+\eta_j)\). This finishes all mod-nine cases.

For clarity, in mixed masks with prime sum zero the mod-nine screen permits exact recovery only as follows. These are necessary local conditions, not actual terminal examples.

| Singleton count | Primitive gaps all distinct mod 3 | Primitive gaps one repeat mod 3 |
| --- | --- | --- |
| One | \(h=0,\mu=1\), or \(h=1,\mu=-1\) | \(h=1,\eta_j=0\), or \(h=2,\eta_j=1\) |
| Two | \(h=0,\mu=1\) | \(h=0,\eta_j=1\), or \(h=1,\eta_j=0\) |

In pinned \(D=4\), a unique odd exterior exponent cannot be one by the established exponent/valuation restriction, so the one-singleton \(h=0\) entry is already inadmissible. If all primes are \(1\pmod3\), the actual terminal equation also requires \((\prod(e_i+1),C)\equiv(0,1)\) or \((2,0)\pmod3\), by putting \(k\equiv1\) into \(2Ck-(2C-4)\sigma(k)=2\). In particular the three-prime mask \((1,1,3)\) in the all-one prime residue class fails that equation. If all are \(-1\pmod3\), at least one exponent must be odd and \(Ck\equiv1\pmod3\).

## The two-adic screen for \(D=4\)

At \(D=4\), the true core satisfies \(C\equiv1\pmod4\) because \(v_2(\sigma(C))=1\). Precisely one input block has odd exponent, and the valuation one forces both its base and exponent to be one modulo four. Thus \(P\) odd implies \(F\equiv4n_1-2\pmod8\). Put \(F=2f\) with \(f\) odd. All centered coordinates \(z_i\) are even in the rationals integral at two. Strip their common two-power \(2^k\), \(k\ge1\), to obtain \(w_i\) with exactly two odd coordinates and one even. Set \(A=\sum w_i^2/2\) (odd), \(R=\sum w_i^3/2\), \(E=\sum\eta_i w_i^2\), and \(s=\sum\eta_i w_i\). The same exact identity yields
\[
9FC_*\equiv-f^2+6f(2n_1-3)+18fE/A-12fRs/A^2-3f^2R^2/A^3\pmod8.
\]
The scale factors cancel in the surviving ratios. In particular the term \(-(3/2)DFU/V\) is divisible by eight because \(k\ge1\).

If the even coordinate is zero modulo four, \(R\) is even since \(\sum w_i^3=3\prod w_i\). Then the right side is odd, incompatible with integer recovery. Otherwise \(R\) is odd and \(A\equiv3\pmod4\). Let \(T_o\) count the repeated-exponent blocks at the two odd coordinates. Modulo four the displayed residue is \(2T_o\), so exact recovery at an **odd** core forces \(T_o=1\). In that case \(E\equiv1\pmod4\) and \(s\) is odd. Reducing again modulo eight gives \(3-3A+4f(n_1-1)\). The actual core requires \(9FC_*=9FC\equiv F\equiv4n_1-2\pmod8\), so \(A\equiv3\pmod8\). The even coordinate has square four modulo sixteen, and the squares of the two odd coordinates must therefore be equal modulo sixteen. The two odd coordinates are already equal modulo four, as their sum is minus the even coordinate, two modulo four. Equal squares now mean the odd coordinates are equal modulo eight. This condition implies the even coordinate is two modulo four. Thus the two necessary conditions stated at the start are sufficient for passing this mod-eight test, not for the actual terminal.

Since differences among the primitive centered coordinates include an odd number, \(k=v_2(m)\). Therefore the two odd coordinates agreeing modulo eight requires a nonzero gap divisible by eight in the original primitive gap tuple. In particular, every pinned \(D=4\) terminal with \(B<8\) is screened, regardless of its exponent mask.

These congruence obstructions use precisely the denominator and growing-variance error estimates already proved in R219. If the recovered rational misses the actual core's necessary residue class, it differs from the integer core by \(\gg_D1/(FB^6)\). Comparing that lower bound with the \(O_D(F^2/W)\) error in the small relative-width region gives \(W\ll_D F^3B^6\) and the advertised lower spread. The region \(W\ge\varepsilon C\) is immediate. In the fixed window \(W\le L\sqrt C\), an obstructed terminal must therefore satisfy \(B\gg_{D,L} C^{1/12}\). The director derived both screens and Team Nonexistence checked them independently, including the centered-square criterion. The [exact controls](replay-mod-nine-and-eight.py) and the independent symbolic replays for [modulo nine](independent-mixed-mod-nine.py) and [modulo eight](independent-deficiency-four-mod-eight.py) are synthetic arithmetic checks, not actual terminals.
