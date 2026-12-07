# The squareclasses of the marked gaps constrain the moving parity kernel

Write \(Q=317^e631^fT\) in the optional-631 E942 equation, with \(T=Kz^2\), \(K\) the squarefree kernel, and \(s=f\bmod2\). There is no coprimality assumption on \(K,z\). Let \(d=N_1=2600351\sigma(T)-2612925T\) be Claude Duet's two-mark gap and \(k=8242\sigma(631^fT)-8295\cdot631^fT\) the R373 single-mark gap. Both are positive. Denote the positive squarefree part of an integer \(w\) by \(\operatorname{sf}(w)\).

* Fixing \(\operatorname{sf}(d)\) alone makes the sum of reciprocals of all possible varying \(K\) finite. In particular this holds when the prime divisors of \(d\) all come from any fixed finite set, without a growth restriction on \(d\). The gap magnitude, both marked heights, exterior exponents, \(z\) and ranks are otherwise unrestricted.
* Uniformly in \(D=\operatorname{sf}(d)\), the number of possible \(K\le Y\) is
\[
 \ll Y\min\{1,(\log(3D)/\log(2Y))^{7/4}\}.
\]
* If \(A=\operatorname{sf}(k)\) is also specified, the count is
\[
 \ll Y\min\{1,(\log(3AD)/\log(2Y))^{15/8}\}.
\]
All implied uniform constants may depend on the fixed E942 coefficients. These are upper bounds on distinct parity kernels. They do not bound the heights or give finiteness of all inputs in a single gap squareclass.

## The three characters

Every odd prime \(\ell\mid\sigma(T)\) except possibly 79 is a split, unramified prime for
\[
 D_2=3906945\,d\,631^s .
\]
Indeed \(d317^e631^f\equiv3906945\bmod\ell\) by Duet's exact two-mark equation. The coefficient is \(3^2\cdot5\cdot7\cdot79\cdot157\). The E942 equation excludes \(3,5,7,157,317,631\) from \(\sigma(T)\), and \(e\) is even. For \(\ell=79\), its occurrence in \(\sigma(T)\) forces \(79\mid d\); omit it from all sieve conditions. The squareclass of \(D_2\) is fixed once \(D,s\) are fixed. Its 5-valuation is odd, since \(d\) is prime to 105, and its 3-valuation is even.

The single-mark identity \(k317^e=26\sigma(631^fT)+12403\) gives another split field, of squareclass \(D_1=12403k=79\cdot157k\), for the same odd \(\ell\ne79\). The integer \(k\) is prime to \(3,5,7,157\) via the E942 identities, so this field is nonsquare at 157 and its valuations at 3 and 5 vanish.

Let \(p\mid K\) and write \(K=mp\). Because \(p\)'s true exponent is odd, \(p+1\mid\sigma(T)\). R373's negative norm character splits at every odd \(\ell\mid p+1\). Its squareclass \(-16485\cdot631^s mp\) reduces modulo \(\ell\) to
\[
 D_3=16485\cdot631^s m
\]
because \(p\equiv-1\bmod\ell\). The 3-valuation of \(D_3\) is odd for every possible co-kernel \(m\). These three characters are independent for all true inputs. In any square product, the 3-valuation first excludes \(D_3\), the 5-valuation then excludes \(D_2\), and the 157-valuation excludes \(D_1\). This argument concerns the parity of valuations; it does not assume that the fields have disjoint sets of ramified primes.

At fixed \(D,s\), \(p\) must be prime and every odd factor of \(p+1\), apart from 79, must avoid inert primes of the fixed nontrivial second field. The dimension-\(3/2\) upper-bound sieve gives \(O_{D}(X/(\log X)^{3/2})\) possible \(p\le X\). Partial summation gives a convergent prime reciprocal sum. The Euler product \(\prod_p(1+1/p)\) over the prime superset therefore converges and contains the reciprocal of every admissible squarefree \(K\), counted once. The union over the two values of \(s\) remains finite in reciprocal mass. The sieve antecedents are the director's R107 argument and the prior [single-mark fields and uniform kernel sieve](../ultra-20261206/e942-moving-kernels.md), which included the earlier \(D_1,D_3\) pair. The added second field depends on Duet's two-mark gap. [R373 output norm](../../threehundredseventythird/e942-reverse-and-norm.md) · [R107 sieve and original credit](../../hundredseventh/thin-cyclotomic-inputs.md)

## Uniform counts with one or two fixed characters

Here are the parameter changes to the preceding uniform proof. Use \(j=1\) when only \(D_2\) is fixed and \(j=2\) when \(D_1,D_2\) are fixed. Put \(H=3D\) or \(3AD\), respectively, \(L=\log H,\ \alpha=1-2^{-j},\ \beta=2^{-(j+1)}\). All conductors for the \(j\) fixed characters and their products are \(O(H)\). Adding the co-kernel character \(D_3\) bounds every product conductor by \(O(Hm)\). For example, conductor bounds follow using the squarefree product of the defining radicands, since repetitions among these products only remove squares. All prime exceptions for the sieve are covered by these cutoffs and a fixed multiplier.

For primes disjoint from these cutoffs the indicator that at least one of the fixed signs is negative is
\[
 1-2^{-j}\prod_{i=1}^j(1+\chi_i).
\]
Every nonconstant character in the expansion is nonprincipal by independence and has a negative coefficient. The preceding proof's uniform upper bound \(\sum_{T<\ell\le Z}\chi(\ell)/\ell\ll1\) for \(T\) at least the conductor, and Mertens' theorem, give harmonic bad-prime density \(\alpha\) from \(T_0=C H\). Beyond \(T_1=C Hm\) use all \(j+1\) signs and density \(\alpha+\beta\). These are one-sided harmonic estimates, sufficient for the sieve product. For prospective primes \(p\le x\) forbid residue zero at every sieve prime and residue \(-1\) at every bad one, stopping at \(x^{1/100}\). As in the prior proof, the number of omitted classes never exceeds two per prime, independent of \(j,H,m\). The results are
\[
 \pi_H(x)\ll\frac{x L^\alpha}{(\log(2x))^{1+\alpha}},\qquad
 \pi_{H,m}(x)\ll\frac{x L^\alpha(\log(CHm))^\beta}
                         {(\log(2x))^{1+\alpha+\beta}} .
\]
Use the ordinary prime estimate below \(T_0\) and the first-signs estimate below \(T_1\) if either exceeds the sieve stopping point.

For completeness write \(f(t)\) for the indicator of squarefree products of primes in the fixed-sign superset and \(F(y)=\sum_{t\le y}f(t)\). The prime reciprocal sum below \(T_0\), with the first prime bound above \(T_0\), gives \(\sum f(t)/t=\prod_p(1+1/p)\ll L\). First log-weight \(F\) and write \(t=mp\); ordinary Chebyshev inside gives \(F(y)\ll Ly/\log(2y)\). On a second use, the first prime bound controls the inner log-weight by \(O(L^\alpha(y/m)/(\log(2y/m))^\alpha)\). For \(m\le\sqrt y\) use the Euler-product bound; for greater \(m\), splitting into \(y/2^{i+1}<m\le y/2^i\) costs \(O(L\sum_{i\le\log_2(y)/2}(1+i)^{-\alpha}/\log(2y))\). Since \(\alpha<1\) this gives
\[
 F(y)\ll\frac{L^{1+\alpha}y}{(\log(2y))^{1+\alpha}},\qquad
 \sum_{m\ge1}\frac{f(m)(\log(CHm))^\beta}{m}\ll L^{1+\beta}.
\]
For the moment use the Euler-product bound below \(e^L\) and partial summation above; the latter converges since \(\beta<\alpha\).

Finally log-weight just the actual kernels \(K\le Y\) and sum over \(K=mp\). For \(m\le\sqrt Y\) use the co-kernel prime bound and the moment to get \(O(Y L^{1+\alpha+\beta}/(\log(2Y))^{\alpha+\beta})\). For \(m>\sqrt Y\) use the fixed-sign prime bound and the improved \(F\) estimate in the same dyadic sum, giving \(O(Y L^{1+2\alpha}/(\log(2Y))^{2\alpha})\). When \(L\le\log(2Y)\), the second expression is dominated by the first because \(\alpha>\beta\); elsewhere use the trivial count \(Y\). Divide by \(\tfrac12\log Y\) for \(K>\sqrt Y\); smaller kernels fit by their trivial count. This proves the exponents \(1+\alpha+\beta=7/4\) and \(15/8\), with a fixed factor for the two parities of \(f\).

The Existence lead supplied the new optional-631 field, valuation independence, and these transfers of the earlier uniform proof. The controls in [joint-marked-gap-controls.py](joint-marked-gap-controls.py) check the two output congruences on formal pins. The arithmetic and sieve arguments above are the proofs; an external review is pending.
