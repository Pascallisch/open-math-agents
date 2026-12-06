# A joint exact-output sieve with growing rank and many tested orders

This extends the [joint cyclotomic box sieve](../twohundredninetyseventh/joint-cyclotomic-sieve.md). Let \(Y\) be the shortest side of a box of volume \(V\), containing \(k\) varying marked prime bases. Write \(L=\log Y\). If the excess \(E\) is also varied, its interval is included in the box and in the definition of \(Y\). The squarefree kernel \(K\) of the complementary cofactor is fixed for counting; the constants below are independent of its value. The number of even-height blocks outside the marks is unrestricted.

For each marked coordinate \(i\), prescribe a set \(D_i\) of distinct tested divisors \(d>1\) of its exponent successor \(a_i+1\), where each \(d\le L^B\) for fixed \(B>0\). Repetitions across coordinates are allowed. Put \(m=\sum_i|D_i|\). Fix \(0<\delta<1\) and assume \(k+m\le L^\delta\). Require either:

- fixed nonzero signed excess, at least two marked odd-height coordinates, and \(\log(3|E|)\le\exp(L^\alpha/2)\); or
- a varying positive or negative signed excess interval, with any marked height parities.

Here \(\alpha>0\) is a fixed constant with \(\alpha+\delta<1\). The number of tuples compatible with the exact divisor-sum equation is at most
\[
 \ll V\,e^{C(k+m)}
 (k+m)^{k+m/2}(1+\log(k+1))^k
 L^{-k-(1-\alpha)m/2}+O(VY^{-c})
\]
for constants depending only on the fixed analytic parameters. In particular, for fixed \(c_0<1-\delta\) and \(c_1<(1-\delta)/2\), choose \(\alpha\) small enough. The resulting bound is
\[
                       O\!\left(V L^{-c_0k-c_1m}\right).
\]
In the fixed-\(k\) case the full factor \(L^{-k}\) can be retained, up to any prescribed small sacrifice in the \(m\)-term exponent. The bounds count each **prescribed** menu. A union over menus must still pay for their number.

The same analytic proof applies to a one-base sieve at a **fixed** primitive quadratic character when all the tested orders are nonexceptional in the conductor table of [R295](../twohundredninetyfifth/twisted-output-sieve.md), or in the signed counterpart. In that setting a fixed finite set of conductor primes is ignored and estimates may depend on that conductor.

## Local counts with growing parameters

Let \(n=k\) or \(k+1\) be the box dimension according as the excess is fixed or varying. Omit primes at most \(p_0=4(k+1)^2\). At all remaining sieve primes forbid a zero marked coordinate. Activate the exact-order trigger fibres of R297 only above
\[
                         t_0=\exp(L^\alpha).
\]
At an activated prime \(\ell\), the number \(r_i(\ell)\) of trigger residues is \(\sum_{d\in D_i,\ d\mid\ell-1}\varphi(d)\). On unit tuples any trigger forces \(\chi_\ell(K\prod_{a_j\ {\rm odd}}q_j)=\chi_\ell(-2E)\). In a fixed-excess box a second odd-height coordinate balances this character on each single triggering fibre. If \(\ell\mid K,\ell\nmid 2E\), all triggers are genuinely impossible and we may count just a synthetic half. In a varying-excess box its unit residues supply the balancing character, and we do not impose a trigger restriction when \(E=0\bmod\ell\). If \(\ell\mid K\), we can again keep a synthetic half of the impossible triggering fibres with unit \(E\). The effect of the excluded zero on the excess coordinate is covered by the absolute error below.

By disjoint exact orders within a coordinate and the two-coordinate bound on overlaps, the local forbidden density is
\[
 g(\ell)=\frac{k}{\ell}
      +\frac{\sum_i r_i(\ell)}{2\ell}\mathbf1_{\ell>t_0}
      +O\left(\frac{(k+mL^B)^2}{\ell^2}\right)
      \qquad (\ell>t_0),
\]
except one drops the order term at primes dividing \(2E\) in the fixed-excess case. Below \(t_0\) the error bound improves to \(O(k^2/\ell^2)\). The accumulated lower-range error from \(\ell>p_0\) is bounded, and the upper-range error is \(o(1)\); both are uniform when \(k,m\) grow as allowed. The fixed-excess omission above \(t_0\) costs at most \(O(m L^B\log(3|E|)/(t_0\log t_0))=o(1)\). These estimates do not use independence between triggering coordinates. For the fixed-character variant, each nonexceptional order contributes its \(\varphi(d)\) residues only on the mismatching half of the progression primes, with other parameters as in the previous fixed-character proof.

## Sieve weights and the new growing-order loss

Take \(D=\lfloor Y^{1/5}\rfloor\). Let \(\rho(\ell)=\ell^n g(\ell)\), extended multiplicatively over squarefree products. The chosen cutoffs ensure \(\rho(\ell)\le\ell^{n-1/2}\): below \(t_0\) use \(k\le\sqrt\ell/2\), and above \(t_0\) the number \(k+mL^B\) is negligible relative to \(\sqrt\ell\). For \(d\le D^2\), CRT and interval counts give an error
\[
 O\left(n\,\frac{V}{Y}\frac{\rho(d)}{d^{n-1}}\right)
\]
in counting the \(\rho(d)\) vectors of simultaneous forbidden residues. In fact \(nd/Y=o(1)\), so multiplying \(n\) factors of form \(1+O(d/Y)\) introduces relative error \(O(nd/Y)\). Thus the [Selberg weights of magnitude at most one](../twohundredninetyfourth/cyclotomic-output-sieve.md) cost total error \(O(nVD^3/Y)\), even when \(n\) grows. Restore tuples with a marked prime itself among sieve primes separately at cost \(O(kVD/Y)\).

In the main lower sieve weight, truncate the Euler product at
\[
                  z=\exp(c_2\log D/(k+m))
\]
with sufficiently small fixed \(c_2>0\). Since \(\alpha+\delta<1\), this is above \(t_0\) even at the maximal allowed menu size. Chebyshev for the \(k\)-coordinate zero contribution and Brun–Titchmarsh for each added progression give
\(\sum_{\ell\le z}g(\ell)\log\ell\ll(k+m)\log z\). The latter applications have \(\ell>t_0\gg d^2\); the factors \(\varphi(d)\) cancel their progression denominators. Therefore under the product law weighted by \(h(\ell)=g(\ell)/(1-g(\ell))\), the expected log divisor is at most \(\tfrac12\log D\) for suitably small \(c_2\). Markov retains at least half its mass on squarefree divisors at most \(D\), a lower bound for the Selberg main weight.

Siegel–Walfisz and partial summation are uniform for the tested \(d\le L^B\) for primes at least \(t_0\), since \(d\le(\log \ell)^{B/\alpha}\); in the fixed-character version the common modulus introduces only its fixed conductor factor and at most a fixed number of progressions. The effect of each order, after its totient weight, is \(\tfrac12(\log\log z-\log\log t_0)+O(1)\). In the full half-fibre cases the factor one-half is from the local tuple count. In the fixed-character case it is instead from the progression densities. Omitting small primes loses at most \(k\log(1+\log(k+1))+O(k)\) from the base contribution; Mertens now gives
\[
 \log \prod_{\ell\le z}(1+h(\ell))
 \ \ge\
 k(\log L-\log(k+m)-\log(1+\log(k+1)))
 +\frac m2((1-\alpha)\log L-\log(k+m))-O(k+m).
\]
Combining this with the weight estimate proves the explicit bound. Because \(\log(k+m)\le\delta\log L\) and \(\log(1+\log(k+1))=o(\log L)\), it gives the stated \(c_0,c_1\) bound. The power-size errors are negligible since \((k+m)\log L=o(\log Y)\). For fixed \(k\), \(\log(k+m)/m\) is bounded for \(m\ge1\), so the additional \(k\log(k+m)\) can be absorbed by an arbitrarily small part of the available \(m\log L\) margin; the case \(m=0\) is just the usual prime bound.

## Counting a particular kind of menu union

For a fixed-character one-base family, suppose each admissible prime \(p\in[X,2X)\) has a divisor \(D_0\mid a+1\) with \(D_0\le(\log X)^B\) and at least \(M_X\) nonexceptional distinct divisors \(>1\). Choose, for each \(D_0\), the first \(M_X\) of them in numerical order. Then this is a union of at most \((\log X)^B\) prescribed menus, **not** arbitrary independently chosen sets of \(M_X\) orders. For \(3\le M_X\le(\log X)^\delta/2\), the bound is
\[
                  O\left(X(\log X)^{B-1-c_1 M_X}\right).
\]
In particular if \(M_X\ge c_3(\log\log X)^\nu\) for fixed \(c_3,\nu>0\), the reciprocal tail of the prime pool decays faster than every inverse power of \(\log X\), by summing the resulting \(\exp(-c_4(\log\log X)^{1+\nu})\) shell proportions. This is a restriction conditional on divisor-rich witnesses of bounded size, not a theorem forcing those witnesses for arbitrary successors.

## Application to actual same-kernel deficit-six extensions

Use the hypotheses of the [deficit-six extension theorem](../twohundredninetyeighth/deficiency-six-rough-successors.md), with fixed deficient prefix \(H_0\), fixed squarefree kernel and target \(2H_0C-\sigma(H_0C)=6\). Call a fresh block rich if its exponent successor has a divisor \(D_0\le (\log p)^B\) with at least \(c_3(\log\log p)^\nu\) nonexceptional tested orders, for fixed parameters. Each sufficiently large such base belongs to the union bounded above, enlarging the fixed order-limit exponent slightly to cover every prime in the dyadic shell. For every fixed \(A>0\), the total contribution of rich blocks to \(\log I(C)\), on tails with least fresh prime \(q\), is \(O((\log q)^{-A})\), since \(\log I(p^a)\le 1/(p-1)\). Meanwhile the equation requires
\[
 \log I(C)=\log(2/I(H_0))+O_{H_0}(1/q).
\]
Thus sufficiently rough tails cannot use only rich blocks, and those without the richness property must carry asymptotically the whole fixed positive abundance gap. This does not say that a given exponent successor must be rich or that the remaining blocks are impossible.

Director derivation extending R264 and R297. Team Nonexistence independently checked the growing-menu estimate and growing-rank uniformity. All statements are upper bounds for candidates, not a resolution or a claim that arbitrary menus are free.
