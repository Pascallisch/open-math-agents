# A cubic bound for a repeated output prime at actual excess two

Let $N$ be odd with $\sigma(N)=2(N+1)$. For every odd prime $q$ satisfying $q^2\mid N+1$,
\[
                         15 N>8q^3. \tag{1}
\]
No leastness, restrictions on exponent heights, spacing assumption, or rank bound on $N$ is needed. The [prior two-remainder theorem](../../fortyfifth/paired-remainders.md) gives $N\gg q^{19/8}$ for a repeated output prime at arbitrary positive excess with strict primitivity. Here the actual target two furnishes the simultaneous remainder of two full input blocks. The result leaves positive odd outputs that are squarefree, or whose repeated prime factors are below the bound.

For each full block $p^v\Vert N$ write $F=\sigma(p^v)$. If an odd integer $Q>1$ divides $F$, then $Q\mid N+1$, $p^{v+1}\equiv1\pmod Q$ and, writing $M=N/p^v$, one has
\[
 M\equiv-p\pmod Q,\qquad M+p\ge2Q,\qquad
 p^v\ge ((p-1)Q+1)/p>(1-1/p)Q.  \tag{2}
\]
The even integer $M+p$ is a positive multiple of the odd $Q$. The director's sharp single-prime proof in fact applies to each such odd $Q$ (the original elementary argument is unchanged by compositeness). An elementary weaker estimate suffices here: if $Q=q^2\mid F$ and $p\le q^2$, then $M\ge2q^2-p\ge q^2$, whence $N>(2/3)q^4$. If $p>q^2$ and $v\ge2$, $N>q^4$. If $p>q^2$ and $v=1$, then $p\equiv-1\pmod{q^2}$, hence $M\equiv1\pmod{q^2}$. An odd abundant integer needs at least three distinct primes because $(3/2)(5/4)<2$, so $M>1$ is odd and $M\ge2q^2+1$. This disposes of every single-block case without using the stronger director estimate.

Otherwise primality of $q$ and multiplicativity of $\sigma$ require at least two distinct blocks $x^a,y^b$ whose divisor sums contain $q$. Write $H=N/(x^a y^b)$. The claimed selection of two suppliers is specific to a prime $q$: the prime factors of a composite number can be distributed differently among the blocks. Now $x^{a+1}\equiv y^{b+1}\equiv1\pmod q$. Multiplying $N\equiv-1\pmod q$ by $xy$ gives
\[
 H+xy\equiv0\pmod q,\qquad H+xy\ge2q. \tag{3}
\]
The second statement again uses oddness. By (2) the product $x^a y^b$ exceeds $(1-1/x)(1-1/y)q^2\ge8q^2/15$ since $x,y$ are distinct odd primes. Thus $H\ge q$ proves (1); assume $H<q$, so $xy>q$. In all cases $H\ge5$: $H=1$ would leave just two prime bases, and at $H=3$ the index is strictly below $(4/3)(5/4)(7/6)=35/18$. The smallest possible odd abundant $N$ already satisfies $N\ge3\cdot5\cdot7=105$, which disposes of $q=3$.

* If $a,b\ge3$, $N\ge H(xy)^3>q^3$.
* If $a=1$ (or symmetrically $b=1$), $x\equiv-1\pmod q$ gives $H\equiv y\pmod q$. Since $y\nmid H$, the two odd numbers differ, so $y\ge H+2q$ as $H<q$. At $b\ge2$ we have $x\ge2q-1$ and $N>q^3$. At $b=1$ we would also have $y\equiv-1\pmod q$, and hence $H\ge2q-1$, a contradiction.
* If $a=b=2$, both $x,y$ are roots of $Z^2+Z+1$ modulo the prime $q$. Subtraction gives $q\mid(x-y)(x+y+1)$, so either $q\mid x-y$ or $q\mid x+y+1$. In both cases $\max(x,y)\ge(q-1)/2$. The other squared block exceeds $2q/3$ by (2). As $H\ge5$, this yields $N>(5/6)q(q-1)^2\ge8q^3/15$ at every $q\ge5$.
* It remains to assume $a=2$ and $b\ge3$. By (3) and $x^2+x+1\equiv0\pmod q$,
\[
                 q\mid H^2-Hy+y^2.
\]
The divisible quantity is positive and at most $\max(H,y)^2$. If $b\ge4$ and $y\ge\sqrt q$, then $y^b\ge q^2$, $x^2>2q/3$, giving $N>2q^3/3$. If $b\ge4$ and $H\ge\sqrt q$, then $y^{b-2}\ge\sqrt{y^b}>\sqrt{2q/3}$ and $N=H(xy)^2y^{b-2}>\sqrt{2/3}\,q^3$.
* If $b=3$, $q$ divides $(y+1)(y^2+1)$. If $y\equiv-1\pmod q$, (3) gives $H\equiv x\pmod q$, and their unequal odd values give $x>2q$ as before. Since $y^3>2q/3$ this suffices. In the other case $q\mid y^2+1$, so $y^2\ge q-1$ and $q\mid H^2-Hy-1$. If $H\ge y$, then $Hy\ge q-1$; if $H<y$, the positive integer $Hy-H^2+1$ is divisible by $q$ and $Hy\ge q+H^2-1\ge q$. Thus $N=(xy)^2Hy>q^2(q-1)>8q^3/15$.

These cases prove (1). The director developed the single-supplier all-prime square-root bound first and suggested auditing its exact-congruence regime. Nonexistence I observed the odd composite block-divisor extension, then derived (3), the split-supplier case analysis and the displayed explicit constant independently. Independent director and referee review is pending.
