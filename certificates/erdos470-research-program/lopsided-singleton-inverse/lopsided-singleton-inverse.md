# One inverse candidate for a lopsided singleton pair

This is an exact conditional classification in a recovered family, not an odd weird example. Use the [recovered two-terminal hypotheses](../two-terminal-rows/two-terminal-rows.md), and assume the strong recovered fringe: the old proper-$W$ sums have spacing at most two and contain $[92,s_W-92]$, where $s_W=W-210$; their $W$-translate is available in $A(M)$; and a complete low interval joins the translated row and the proper center of $M$. Here $W\mid M$ unitary, $M\ge4W$, and $W$ is sufficiently large as in the earlier theorem. Write $A(M)$ and $Y(M)$ for proper- and full-divisor sums, and $S=\sigma(M)$, $s=S-M$. We examine a possibly weird **singleton pair** $N=MPQ$ in the remaining lopsided regime. By the earlier reduction $D(M)=210$, $P=L+t$, $L=M/105\equiv1\pmod{8064}$, $t\ge2$ even, and $Q/P>s_W/2$, $Q<LP/t$.

Put
$$
 d=210(t+1)=D(MP),\qquad E=S(P+1)-dQ.
$$
Then a weird example forces
$$
 PW-d<E<PW,qquad Q=\left\lfloor\frac{S(P+1)-PW}{d}\right\rfloor+1.
$$
The strict interval contains at most one possible $Q$. Test that this inverse is prime, fresh and in the proposed regime, and that the strict inequality really holds. Within the stated hypotheses the remaining two checks are exact: $Y(M)$ must have no values strictly between $s_W$ and $W$, and either $E<Q$ or $E-Q\notin A(M)$. If all the checks pass, the specified odd $MPQ$ really is weird. No such input is exhibited.

## Localizing possible holes to five absolute windows

The lopsided bound gives $t<2L/s_W$, and the center-size inequality $s-2F+1\ge630(F+210)$ gives $L\ge6(F+210)$. In particular
$$
 0<\eta=210P-(S-2F+1)=d+2F-1<P,
$$
since $209t<418L/s_W$, $2F\le L/3-420$, and $s_W$ is large.

The two old rows, continuous low band, center and reflection imply that positive gaps of size 210 in $A(M)$ can only have endpoints $W$ and $M-W$ on the right. (The corresponding unreflected gap is between $s_W$ and $W$.) Consequently the full sum set $Y(M)=A(M)\cup(M+A(M))$ has 210-gaps only with right endpoints in
$$
 H=\{W,M-W,M,M+W,2M-W\}.
$$
Subdivided gaps need not occur at all. Let $B$ be the sum set of all $M$-divisors except 1. From $Y(M)=B\cup(1+B)$, every gap in $B$ is at most 211, and a 211-gap induces a 210-gap in $Y(M)$ with the same right endpoint.

For each $y\in B$, use its scaled $P$-row sum $Py$, reserving the divisor $P$ (the excluded coin 1 of $M$). In the unscaled proper-$M$ center make first $P$ and then $M$ optional. These two folds work because $P\le s-2F+1$ and $P\ge210+2F-1$. The resulting interval is $[Py+F,Py+S+P-F]$. Its length is $211P-\eta$. Adjacent $y$ values with gap at most 210 join, and a 211-gap ending at $e$ can leave holes only in $Pe+[F-\eta,F-1]$. Since $B$ has endpoints 0 and $S-1$, all integers of $[F,S(P+1)-F]$ except those five possible windows are represented by full divisors of $MP$, hence proper divisors of $MPQ$.

The positive singleton-pair excess satisfies $E\le S(P+1)-F$ because $dQ>F$, and $E<F$ would be covered by the old low sums and exact $2$-adic condition. If $E\ge F+3Q$, then $E,E-Q,E-3Q$ all lie in the long range and must all be in the five windows: the last two shifts use, respectively, the unused proper divisors $Q$ and $3Q$. This makes each of $Q/P$ and $3Q/P$ within $(\eta-1)/P<1$ of a positive difference of elements of $H$. As $3Q/P<3M/210$ and $M\ge4W$, only differences $W,2W$ can be this small. They cannot approximate both $Q/P$ and its triple when $W$ is large. Thus $E<F+3Q$, below the start of the second window, so only the window near $PW$ remains. If $E\ge F+Q$, subtracting $Q$ would leave the represented long range below that first window, because $Q>P>\eta$. Hence $E<F+Q$.

## The true hole and exact inverse

Write $Z=E-PW$ in the first window. The excess is a multiple of 210, so $Z$ is an odd multiple of 105. Every positive odd multiple of 105 up to $F$ is a proper-$M$ sum: the old center handles them below the upper fringe, the endpoint $W-210$ is represented, there is no odd multiple of 105 strictly between $W-210$ and $W$, the coin $W$ is present, and the second row and low bridge continue from there.

If $Z\ge0$, use $PW$ and the unscaled sum $Z$. If $Z\le-d$, use $P s_W$ (all proper-$W$ coins scaled by $P$) and the unscaled sum $S-(-Z-d)$. The latter is available by complementing the positive odd multiple $-Z-d$, which is at most $F-1$ in this first window. Equality $Z=0$ or $Z=-d$ is impossible by parity. This leaves the strict gap $PW-d<E<PW$. It is a genuine full subset-sum gap of $MP$ if $Y(M)$ has the old gap: choosing a scaled coefficient at most $s_W$ gives total at most $P s_W+S=PW-d$; a coefficient at least $W$ already gives $PW$ or more. If the old gap is subdivided, the first possible residue window is absent, so there is no weird singleton here.

All divisors involving $Q$ other than $Q$ are at least $3Q$; our localization gives $E<F+Q<2Q$. If $E\ge Q$, taking that one coin leaves $E-Q<F<P$, so it can only use the old unscaled $M$ sums and membership in $A(M)$ is exact. If $E<Q$, no $Q$-row coin is usable. This proves both necessity and sufficiency. Finally $E=S(P+1)-dQ$ makes the strict gap equivalent to
$$
 \frac{S(P+1)-PW}{d}<Q<\frac{S(P+1)-PW}{d}+1,
$$
which proves the inverse formula including the integral endpoint check.

If every prime of $U=M/W$ is greater than 92, the old-gap test is simply whether every prime of $U$ exceeds $W$. A fresh prime strictly between $s_W$ and $W$ destroys the gap itself. A prime $92<u\le s_W$ can be added to an old sum in $[92,s_W-92]$ to land strictly between $s_W$ and $W$: the required old interval $[s_W+1-u,W-1-u]$ meets that center. Conversely with all fresh primes above $W$, any sum below $W$ uses only old proper-$W$ divisors and cannot exceed $s_W$.

One additional arithmetic sieve: set $n=t+1$ and $K=W/105$. If $n\mid (L-1)(2L-K)$, the only possible strict-gap excess is $E=PW-105n$. This follows by reducing $S(P+1)-PW$ modulo $210n$, which has remainder $105n$ because the expression is an odd multiple of 105 and $n$ divides the displayed product. But $P\equiv n\pmod4$ and $W\equiv105\pmod4$, so this gives $4\mid E$, contradicting the exact seed valuation one. In particular $n\mid8064$ is excluded.

**Scope and attribution.** The director derived the reserved-coin intervals, absolute gap localization, strict inverse and arithmetic sieve. Team Nonexistence independently audited the exact endpoint, disjointness and insufficiency of any looser test. This treats only the singleton lopsided box; the higher exponent boxes from the two-terminal theorem remain open.
