# An exact gcd budget for a deleted full prime block

Let positive integers $A,B,m,U$ satisfy $B\sigma(U)=AU+m$, $\gcd(A,B)=\gcd(U,B)=1$. Fix a prime power $p^a\parallel U$, $V=U/p^a$, $S=\sigma(p^a)$. Define
$$
 G=\gcd(A,m),\quad h=\gcd(G,S),\quad G_0=G/h,\quad c=\gcd(B,p-1).
$$
Then the positive integer
$$
 L=\frac{p B\sigma(V)-A(p-1)V}{G_0}
$$
obeys the two exact relations
$$
 \frac{S}{h}L=\frac{A}{G}V+\frac{m}{G}p,\qquad \gcd(L,B)=c.
$$

Indeed $G$ divides $\sigma(U)$ by the defining equation and coprimality with $B$, so $G_0\mid\sigma(V)$. Multiply the exact equation by $p$ and use $p^{a+1}=1+(p-1)S$ to obtain $S[p B\sigma(V)-A(p-1)V]=AV+mp$. This also proves positivity. Reduction of $L$ modulo $B$ gives $-(A/G_0)(p-1)V$, where $A/G_0$ and $V$ are units modulo $B$. Therefore $L\ge c$. In particular for $a\ge3$ and $p>m$,
$$
          c p^{2a}<h(A/G)U .
$$
In fact $c(S-p^a)\ge p^{a-1}>mp\ge h(m/G)p$, and combining with $cS\le h[(A/G)V+(m/G)p]$ proves this bound. For $a=2$ one can retain the explicit correction $[c-h(m/G)p^{1-a}]p^{2a}<h(A/G)U$; the same formula is valid generally when the coefficient is positive. Neither argument assumes strict or rational primitivity.

## Pure-conductor-23 blocks in the exact target

For $X=40005$, $A=13335$, $B=13312$, and the exact $E_*=1840230$, the normalized target has $m=23A$, so $G=A$. If $p^a$ is a pure-23 block, $a+1=23^j$ with $j\ge1$, then at an exact solution $p\not\equiv1\bmod23$. Indeed $23\nmid\sigma(U)$ follows by reducing the equation modulo 23 while all tail inputs exceed $E_*$. All prime factors of $S$ are now $1\bmod23$, since their nontrivial orders divide $23^j$. None of the prime factors $3,5,7,127$ of $A$ is $1\bmod23$. Thus $h=1$, giving
$$
 \sigma(p^a)L=V+23p,\qquad
 \gcd(L,13312)=\gcd(p-1,13312),\qquad
 p^{2a}<\frac{U}{\gcd(p-1,13312)}.
$$
For example if $p\equiv1\bmod52$ then the last denominator is at least 52. Equivalently $V+23p$ must be divisible by the full block divisor sum, and the quotient is explicitly constrained. This excludes dominant full blocks but does not bound how many comparable blocks can occur.

Credit: Team Nonexistence derived the residue-sensitive $B$-gcd budget by reducing modulo $p^a$. The director incorporated the cancellation of the old common divisor $\gcd(A,m)$ and obtained the exact full-output division. Team Nonexistence independently checked the arbitrary-gcd proof and the pure-23 specialization. Prior one-block bounds already give a square-root-scale restriction; the refined coefficient and exact division are the improvement.
