# The two surviving cofactor equations

For \(E=18\), the twin-prime curve requires \(A=6u+15,\ \sigma(A)=12u+6\), and \(v=u+2\). For \(E=30\), the gap-four curve requires \(A=2u+7,\ \sigma(A)=4u+6\), and \(v=u+4\). Write \(D=2A-\sigma(A)\). These give \(D=24,8\), respectively. Every odd weird witness on the second curve has at least **13 distinct primes in \(A\) and 15 in \(N=Auv\)**. Both unrestricted divisor-sum equations remain open. [Small-excess classification](../../finite-cancellation-patterns/scout-cancellation.md)

## Primary sources and numerical scope

* M. F. Hasler explicitly asked whether an odd deficiency-eight integer exists in 2017. In January 2026 Alexander Violette recorded the Eulerian form \(A=\rho^{4j+1}y^2,\ \rho\equiv1\bmod4\) on this sequence. Max Alekseyev reports that the complete list of odd integers with \(|\sigma(n)-2n|\le10\) through \(10^{24}\) contains no deficiency-eight integer. This supplies \(A>10^{24}\) on the second curve. [OEIS A125247, dated comments](https://oeis.org/A125247/internal) · [A077374, dated completeness claim](https://oeis.org/A077374/internal)
* Alekseyev’s A385255 gives the first three deficiency-24 terms as 124, 9664 and 151115727458150838697984. All are even, giving \(A>151115727458150838697984\) on the first curve under the published ordering. Violette’s fourth-term upper bound gives no further exclusion. The \(2.7\cdot10^{26}\) row on p. 9 of Alekseyev’s *Computing bounded solutions to linear Diophantine equations with the sum of divisors* concerns abundance **positive** 24. The general algorithm in that paper accepts both signs. [A385255, official data](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A385/A385255.seq) · [Alekseyev, §5.1 and Table 1](https://arxiv.org/pdf/2601.17832v2#page=9)
* Masao Kishore proved \(|\sigma(n)/n-2|>10^{-14}\) for odd integers with five distinct prime factors. Fewer factors are covered in the present strict range by adjoining distinct arbitrarily large primes and taking the limit. Thus these recorded heights imply \(\omega(A)\ge6\) for both curves, irrespective of weirdness. [Kishore, *Mathematics of Computation* 32 (1978), 303–309](https://doi.org/10.1090/S0025-5718-1978-0485658-X)
* Min Tang and Min Feng’s *On deficient-perfect numbers*, Theorem 1.1, assumes the deducted amount is a proper divisor of \(A\). Their Lemma 2.1 consequently makes every odd such integer a square. The even amounts 8 and 24 cannot divide odd \(A\). Pollack and Shevelev’s near-perfect numbers instead have \(\sigma(A)=2A+d\) at a proper redundant divisor \(d\). Almost-perfect numbers have \(D=1\). These primary results concern different equations. [Tang and Feng, pp. 186–187](https://doi.org/10.1017/S0004972714000082) · [Pollack and Shevelev, *On perfect and near-perfect numbers*](https://doi.org/10.1016/j.jnt.2012.06.008)

## Consequences of the Euler prime

In both cases \(v_2(\sigma(A))=1\), so multiplicativity gives \(A=\rho^{2h-1}y^2\), with \(\rho\equiv1\bmod4\) prime, \(h\) odd and \(\rho\nmid y\). Both exterior primes force \(9\mid A\) on the indicated large-input curves. Indeed the twin lower prime is \(2\bmod3\), while at gap four it is \(1\bmod3\). In the latter case \(3\mid A\), and the exponent of 3 must be even.

For each odd prime \(\ell\mid\sigma(A)\) with \(\ell\nmid D\), reduction of \(2A\equiv D\bmod\ell\) gives

\[
\left(\frac{(D/2)\rho}{\ell}\right)=1 .
\]

Put \(S=(\rho^h-1)/(\rho-1)\) and \(T=(\rho^h+1)/2\). These are odd and \(2ST=\sigma(\rho^{2h-1})\mid\sigma(A)\). At any prime of \(T\), the quadratic character of \(\rho\) equals that of \(-1\). At any prime of \(S\) it equals \(+1\), because \(h\) is odd.

**Deficiency eight.** The exterior prime \(v=(A+1)/2>5\) excludes \(5\mid\sigma(A)=2(A-4)\). Also \(3\nmid\sigma(A)\) since \(3\mid A\). Consequently \(\rho\equiv1\bmod3\), and \(\rho\not\equiv-1\bmod5\), from \(\rho+1\mid\sigma(A)\). Every odd prime of \(T\), in particular every odd prime of \((\rho+1)/2\), is \(1\bmod4\). It follows that \(\rho\equiv1\bmod8\) and

\[
\rho\bmod120\in\{1,73,97\},\qquad A\equiv1\bmod8,\qquad
u\bmod180\in\{37,73,109\}.
\]

For the last conclusion use \(9\mid A=2u+7\), so \(u\equiv1\bmod36\), then exclude residues \(0,1\bmod5\) using both exterior primes. Every prime divisor of \(\sigma(A)\) other than 2 is a quadratic residue modulo \(\rho\).

**Deficiency 24.** Here \(5\nmid A\) because \(u>5\), and \(v_3(\sigma(A))=1\). All prime factors of \(T\) other than 3 are \(1\bmod3\); all prime factors of \(S\) other than 3 are \(1\) or \(11\bmod12\). Thus either \(\rho\equiv1\bmod12\) or \(\rho\equiv5\bmod36,\ \rho\ne5\). In the second case \((\rho+1)/2\) has exactly one factor 3, and after its removal every remaining prime is \(1\bmod3\).

If \(\rho\equiv1\bmod12\), every prime \(t\mid h\) apart from 3 satisfies \(t\equiv\pm1\bmod12\). Indeed \(\Phi_t(\rho)\mid S\), and \(\Phi_t(\rho)\equiv t\bmod12\). At \(t\ne3\) this factor is 3-free. Also \(v_3(h)\le1\) by the geometric-sum valuation at \(\rho\equiv1\bmod3\).

If \(\rho\equiv5\bmod36\), every prime \(t\mid h\) satisfies **\(t\equiv1\bmod12\)**. The linear factor \(\rho+1\) has already supplied the single factor 3, and \(3\nmid h\) follows at once by lifting the exponent in \(\rho^h+1\). For \(t\mid h\), \(\Phi_{2t}(\rho)\mid T\) has residue \(t\bmod3\) and only \(1\bmod3\) prime factors. Thus \(t\equiv1\bmod3\). Also \(\Phi_t(\rho)\mid S\) is 3-free and has residue \(3t-2\bmod12\), by summing the alternating residues \(1,5\). This forces \(t\equiv1\bmod4\). In particular the Euler exponent \(2h-1\) is either one or at least 25, and it is \(1\bmod24\). Further, \(\sigma(\rho^{2h-1})/6\equiv1\bmod3\), whereas \(\sigma(A)/6=2u+1\equiv2\bmod3\). An odd number of ordinary primes \(t\equiv1\bmod3\) in \(A\) must have exponent \(4\bmod6\). Some such fourth power is compulsory.

## When the full integer would be weird

An odd \(N\) at positive excess \(E\) is semiperfect precisely when its distinct proper divisors represent \(E\), by taking complements. The cited height cutoffs put both exterior primes above 30. They can also be checked separately at the few smaller input primes.

At \(E=18\), \(5\nmid A\) and \(9\mid A\). The possible proper divisors through 18 are \(1,3,7,9,11,13,17\). The only representations of 18 are \(1+17\) and \(7+11\). A solution to the curve would therefore be weird exactly if \(17\nmid A\) and \(77\nmid A\).

At \(E=30\), any exponent of 3 above two supplies \(27+3\). The factors 5, 7, 17 or 29 supply respectively \(1+5+9+15,\ 21+9,\ 17+9+3+1,\ 29+1\). Both 11 and 19 together also supply 30. Conversely, with \(3^2\parallel A\), \(13=\sigma(3^2)\mid\sigma(A)\) and \(\gcd(A,\sigma(A))=\gcd(A,8)=1\), so \(13\nmid A\). After removing the forbidden bases the only possible small divisors are \(1,3,9,11,19,23\); the sole representation is \(11+19\). This proves the exact nonrepresentability criterion. It also gives \(A\equiv4\bmod13,\ u\equiv5\bmod13,\ v\equiv9\bmod13,\ (\rho/13)=1\).

## A rank bound of fifteen at excess 30

The constraints \(\rho\bmod120\in\{1,73,97\},\ (\rho/13)=1\), and the allowed factors of \((\rho+1)/2\) leave exactly 313 and 337 through 337. In particular \(\rho\ge313\). There must be an additional ordinary prime besides 3: the saturated index on just \(3^2,\rho\) is at most \((13/9)(313/312)<2-8/(9\cdot313)\). Every ordinary exponent is even, and 11 is the least permitted additional prime. Hence \(A\ge9\cdot313\cdot11^2=340857\), giving an elementary lower index \(2-8/340857\).

Assume \(\omega(A)\le12\). In addition to \(3^2\) and \(\rho\), there are at most ten ordinary primes. The largest possible saturated index uses \(\rho=313\) and

~~~
11, 23, 31, 37, 41, 43, 47, 53, 59, 61.
~~~

With 11 present, changing that list moves the greatest prime to at least 67, or leaves fewer than ten positions. Without 11 the best replacement is 19. Raising \(\rho\) forces it to at least 337. The three resulting index ceilings are respectively

\[
\frac{6232475925768739}{3120484663296000},\quad
\frac{107812531312924903}{56168723939328000},\quad
\frac{6109437204045013}{3055019950080000}.
\]

Each lies below the required \(2-8/340857\). At the sole remaining support, \(313\equiv5\bmod7\) is a quadratic nonresidue, so \(7\nmid\sigma(A)\) by the output character. But \(7\mid\Phi_3(11),\Phi_3(23)\), and therefore both of these ordinary exponents are at least four. Taking those exponents at four, every other ordinary exponent at two, and the Euler exponent at one already gives abundancy greater than two. More explicitly, with \(P\) the displayed list,

\[
\frac{13}{9}\frac{314}{313}
\frac{\sigma(11^4)}{11^4}\frac{\sigma(23^4)}{23^4}
\prod_{p\in P\setminus\{11,23\}}\frac{\sigma(p^2)}{p^2}>2 .
\]

This contradicts deficiency eight, proving \(\omega(A)\ge13\) and \(\omega(Auv)\ge15\). Only the weirdness-specific statements use exclusion of the small represented excesses. [Standard-library rational verification](check.py) · [Exact output](check.txt)
