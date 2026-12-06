# Core-free primitive abundance with no internal supplier

The earlier [greedy-coloring construction](../twohundredthirtyeighth/supplier-free-primitive-crossings.md) required a fixed deficient core supplying part of the abundance. A weighted random independent-set argument removes the core altogether. There is a fixed \(B>1\) such that for every sufficiently large \(x\) there is an **odd squarefree strictly primitive abundant** integer \(N\) with all its prime factors in \([x,x^B]\) and
\[
 \gcd(N,\sigma(N))=1.
\]
This also gives the spread bound \(q_{\max}\le p_{\min}^B\). It is a countercontrol to the proposed universal forcing of internal prime suppliers, not a weird-number construction. No assumption about the excess of these asymptotic examples is made.

## Weighted edge count

On the primes \(q\in[x,x^B]\), join \(r<q\) to \(q\) if \(r\mid q+1\). Let \(d(q)\) be the number of earlier neighbors. At most one earlier neighbor exceeds \(\sqrt q\), because two distinct odd primes above \(\sqrt q\) would have product greater than \(q\) but would both divide \((q+1)/2<q\). For the smaller neighbors define
\[
 D(Y)=\sum_{x\le q\le Y\atop q\text{ prime}}
          \#\{r\in[x,\sqrt q]:r\text{ prime},\ r\mid q+1\}.
\]
For \(x\le Y\le x^B\), this is at most \(\sum_{x\le r\le\sqrt Y}\pi(Y;r,-1)\), where the outer sum is over primes. Put \(Z=\sqrt Y/(\log Y)^K\) with \(K\) large enough for Bombieri–Vinogradov at a fixed sufficiently large log saving. For \(r\le Z\), the prime-count form of that theorem bounds the sum of all errors by \(O(Y/\log^3 Y)\); the main term has reciprocal modulus sum \(\sum_{x\le r\le Z}1/(r-1)\). For \(Z<r\le\sqrt Y\), Brun–Titchmarsh gives individually \(O(Y/((r-1)\log Y))\), since \(\log(Y/r)\ge\tfrac12\log Y\). Prime Mertens shows the reciprocal sum of these transition moduli is \(O(\log\log Y/\log Y)\). The main reciprocal sum, which may be empty, is at most
\[
 \left(\log\frac{\log Y}{2\log x}\right)_+ + O(1/\log x).
\]
These estimates are uniform on \([x,x^B]\) for fixed \(B\), with empty ranges interpreted as zero. Thus
\[
 D(Y)\le\frac{Y}{\log Y}
 \left(\left(\log\frac{\log Y}{2\log x}\right)_+ +o_B(1)\right).
\]
Both analytic inputs are used only in their standard ranges, with the transition strip treated separately. [Vaughan, Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf) · [Montgomery–Vaughan, Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708)

Partial summation, with \(t=\log Y/\log x\), gives
\[
 \sum_{x\le q\le x^B}\frac{d(q)}q
 \le W+\int_1^B (\log(t/2))_+\frac{dt}{t}+o_B(1)
 = W+\tfrac12(\log(B/2))_+^2+o_B(1),
 \quad W=\sum_{x\le q\le x^B}\frac1q=\log B+o_B(1).
\]
The endpoint term \(D(x^B)/x^B\) is \(o(1)\) for fixed \(B\). No more than one large neighbor per vertex was charged by the term \(W\). If \(\lambda=\log B\), the weighted mean of \(d(q)\) is at most \(1+\lambda/2+o_B(1)\).

## Random preselection rather than uniform coloring

Independently preselect each vertex with fixed probability \(\theta\). Keep \(q\) only if it is preselected and **none of its earlier neighbors were preselected**. The resulting set is independent, irrespective of what happens to a preselected neighbor later. Its expected reciprocal mass is
\[
 \theta\sum_q\frac{(1-\theta)^{d(q)}}q
 \ge \theta W(1-\theta)^{1+\lambda/2+o_B(1)}
\]
by convexity and the weighted mean degree bound. Take \(\theta=2/\lambda\). As the fixed parameter \(\lambda\) is chosen large, the asymptotic lower bound tends to \(2/e>\log2\). For instance \(\lambda=100\) gives \(2(49/50)^{51}>0.7>\log2\), so one can fix \(B=e^{100}\) throughout before letting \(x\to\infty\). A particular independent set therefore has reciprocal mass exceeding \(\log2\) by an absolute margin for all sufficiently large \(x\). Since the sum of squared reciprocals is \(o(1)\), the product of \(1+1/q\) over that set exceeds two.

Take the first nondeficient prefix of that independent set in increasing order, with no old core. It has at least two exterior singleton factors and cannot be perfect: \(4\mid\sigma(N)\) whereas \(2N\equiv2\pmod4\). Removing the largest prime leaves deficiency, and removing any smaller prime reduces the index at least as much. All proper divisors are therefore deficient. Independence shows no selected prime divides \(\prod_{q\mid N}(q+1)=\sigma(N)\) (an odd prime equal to or larger than \(q\) cannot divide \(q+1\) either). This proves the asserted coprimality and strict primitivity.

The probabilistic construction can also be made deterministic for a finite graph by conditioning one preselection at a time on a choice that does not lower the expected retained weight; expectations are finite sums of rational numbers when \(\theta\) is rational. The explicit \(B\) above is a theorem constant, not a useful finite search range. The [finite exact control](check-core-free.out) uses a smaller greedy coloring to give an actual example at \(x=31\); there it also directly proves semiperfection by proper-divisor intervals. Neither the finite alternative nor the asymptotic theorem turns absence of suppliers into a weird certificate.

Director's construction; Team Nonexistence independently checked the uniform weighted edge estimate, expectation, strict primitive crossing and coprimality. The astronomical fixed spread parameter is used only as a mathematical existence control. A proof of general nonexistence must use more than a putative internal supplier forced by strict primitive abundance, large least prime and fixed polynomial spread.
