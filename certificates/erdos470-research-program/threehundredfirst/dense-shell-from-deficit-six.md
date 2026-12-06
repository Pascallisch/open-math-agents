# A short exact deficit-six tail contains a dense shell of low-complexity blocks

Let \(H=BC\) be as in [R300](../threehundredth/almost-prime-successor-mass.md): \(B\) is fixed, odd and deficient, 5 and 7 have odd exponent in \(B\), \(\gcd(B,C)=1\), \(H\) and \(B\) have the same squarefree kernel, and \(\sigma(H)=2H-6\). All fresh exponents \(a\) of \(p^a\parallel C\) are even. Put \(q=P^-(C)\), \(L=\log q\), and \(\gamma=2/I(B)\). Fix \(A\ge0\) and assume
\[
                         \log C=O(q^\gamma L^A).
\]
Here and below constants are fixed along the hypothetical sequence as \(q\to\infty\).

Choose either or both factor-count tests of R300, and call a successor low-complexity if it passes all chosen tests (has count strictly below its specified integer \(r\)). Write \(\eta_*\) for the smaller chosen endpoint if both are used, or the endpoint for the single test. It is \(r-1/2\) for \(\Omega\), and for \(\omega\) it is \(r-1/2\) when \(r\le2\) and \((3\cdot 2^{r-2}-1)/2\) otherwise. Suppose \(A<\eta_*\). Fix \(0<\beta<\eta_*-A\), \(0<\nu<1\), and let
\[
 Y=q^\gamma L^{-\beta},\qquad T=q^\gamma L^A/(\log L)^\nu.
\]
The actual blocks with all three properties
\[
        p\ge Y,\qquad p(a+1)\le T,\qquad a+1\text{ low-complexity}
\]
carry reciprocal mass at least \((\beta/\gamma-o(1))\log L/L\). Consequently one dyadic shell \([X,2X)\), with \(Y\le X\le T\), contains \(\gg X/\log X\) such bases. For \(A<3/2\) one can use \(\Omega(a+1)<2\), so the selected successors are prime. Then, for any fixed \(\epsilon>0\), at least \(\gg_\epsilon L^{1/2-\epsilon}\) distinct prime successors are represented in the shell. All these successor primes are smaller than \(q\) for large \(q\).

## Proof of shell concentration

Exactly as in R298, the total reciprocal mass of the actual fresh primes is at least \(\log\gamma-O_B(1/q)\). Use quantitative prime Mertens up to \(Y\). Since \(\log Y=\gamma L-\beta\log L\), all primes between \(q\) and \(Y\) contribute at most
\[
 \log\gamma-\frac{\beta}{\gamma}\frac{\log L}{L}
       +O_{B,\beta}((\log L)^2/L^2).
\]
Endpoint conventions change this by at most \(O(1/q)\). Thus the actual mass at \(p\ge Y\) exceeds \((\beta/\gamma-o(1))\log L/L\).

Shift the starting shell of R300 to \(Y\). For \(X_j=2^jY\), take threshold \(L^\eta2^{-j/2}\) with \(A+\beta<\eta<\eta_*\). Below that threshold, the total mass of the blocks failing at least one complexity test is \(o(1/L)\): the R300 union bound is unchanged because \(\log X_j\gg_B L\), the threshold remains polylogarithmic in each \(X_j\), and the shell and exponent-pattern sums are exactly the same. Above the threshold each such block costs \(a p\log p\gg_B Y L^{1+\eta}\) per unit of reciprocal mass. Its aggregate reciprocal mass is at most
\[
 O\big(\log C/(Y L^{1+\eta})\big)
     =O(L^{A+\beta-\eta-1})=o(1/L).
\]
The union over two complexity tests, when used, is still negligible. Independently, \(p(a+1)>T\) and \(p\ge Y\) imply \(a p\log p\gg_B TL\), so removing those blocks costs \(O((\log L)^\nu/L)=o(\log L/L)\) reciprocal mass. This proves the claimed lower bound with its leading coefficient.

The survivors lie between \(Y\) and \(T\), which meet only \(O(\log L)\) shells. One shell contains mass \(\gg1/L\), hence at least \(\gg X/L\) actual bases. Within the whole range \(\log X\asymp_B L\). For the prime-successor case, each given odd prime successor \(t\) costs half a sieve dimension in the fixed conductor, as every such order is nonexceptional. The uniform prescribed-menu estimate in [R299](../twohundredninetyninth/growing-joint-box-sieve.md) bounds its bases by \(O_\epsilon(X/(\log X)^{3/2-\epsilon})\); here \(t\le T/Y\le L^{A+\beta}\) for large \(q\). Dividing the actual shell count by this per-label bound proves the asserted diversity of prime successors.

## Transfer to an attained divisor-sum interval

Let \(P_0\) be the product of the selected complete prime powers in that shell, and \(s_0=\sigma(P_0)-P_0\). The [distribution-free shell theorem R238](../twohundredthirtyeighth/distribution-free-dense-shell.md) applies at arbitrary exponent heights because the prime count exceeds \(X^{9/10}\) for large \(q\). It gives an attained proper-divisor interval \([g,s_0-g]\) with \(g=O(X^4)\). More sharply, the local quadratic-template construction from [R240](../twohundredfortieth/quadratic-templates-cubic-fringe.md) uses only the shell containing \(n\gg X/\log X\) actual primes. Its weighted repeated-gap and short-interval upper-prime-count arguments, with \(x=X\), give \(g=O(X^3\log X\log\log X)\) before any exterior folding. R240's global spread hypothesis was used to *find* the shell and to fit the other primes; here shell existence was proved separately and the fit is checked below. We have \(\log P_0\gg X\) from the actual number of bases and \(s_0\gg P_0/L\) from the distinct divisors \(P_0/p\).

Choose a fixed sufficiently small \(c>0\) so that \(Z=\exp(cX)\) satisfies \(Zg=o(s_0)\). Let \(H_0\) be the unitary divisor of \(H\) retaining every complete block with base at most \(Z\). It contains \(P_0\) and \(B\) for large \(q\). For each remaining base \(p\le Z\) of \(H_0/P_0\), an interval \([g,U]\) of sums can absorb arbitrary powers of \(p\) whenever \(U-g\ge pg-1\). Indeed use separate copies of the old allowed divisors in rows \(1,p,\ldots,p^a\). At row \(j\), the previously attained interval is \([g,U(1+p+\cdots+p^{j-1})]\). The width of that interval is at least \(p^jg-1\): multiply \(U\ge(p+1)g-1\) by \(p^{j-1}\) and subtract \(g\), using \((p^{j-1}-1)(g-1)\ge0\). Thus the translates by the current row's available multiples \(p^j g,\ldots,p^j U\) overlap or touch, both with each other and with the option of skipping the row. This proves the new upper endpoint \(U(1+p+\cdots+p^j)\). All rows contain distinct divisors with a proper \(P_0\) component. The first fold fits since \(s_0-2g\gg Zg\); subsequent widths only grow.

In particular \(H_0\) has every integer from \(g\) through \(\sigma(H_0/P_0)(s_0-g)\) represented by distinct proper divisors, with upper endpoint \(\gg H_0/L\). At most \(O(L^{A+\beta})\) complete blocks of \(H\) were omitted: each has base \(>Z\) and costs more than \(cX\) in \(\log C\), and \(X\ge q^\gamma L^{-\beta}\). For *any* abundant multiple of \(H_0\) whose actual excess belongs to its attained interval, the proper divisor representation proves semiperfection via the complementary subset. This does not claim that a bounded excess below \(g\) is represented, or that arbitrary outlier bases can be folded. In particular it does not settle Erdős 470(i).

Director derivation and transfer, using Thing 2's signed arithmetic transfer through R298 and the earlier director/First Abundance shell proof and audit. Team Nonexistence independently checked the mass concentration, distinct-label deduction and shell transfer. The elementary row joins are [replayed separately](check-row-fold.py).
