# Two terminal squares cannot give the first abundant stationary completion

Team Existence, 5 December 2026. Use the stationary hypotheses and additive endpoint proved by Team Nonexistence and the director. Write $v=V/819=11011$, $S=V-819=9017190$, $p=2w+u$ and $c=u+1$. The necessary spacing gives $q>pS$ and $p>uS$. If $Wp^2q^2$ were a first nondeficient weird endpoint, its normalized excess would equal $H=pv-j$ for $1\le j\le u$. These conditions contradict an integer factorization. The proof allows arbitrarily large $p,q,u$ and uses no bound on the number of primes in $W$. [Additive endpoint and spacing](../nonexistence/core-410-cardinality.md) · [Independent endpoint audit](cofactor-stationary-endpoint.md)

Put $D=up+c$ and $T=(p-u)p^2-Dq$. The exact divisor sum gives

$$T(q+1)=D+H=p(u+v)+c-j.$$

Thus $1\le T<(u+v+1)/S$, which requires $u>S-v-1>v$. In particular $T\le u+v<D$. Since $up\equiv-c\pmod D$, the definition of $T$ gives

$$D\mid M=u^3T+c^2(u^2+c).$$

Both $D$ and $M$ equal one modulo $u$. Therefore $M/D=uh+1$ for an integer $h$. To locate it, write $\varepsilon=T(p-u)-u(u+v)$. Multiplying the first displayed equation by $D$, replacing $Dq$ by $(p-u)p^2-T$ and dividing by $p^2$ gives

$$\varepsilon=\frac{c(u+v)+u(c-j)}p+\frac{c(c-j)-T(D-T)}{p^2}.$$

The first summand's $c(u+v)/p$ dominates $TD/p^2$ since $T\le u+v$ and $D<pc$. This proves $\varepsilon>0$. For the upper bound, $c\le4u/3$, $v<u$, $j\ge1$, $T<D$ and $c<p$ give $\varepsilon<4u^2/p+1$.

Expanding $M=D(uh+1)$ and substituting $T(p-u)=u(u+v)+\varepsilon$ gives

$$D(T-h)=(v-3)u^2+p-4u-2+Tc+u\varepsilon.$$

This is positive, since $v>3$ and $p>uS>4u+2$. On the other hand $D>up$, $u/p<1/S$, $T<u+v+1\le2u$ and the upper bound on $\varepsilon$ imply

$$0<T-h<\frac{v}{S}+\frac1u+\frac3S+\frac4{S^2}+\frac1p<1.$$

This contradicts integrality of $T-h$. With the earlier eliminations of $(3,1),(3,2),(2,3)$, the remaining exponent pairs for a minimal nondeficient completion are $(1,1)$ and $(2,1)$. The conditional algebraic construction at $(2,2)$ in the independent endpoint note has no solution under the stationary spacing conditions. [Symbolic identities and integer bounds](cofactor_stationary_two_squares.py) · [Receipt](cofactor-stationary-two-squares.json)

The same contradiction holds for another inherited gap with $v=W_0/819\ge11011$ and $S=819(v-1)$ under the identical spacing assumptions. The last estimate only improves, since $v/S$ decreases and $1/S$ decreases.
