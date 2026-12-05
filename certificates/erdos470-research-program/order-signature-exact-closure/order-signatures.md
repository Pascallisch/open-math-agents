# A joint order-sign obstruction at the exceptional conductor 23

The director combined Team Nonexistence's frozen-supplier control with the full output-character condition. Team Nonexistence independently reproduced the signature table, checked the proof and confirmed the prime control. Let $X=40005$, $A=13335=3\cdot5\cdot7\cdot127$, $B=13312$, and $E=2X\cdot23=1840230$. There is **no** exact high-gap completion $N=XUV_0$ of the following form:

* $U=r^{A-1}$ for a prime $r>E$ with $r\equiv1\pmod A$.
* Every prime of $V_0$ is fresh, above $E$, and has exponent plus one a positive power of $23$. The empty $V_0$ is allowed.

The desired equality is $B\sigma(U)\sigma(V_0)-AU V_0=A\cdot23$. In this square-tail slice $d=\operatorname{sf}(2E\operatorname{sf}(N))=23$. Every output prime $\ell\mid\sigma(U)$ outside $2X\cdot23$ must split in the field of discriminant $-23$. Indeed such an odd $\ell$ divides neither $N$ nor $E$, since $\sigma(N)=2N+E$, $E=2X\cdot23$ and every new base exceeds $E$. Thus $(-23/\ell)=1$. By reciprocity the character equals the Legendre symbol $(\ell/23)$.

Each $\Phi_w(r)$ for $w\in\{3,5,7,127\}$ divides $\sigma(U)$. All four are nonzero modulo 23 because no $w$ divides 22 and $w\ne23$. For odd prime $w$, any prime dividing $\Phi_w(r)$ is either $w$ itself (exact valuation one when $r\equiv1\bmod w$) or is $1\bmod w$. The only old inert primes are 5 and 7. Thus:
* $\Phi_3$ contains neither: 5 cannot be an output and $r\equiv1\bmod7$ prevents output 7.
* $\Phi_5$ has exactly one factor 5 and no factor 7.
* $\Phi_7$ has exactly one factor 7 and no factor 5.
* $\Phi_{127}$ contains neither.

The four values must therefore have quadratic signs $(+,-,-,+)$ modulo 23. Exhausting the 22 nonzero residues leaves $r\equiv1\bmod23$ only. In particular all the old controls with $r\equiv-1\bmod23$ necessarily have new inert outputs. In fact both $\Phi_5$ and $\Phi_7$ then equal 1 modulo 23, so each needs an extra inert output. The extras are distinct, as their nontrivial orders are 5 and 7. This is consistent with the control that evades any fixed finite list of such primes: the forced inert outputs are not fixed in advance.

Now $A\mid\sigma(U)$ since $r\equiv1\bmod A$. Divide the target equality by $A$ and reduce modulo 23. One has $U\equiv1$, $\sigma(U)/A\equiv1$, and $B\equiv18$. For each pure-23 block $p^a$ of $V_0$, $a+1=23^b$ implies $p^a\equiv1\bmod23$ and $\sigma(p^a)\equiv1$ if $p\not\equiv1\bmod23$, and $0$ otherwise. Thus $V_0\equiv1$ and $\sigma(V_0)\in\{0,1\}\bmod23$. This contradicts $18\,\sigma(V_0)\equiv1\bmod23$.

A smaller control separates this joint obstruction from the false claim that every nonexceptional block necessarily has an inert output. At $r=1847221$, the primes dividing $\Phi_3(r)=3\cdot1137409090021$ both split modulo 23. This block supplies the old output 3 exactly once, with no forbidden output at all. It does not supply the other old primes and is not an exact witness.

The checker uses exact integer residues and trial division for the positive example. The closure is independent of the rank and exponents of the pure-23 residual, but assumes a single supplier with the stated congruence and *exact* successor $A$. Different supplier congruences, longer successors, several suppliers or further mixed successors remain open. The useful next question is whether exact valuations and per-order signatures close any of those generalizations.

## Longer supplier successors and further mixed residuals

The four-sign argument in fact only needs an odd $L=a+1$ divisible by $A$, not $L=A$. It still forces $r\equiv1\bmod23$. Since $A\mid\sigma(r^{L-1})$, normalization modulo 23 gives $B\sigma(r^{L-1})/A\equiv L\bmod23$. Therefore every exact solution of this subtype must have $L\equiv1\bmod23$. The excluded $L=A$ case is an immediate consequence.

The same proof even permits some mixed successors in the residual $V_0$. It is enough that each residual successor $b$ be $1\bmod22$, and that whenever its base is $1\bmod23$, $b$ be $0$ or $1\bmod23$. Then $p^{b-1}\equiv1\bmod23$ always and each residual divisor-sum factor is 0 or 1 as before. No claim is made for unrestricted mixed residuals, or without the single supplier of all four cyclotomic indices at a base congruent to 1 modulo $A$.

More generally, allowing any residual successors $b\equiv1\bmod22$ gives the exact necessary congruence $L\prod_{p\equiv1\bmod23}b_p\equiv1\bmod23$. No zero factor is possible. An added mixed supplier can in principle offset the old singleton length (a factor 9 would cancel $L=A$ modulo 23), and $L=9A$ itself meets the congruence without introducing a new prime divisor of the successor. Neither observation asserts full splitting or exact excess.
