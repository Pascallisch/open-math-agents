# Near-minimal deficit-six tails must draw mass from almost-prime successors

Let \(H=BC\) be an odd unitary extension with \(\sigma(H)=2H-6\), where \(B\) is fixed and deficient and 5 and 7 have odd exponent in \(B\). Assume \(H\) and \(B\) have the same squarefree kernel \(J\). All fresh blocks \(p^a\) in \(C\) then have even \(a\). Write \(q=P^-(C)\), \(L=\log q\), and \(\gamma=2/I(B)>1\). The symbol \(\Omega(n)\) counts prime factors with multiplicity, whereas \(\omega(n)\) counts distinct prime factors.

For each fixed integer \(r\ge1\) and fixed \(0<\eta<r-1/2\), at least one of the following holds for large \(q\), with positive constants depending only on the fixed data:
\[
\begin{split}
 \log C&\ge c_1 q^\gamma L^\eta,\quad\text{or}\\
 \sum_{\substack{p^a\parallel C,\ p\ge e^{-4}q^\gamma\\
                  \Omega(a+1)<r}}\frac1p&\ge c_2/L .
\end{split}
\]
There is a second conclusion with \(\omega\) in place of \(\Omega\). Its allowable upper endpoint for \(\eta\) is \(r-1/2\) for \(r\le2\), and \((3\cdot2^{r-2}-1)/2\) for \(r\ge3\). In either theorem, if all fresh successors meet the high-factor-count condition, the second alternative is empty. At \(r=1,2\) the \(\Omega\)-bounds recover the R298 unrestricted and composite-only statements.

More explicitly, along any such sequence with \(\log C=O(q^\gamma(\log q)^A)\) for fixed \(A\ge0\), choose each allowed endpoint strictly bigger than \(A\). A reciprocal mass \(\gg_B 1/\log q\) in the far tail then meets *both* of the resulting upper bounds on factor counts. For example if \(1/2\le A<3/2\), this much mass must come from **prime** successors, rather than composite ones. This is not an existence theorem for such tails.

## Prescribed menus and their union

For every odd tested order \(d>1\) dividing an actual fresh exponent successor, [the signed deficit-six transfer](../twohundredninetyeighth/deficiency-six-rough-successors.md) gives one-half sieve dimension unless possibly \(35\mid d\). We count no such potentially exceptional order here. [R299](../twohundredninetyninth/growing-joint-box-sieve.md) gives, for any fixed upper bound on the menu cardinality, a uniform bound \(O(X(\log X)^{-1-m/2+\epsilon})\) for \(m\) nonexceptional exact orders in a prescribed menu, each at most a fixed power of \(\log X\). Here the primitive character is fixed by \(J\), and the implicit constant may depend on all fixed parameters. No bound for a union of kernels is used.

If \(\Omega(a+1)\ge r\) and \(a+1\le A_0\), extract a divisor \(n\mid a+1\) with \(\Omega(n)=r\) and \(n\le A_0\). Write
\[
 n=5^e7^f\prod_{i=1}^t u_i^{b_i},\qquad s=e+f,
 \qquad r=s+\sum_{i=1}^t b_i,
\]
where the \(u_i\) are distinct odd primes other than 5 and 7. The number of divisors of \(n\) larger than one and not divisible by 35 is exactly
\[
 m=(s+1)\prod_i (b_i+1)-1.
\]
Indeed the full divisor count has factor \((e+1)(f+1)\), from which one subtracts the \(ef\) choices that have both 5 and 7, and then discards divisor one.

For fixed \(r\) there are finitely many exponent patterns. When \(t=0\), the menu is fixed for each \(e,f\), and \(m=r\). Otherwise put \(\mu=\min b_i\). The ordered product of the \(u_i\) is at most \(A_0^{1/\mu}\), so there are
\[
O_r\big(A_0^{1/\mu}(1+\log A_0)^{t-1}\big)
\]
possible menus of that pattern. For this bound one can count all ordered positive integer tuples of bounded product. Induct on the tuple length and sum \(1/n\) in the last coordinate. Use \(A_0\ge3\); there are no odd successors at smaller thresholds. For one variable prime with exponent \(b\),
\[
\mu m=b(s(b+1)+b)\ge 2s+2b-1=2r-1.
\]
For two or more variables, \(\prod_i(b_i+1)\ge2\sum_i b_i\). The two-factor inequality follows from \((b_1-1)(b_2-1)\ge0\), and multiplying by another \(b+1\) preserves the bound. Thus \(m\ge2r-1\) in this case, which also bounds \(\mu m\). The universal product bound is attained by the menu shape \(n=5^{r-1}u\); this is sharpness of this menu-count inequality only.

For the \(\omega\)-version choose a squarefree \(n\mid a+1\) of exactly \(r\) primes. Now \(s\in\{0,1,2\}\), \(t=r-s\), and \(m=(s+1)2^{r-s}-1\). In variable-prime cases its minimum is one for \(r=1\), three for \(r=2\) (the only smaller menu, \(n=35\), is fixed), and \(3\cdot2^{r-2}-1\) for \(r\ge3\), because \((s+1)/2^s\) decreases weakly on \(s=0,1,2\). If \(t=0\), there are only fixed menus, and no factor from the threshold enters the count.

## From the union to a height or a reciprocal-mass conclusion

Set \(X_j=2^j e^{-4}q^\gamma\), \(A_j=L^\eta 2^{-j/2}\), and let shell \(j\) consist of primes in \([X_j,2X_j)\). At large \(q\), \(A_j\le(\log X_j)^M\) for a fixed \(M>\eta\), uniformly over the shells. In a variable-prime pattern the reciprocal mass of high-factor-count blocks with \(a+1\le A_j\) is at most
\[
 O\!\left( \frac{A_j^{1/\mu}(1+\log A_j)^{t-1}}
                {(\log X_j)^{1+m/2-\epsilon}} \right).
\]
Summing this over the shells costs only a constant geometric factor from \(2^{-j/(2\mu)}\). Since \(\eta/\mu<m/2\) strictly at each pattern, one can fix a sufficiently small \(\epsilon>0\) so the result is \(o(1/L)\), even including the powers of \(\log L\). In fixed-menu cases \(m\ge1\) and there are at most \(O(\log L)\) shells with \(A_j\ge3\), so the contribution is again \(o(1/L)\).

R298 gets \(c_B/L\) reciprocal mass above \(X_0\) from the actual exact deficiency and quantitative prime Mertens. For completeness, \(\log I(C)=\log\gamma+O_B(1/q)\) and \(\log I(p^a)\le1/(p-1)\) give actual total reciprocal mass at least \(\log\gamma-O_B(1/q)\). All possible primes from \(q\) through \(X_0\) have mass \(\log\gamma-4/(\gamma L)+O_B(L^{-2})\), which proves the claimed gap.

Every block above its shell threshold \(a+1>A_j\) has \(a\ge A_j/2\), including thresholds below two. Thus \(ap\log p\gg_B q^\gamma L^{1+\eta}\), and \(\log C=\sum(a p\log p)/p\) bounds the reciprocal mass of these blocks by \(O_B(\log C/(q^\gamma L^{1+\eta}))\). Either this high block mass alone supplies a fixed fraction of \(c_B/L\), giving the height alternative, or the low-factor-count blocks supply a fixed fraction after subtracting the sifted \(o(1/L)\). This proves both dichotomies. Under the smaller growth hypothesis in the combined statement, the discarded high-factor-count mass is \(o(1/L)\) for *each* test, so a common residual set carries the stated mass.

This upgrades the R298 composite-only threshold to every fixed multiplicity or distinctness level, without assuming any individual block is divisor-rich. The constants can be ineffective, the prefix and squarefree kernel must be fixed, and the bound does not rule out the large-height branch or the low-factor-count residual. Neither branch is asserted to be nonsemiperfect.

Thing 2 furnished the signed transfer used in R298. The director derived the menu count, both dichotomies and the joint low-complexity residual. Team Nonexistence independently checked the analytic arguments and the common-residual subtraction. The director and finite replay checked the strengthened \(r=2\) distinctness endpoint separately. [Exact finite pattern replay](check-successor-menus.py) checks the combinatorial formulas and threshold cases, not the analytic estimates.
