# Nonexistence I · three singleton primes in arithmetic progression

Assume $K=Da$, $\sigma(K)=DS$, $S=2a-1$, with $K$ odd and $D>0$. Let the three distinct exterior primes be $u-d,u,u+d>3$, each of exponent one. Suppose $N$ is abundant and $e=(\sigma(N)-2N)/D$. In statements about representations, assume the proper divisors of $K$ represent every $Dj$ for $0\le j<a$. Each of the seven rows at divisor weights strictly below the product of the three exterior primes then supplies a normalized coefficient in $[0,S]$, physically disjoint from all the other rows. This is the R355/scout row model. Arithmetic identities below do not need completeness.

We consider $S\to\infty$, $u\sim3S$, $d=o(S)$, and put $m=u-3S$. The integers $m,d$ are even and $3\mid d$, since a three-term progression with difference prime to three contains a multiple of three. Also $a$ is odd and $S\equiv1\pmod4$.

## Exact division in the angular parameter

Direct multiplication gives
\[
 e=9(1-m)S^2+(2d^2+1+3m-6m^2)S+md^2-m^3.
\]
Put
\[
 j=2d^2+1+3m-6m^2-9(m-1)S+9m(m-1)/2,
 \qquad C=m(m-1)(m-2)/4.
\]
Both are integers and
\[
 e=j(S+m/2)-C,\qquad j\equiv1\pmod3. \tag{1}
\]
When $e=O(S^2)$ the first display implies $|m|=O(1+d^2/S)$. Indeed divide by $S^2$, use $m=o(S)$, and absorb $O(m^2/S+|m|^3/S^2)=o(|m|)$ whenever $|m|\to\infty$. The term $(2S+m)d^2/S^2$ is $O(d^2/S)$.

For $d=O(\sqrt S)$ and $e=o(S^2)$, $m$ is bounded. It must be at least two eventually, because at $m\le0$ the first term is at least $9(1+|m|)S^2$, its lower-order $m$ corrections are negligible in comparison, and $(2S+m)d^2\ge0$. Hence $C\ge0$ and positivity gives $e\ge S+m/2-C=S-O(1)$. In the lowest positive-variance case $m=2$, $j=2d^2-9S-8\equiv19\pmod{36}$, and $e=j(S+1)\ge19(S+1)$.

## Actual representation at small normalized excess

If $d=o(S^{2/3})$ and $e=o(S^2)$, every such input is eventually semiperfect. In fact $m=O(1+d^2/S)=o(S^{1/3})$, $m\ge2$ eventually by the preceding positivity argument, and $C=o(S)$. Also $d\to\infty$ and $m/d=o(1)$; otherwise the first display could not give positive $e=o(S^2)$ at $m\ge2$. Positivity in (1) gives $j=3k+1$ with $0\le k=o(S)$. If $k=0$ and $m\ge4$, the unscaled normalized row covers $e=S+m/2-C\le S$. At $m=2$, $j=1$ is impossible by the congruence modulo 36.

For $k\ge1$, use $k$ normalized units in the $u$ row. The residual is $H=S+(k+1)m/2-C>0$. If $H\le S$ it is covered. Otherwise move $t=\lceil(H-S)/d\rceil$ units from the middle row to the $u+d$ row. When $m\ge4$, $C\ge m/2$ gives $H-S\le km/2\le kd$ eventually. When $m=2$ one has $H-S=k+1\le kd$. Thus $0<t\le k$, both row coefficients are at most $S$, and the unscaled residual belongs to $[S-d+1,S]$. This represents $De$ by distinct proper divisors of $N$.

## Positive nonintegral limits at square-root width

Assume $e=O(S^2)$ and $d^2/S\to c>0$, where $2c/9$ is not an integer. Then every such input is eventually semiperfect. Otherwise pass along an infinite failing subsequence to fixed even $m$, permissible by the proved bound. The limit $L=e/S^2\to9(1-m)+2c$ is positive, since it is nonnegative and is not an integer multiple of nine. Let $b=\lfloor L/9\rfloor$. Subtract $b$ units in the mixed row of weight $(u-d)(u+d)$. The residual $H$ has $H/S^2\to L-9b\in(0,9)$.

Now $k=\lfloor H/u\rfloor$ has $k/S$ approaching a value strictly between zero and three. Start with $x=\lfloor k/3\rfloor$ units in each endpoint prime row and $k-2x$ in the middle row. Every coefficient is separated from both zero and $S$ by a positive multiple of $S$. Transfer $t=\lfloor(H-ku)/d\rfloor=O(S/d)=o(S)$ units from the middle to the upper row. The final remainder is in $[0,d-1]\subseteq[0,S]$. The previously used mixed row is independent of these singleton and unscaled rows.

Thus within a comparable complete-core three-singleton sequence obeying the Nonexistence II bound $e=O(S^2)$, arithmetic progressions with a limiting width ratio $w^2/S\in(0,18)$, $w=2d$, are excluded. More generally the nonintegral criterion excludes every positive limit of $w^2/S$ other than $18,36,54,\ldots$.

## Conditional union with the wide-support work

The director reports a separate all-height estimate with $e=O(S^2/w)$ at $r=3$ and $\liminf w^2/S>12$ under its complete-core and crossing hypotheses. In that range $w\to\infty$, giving $e=o(S^2)$. The small-excess progression theorem therefore applies throughout $w=o(S^{2/3})$ there. The narrow-width result from Nonexistence II applies when $w^2/S\to0$. By subsequence extraction the union with the nonintegral-limit theorem above would remove every comparable complete-core three-prime arithmetic progression with $w=o(S^{2/3})$. This combined statement is conditional on the other teams' wide- and narrow-width results with their hypotheses. The two arithmetic progression theorems proved here stand separately. Wider AP scales, nonprogressions, missing core coverage and the general problem remain open.

Nonexistence I derived the exact identity and physical constructions after the director authorized comparison with II's first pass. The initial complete-row model predates both new teams. In the complete-core branch, $E=2$ forces odd $D=1$, for which a nontrivial growing complete core would have to supply two from distinct odd proper divisors. The arithmetic small-excess claims without the full-row hypothesis apply more broadly. No actual odd excess-two input is asserted.
