# A shared output and the remaining factors of two divisor sums

Let $N=H x^a y^b$ be any odd abundant number, with $x,y$ distinct primes occurring exactly to the positive heights $a,b$. Put $E=\sigma(N)-2N>0$, $F=\sigma(x^a)$, $G=\sigma(y^b)$, and let $Q>1$ be any **integer** dividing both $F$ and $G$. In particular $Q$ can include several different output primes at once. Then
\[
 75 E N>8FG\min\left(\sqrt Q,\frac{Q}{\max(F,G)^{1/3}}\right). \tag{1}
\]
Consequently if $L=FG/Q^2$ is the product of the remaining factors of both block sums, then
\[
 75EN>8 Q^{5/2}\min\bigl(L,Q^{1/6}L^{2/3}\bigr)
       \ge 8Q^{5/2}L^{2/3}. \tag{2}
\]
If at least one height is two, then $75EN>8\sqrt Q\,FG$ without the minimum. If at least one height is one, then $15EN>2QFG$. There is no restriction on the prime support of $H$, the spread of the inputs, coprimality between $N$ and its divisor sum, or the existence of a deficient proper divisor. The composite $Q$ must divide each of the two named block sums. A square divisor of the full output can have its constituent primes distributed in other ways.

Write $V=x^a y^b$, $z=\min(x,y)$, $Z=\max(x,y)$. The geometric sums give $V>(1-1/x)(1-1/y)FG\ge8FG/15$. If $I(H)=\sigma(H)/H\ge2$, then
\[
 E\ge2H V(I(V)-1)\ge 2HV/z\ge2H\sqrt V>Q .
\]
Here $z\le\sqrt V$, and $F,G\ge Q$. Therefore when $E<Q$, the core $H$ is deficient. The deficiency is at least one and abundance requires
\[
 \frac1{2H}\le\frac{2H-\sigma(H)}{2H}
        <\frac1x+\frac1y\le\frac2z,
\]
by the ordinary saturated prime supply. Thus $z<4H$. If $E\ge Q$ then (1), (2) and both height-specific conclusions follow directly from $H\ge1$ and $V>8FG/15$. We now assume $E<Q$.

Since $Q\mid\sigma(N)=2N+E$ and $x^{a+1}\equiv y^{b+1}\equiv1\bmod Q$,
\[
                     2H+E xy\equiv0\pmod Q. \tag{3}
\]
Its left side is strictly positive, so
\[
 Q\le 2H+EzZ < 5E H Z
\]
using $Z\ge3$, $E\ge1$ and $z<4H$. If both heights are at least three, $Z<\max(F,G)^{1/3}$, yielding the second denominator in (1).

If $a=1$, $x\equiv-1\bmod Q$, so $Q\mid 2H-Ey$. This integer cannot be zero since $y$ is an odd prime and $y\nmid H$. Its absolute value is at most $\max(2H,Ey)$. If $2H<Q$ then $y\ge Q/E$; also $x+1$ is divisible by $Q$, so $x\ge Q-1$. The singleton implies that $\sigma(N)$ is even and hence $E\ge2$. Since $Q\ge2$, $x\ge Q/E$. Thus $H>z/4\ge Q/(4E)$. The same lower bound follows if $2H\ge Q$.

If $a=2$, multiplying $x^2+x+1\equiv0\pmod Q$ by $(Ey)^2$ and substituting (3) gives
\[
                   Q\mid (2H)^2-2HEy+(Ey)^2 .
\]
The expression is positive and at most $\max(2H,Ey)^2$. If $2H\ge\sqrt Q$, then $5EH>\sqrt Q$. Otherwise $y\ge\sqrt Q/E$ and $x^2>(2/3)Q$, so $z\ge\sqrt{2/3}\,\sqrt Q/E$. Now $H>z/4$ gives $5EH>\sqrt Q$. Both arguments apply symmetrically to the other height. They complete (1) and its height-specific refinements. Finally $\max(F,G)\le FG/Q=QL$ gives (2).

Earlier work established the same product multiplicity setting for a repeated prime at arbitrary excess [with exponent $19/8$](../../fortyfifth/paired-remainders.md). At actual excess two, Nonexistence I's [two-supplier prime result](excess-two-square-output.md) has the stronger cubic dependence. Nonexistence I derived the composite shared-factor exponent $5/2$ at excess two and the director independently extended it to arbitrary $E$ with a factor $9E^3$. The coupling in (1)–(2) and its linear dependence on the actual excess use the extra core-deficiency argument above. It does not imply that some prescribed share must be large in every odd weird number. Independent review is pending.
