# A quadratic character gate on the odd-exponent base

Let \(N\) be odd and \(2N-\sigma(N)=4d\) with \(d\) a signed integer. Then \(v_2(\sigma(N))=1\), so \(N=q w^2\) for one prime \(q\) occurring to an odd exponent. The exponent and prime are one modulo four. For every odd prime \(\ell\mid q+1\) with \(\ell\nmid d\),
\[
\left(\frac{-2d}{\ell}\right)=1.
\]
More generally, every odd prime \(\ell\mid\sigma(N)\) with \(\ell\nmid d\) satisfies \((2dq/\ell)=1\). Indeed each such \(\ell\) sees \(q w^2=N\equiv2d\); thus both \(q\) and \(w\) are units modulo \(\ell\). If \(\ell\mid q+1\), divisibility by \(\sigma(N)\) follows by grouping the odd-exponent block in pairs, and \(q\equiv-1\) specializes the character.

For **deficiency four** (\(d=1\)), every odd prime factor of \((q+1)/2\) is one or three modulo eight by the supplement for \((-2/\ell)\). Since \(q\equiv1\pmod4\), the integer \((q+1)/2\) is odd; multiplying these classes gives \(q\equiv1\) or \(5\pmod{16}\). This applies at any rank. For actual **positive excess four** use \(d=-1\): the relevant primes are one or seven modulo eight, so \(q\equiv1\) or \(13\pmod{16}\). This latter condition can be combined with the [two-divisor seed](../twohundredtwentyfirst/first-abundance-low-excess-pair-seed.md), but it does not alone force the prime three into the input.

## Application to the deficiency-four core divisible by 225

In [the verified maximal-denominator lane](../twohundredtwentyfirst/maximal-deficiency-four.md), \(225\mid C\). Everything in this paragraph is a statement about any odd deficiency-four \(C\) divisible by 225, independent of how it arose. The earlier index restrictions showed that \(13\mid C\) forces \(C=26325 U\) with every exponent of \(U\) even and \((U,3\cdot5\cdot13)=1\). Its unique odd-exponent base is then thirteen. But seven divides fourteen and \((-2/7)=-1\). **Thus thirteen cannot divide this core at all**, including at arbitrary rank and width. The earlier one-block and first-remainder-prime bounds in that subcase remain correct conditional statements and are now superseded by this obstruction.

If \(11\mid C\), the R221 comparison against \(9\cdot25\cdot11^2\) forces every further base \(p\) to exceed \(53599/851\); in particular the unique odd base \(q\) does. Since \(3\cdot5\mid C\), coprimality of \(C\) and \(\sigma(C)\) gives \(q\equiv1\pmod{12}\) and \(q\not\equiv4\pmod5\). The candidates for \(q<193\) after these elementary screens are 73,97,157,181, whose successor factors include respectively 37,7,79,7, all excluded by the character condition. Hence \(q\ge193\). Independently, the rank-four eleven branch had \(q\le144\), so the new character screen rules it out without a valuation scan.

Among the twelve residual rank-four supports from R221 (with both eleven and thirteen absent), the same test keeps exactly the five pairs with even/odd-exponent bases
\[
(17,37),\quad(17,193),\quad(17,241),\quad(19,37),\quad(23,37).
\]
Both original all-exponent replays cover these supports. [The exact character checker](check-character.py) regenerates the residue tests for the twelve pairs and the candidates below 193, and verifies an absolute core-size consequence. Namely, the core already has at least five prime bases. If eleven is absent, the two new even-exponent bases have sizes at least 17 and 19, and the odd one at least 37 (thirteen is absent and \(q\equiv1\pmod{12}\)). Hence \(C\ge225\cdot17^2\cdot19^2\cdot37=868538925\). If eleven is present, another even base is at least 67, and the odd base at least 193, forcing the still larger lower bound \(225\cdot11^2\cdot67^2\cdot193\). These are necessary restrictions on the same core, not a universal bound for odd weird numbers.

The director derived the character improvement and Team Nonexistence independently checked the all-rank logic and support reduction. Dot's [incoming core-rank audit](incoming/dot/INTAKE.md) is recorded separately with its terminal-equation correction and a positive control.
