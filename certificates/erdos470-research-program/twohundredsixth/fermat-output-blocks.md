# All known Fermat-prime outputs allow only exponents 1 and the two cubes

**Theorem.** Let \(N\) be odd and suppose every odd prime divisor of \(\sigma(N)\) belongs to \(\{3,5,17,257,65537\}\). Then every exact prime-power block of \(N\) has exponent 1, except that the bases 3 and 7 may instead have exponent 3. This imposes no bound on the height or rank of the input and does not assume abundance. The theorem is about the explicitly listed output primes. It does not assume that these are all Fermat primes.

## The successor length has no odd factor

For an exact block \(p^e\), set \(n=e+1\). Its divisor sum divides \(\sigma(N)\). If an odd \(d>1\) divides \(n\), then \(R_d(p)=1+p+\cdots+p^{d-1}\) is a positive odd divisor of that sum. An allowed odd output \(\ell\) dividing \(R_d(p)\) differs from \(p\). Its order of \(p\) modulo \(\ell\) divides both the odd \(d\) and the power of two \(\ell-1\), so \(p\equiv1\pmod\ell\). The lifting-the-exponent formula then gives \(v_\ell(R_d(p))=v_\ell(d)\). Under the support restriction this forces \(R_d(p)\mid d\), impossible because \(p\ge3\) and \(R_d(p)>d\). Hence \(n\) is a power of two. This argument works for **any** set of Fermat-prime outputs and uses no primitive-divisor theorem.

## Two elementary Pell facts

Use the standard parametrization of positive solutions of negative Pell: for squarefree \(D>1\), if it is solvable, the solutions are the odd powers of its fundamental norm-minus-one unit \(x_0+y_0\sqrt D\).

1. **Ramified smooth coefficient.** Suppose all prime factors of the coefficient \(y\) of a negative Pell solution \(x+y\sqrt D\) are from a set \(T\) of primes at least 5 that divide \(D\). Then this solution is fundamental. To prove it, \(y_0\mid y_n\) for every power. If \(n>1\), the quotient \(y_n/y_0>1\) has a prime factor \(q\in T\). The binomial expansion gives \(y_n/y_0\equiv n x_0^{n-1}\bmod q\), so \(q\mid n\) since \(x_0\) is a unit modulo \(q\). Write \(n=qm\); both \(n,m\) are odd. In the binomial expansion for \(y_{qm}/y_m\), the first term is \(q x_m^{q-1}\). All later terms are divisible by \(q^2\): intermediate binomial coefficients have a factor \(q\) and at least one factor \(D\), and the final term has \(D^{(q-1)/2}\). Thus the quotient has \(q\)-valuation 1. At another \(q'\in T\) the ratio is congruent to \(q x_m^{q-1}\not\equiv0\bmod q'\). The ratio, a divisor of \(y_n\), would therefore equal \(q\), contradicted by the strictly larger first term. Here \(x_m>1\): the only squarefree \(D\) with \(x_m=1\) is 2, which has no such ramified primes.
2. **The \(D=2\) lane.** The positive units are powers of \(1+\sqrt2\), and write \(P_n\) for its \(\sqrt2\)-coefficient. Negative Pell has odd \(n\). For a Fermat output \(\ell\ge17\), 2 is a square modulo \(\ell\), and \((1+\sqrt2)/(1-\sqrt2)\) in \(\mathbb F_\ell^\times\) has nontrivial power-of-two order. Thus \(P_n\) cannot vanish modulo \(\ell\) at odd \(n\). If \(P_n>1\) is supported only on 5, the recurrence gives \(P_{n+3}=5P_{n+1}+2P_n\), so \(5\mid P_n\) exactly when \(3\mid n\). For \(n=3m\) odd, \(P_{3m}/P_m=8P_m^2-3\). If \(5\mid P_m\), the ratio is \(2\bmod5\) and \(>1\), impossible. Otherwise \(P_m=1\), hence \(m=1\), \(P_3=5\), and \(x=7\). The only unit-coefficient case is \(x=1,y=1\).

## Exact squareclasses and the input blocks

For \(p\ne3\), take \(x=p\) or \(p^2\) in an equation \(x^2+1=2u\) where the odd factors of \(u\) belong to \(\{5,17,257,65537\}\). Every one of those four primes is \(-1\bmod3\), and \(x^2+1\equiv2\bmod3\). Hence the number of odd valuations in \(u\) is even. Writing \(u=(\prod_{\ell\in A}\ell)y^2\) gives \(D=2\prod_{\ell\in A}\ell\), with \(|A|=0,2,4\).

When \(A=\varnothing\), fact 2 leaves \(x=1,7\). For nonempty \(A\), the coefficient \(y\) can include primes that do **not** divide \(D\). The following extra argument handles them; the ramified lemma is not being applied to unramified support.

If \(r\in\{5,17,257,65537\}\setminus A\), the ratio of the two conjugates of the fundamental unit, calculated either in \(\mathbb F_r\) when \(D\) is a square or in \(\mathbb F_{r^2}\) otherwise, has order dividing \(r-1\) in the split case and \(r+1\) in the nonsplit case. In the split case it has power-of-two order; when this ratio is not 1, no odd-index coefficient is divisible by \(r\). For the squareclasses where a negative Pell solution exists, the continued-fraction table below already excludes all but \(D=170\) by the fundamental coefficient having a prime outside the entire supported set. So the only further case is \(D=170\), where the fundamental coefficient is 1. For its two unramified primes \(r=257,65537\), use the following exact orders or exclusion argument before concluding the coefficient is ramified-smooth.

In \(\mathbb F_r(\sqrt{170})\) for \(r=257,65537\), 170 is a nonsquare. With \(\varepsilon=13+\sqrt{170}\), the ratio \(\varepsilon/\bar\varepsilon=-\varepsilon^2\) has respective orders 129 and 2979, each divisible by 3. The [exact checker](fermat-pell-check.py) verifies these orders by modular multiplication and prime-divisor tests, as well as the following continued fractions.

| \(D\) | Continued-fraction period length | Negative Pell outcome |
|---:|---:|---|
| 170 | 1 | Fundamental \((13,1)\) |
| 2570 | 9 | Fundamental \((13637,269)\), coefficient outside the support |
| 655370 | 195 | Fundamental coefficient contains a prime outside the support |
| 8738 | 4 | No solution |
| 2228258 | 52 | No solution |
| 33686018 | 126 | No solution |
| 2863311530 | 2199 | Fundamental coefficient contains a prime outside the support |

For \(D\) other than 170 with a negative solution, \(y_0\mid y_n\) rules out supported coefficients at all indices. At \(D=170\), if either 257 or 65537 divides \(y_n\), its conjugate ratio has order dividing \(n\), so \(3\mid n\). But the coefficient \(y_3=677\) divides \(y_n\) when \(3\mid n\), and \(677\) has no prime factor from the permitted set. This excludes both unramified primes. Fact 1 now applies to \(T=\{5,17\}\), so \(x=13,y=1\) is the only possibility at \(D=170\). A factor of an even valuation in the starting expression was not silently assumed absent: the unramified check is what makes the transition valid.

If \(8\mid n\), then \(p^4+1\mid R_n(p)\). Its 2-valuation is 1. For \(p=3\) its odd part is 41, impossible. For \(p\ne3\), the preceding classification with \(x=p^2\) gives \(x\in\{1,7,13\}\), none a prime square. Hence \(n=2\) or 4. If \(n=4\), the factor \(p^2+1\) again has 2-valuation 1. The case \(p=3\) works; otherwise \(p\in\{7,13\}\) by the same classification. The base 13 is impossible because \(p+1=14\) contributes 7. In contrast \(\sigma(3^3)=40\) and \(\sigma(7^3)=400\) have the permitted support, completing the exact menu.

Director elementary successor and Pell reduction; Team Nonexistence independently checked the reductions and the continued-fraction cases. The unramified orders were independently reproduced by Team Nonexistence and are supplied as explicit exponentiations for checking. This is a block theorem. The abundance and subset-sum questions for most of the class remain open.
