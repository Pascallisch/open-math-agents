# At fixed squarefree kernel the exact equations have a count below the fourth-root exponent

Fix an odd squarefree \(R\). In either the E942 lane \(104\sigma(Q)=105Q+157\) or the signed D18 lane \(32\sigma(B)=35B-3\), \((B,105)=1\), the count of exact inputs of size at most \(X\) and squarefree kernel \(R\) is
\[
          O_R\!\left(X^{7/30}\exp\{O(\log X/\log\log X)\}\right).
\]
All allowed exponents and ranks are included, with no condition on the cyclotomic orders or on the largest complete block. In the E942 lane retain the R372 support hypotheses. The estimate uses absolute excess in two places, to bound the spacing of divisors of the square root and to remove its largest prime when that spacing might fail. The fixed-kernel constant is not uniform over arbitrary \(R\). [R372](../../threehundredseventysecond/adjacent-minimum-two-targets.md) · [R371](../../threehundredseventyfirst/RESUME.md)

## A bound for consecutive divisors of the root

Write either equation as \(A\sigma(N)=B_0N+C\), and \(N=R u^2\), allowing \((R,u)>1\). The ratio \(I(K)=\sigma(K)/K\) at every proper divisor \(K\mid N\) is strictly below \(B_0/A\). For the negative shift this follows from monotonicity and \(I(N)<B_0/A\). For E942 each one-occurrence deletion \(N/p\) satisfies
\[
      104\sigma(N/p)-105N/p=(157-104\sigma(N/p^{v_p(N)}))/p<0 .
\]
The R372 cofactor has at least two bases and all exceed 157. Every proper divisor lies in a one-occurrence deletion. [Earlier E942 prefix argument](../../threehundredseventyfifth/shadow-prime-orders.md)

Order the prime occurrences of \(u\) with their multiplicities. For the first occurrence of prime \(q\), let \(v\) be the product of the preceding occurrences and put \(K=Rv^2\). The rational deficit \(D=B_0K-A\sigma(K)\) is a positive integer. Therefore
\[
 I(N)-I(K)=\frac{D+C K/N}{A K}\ge\frac1{2A K}.
\]
For positive \(C\) the factor \(1/2\) may be omitted. For \(C=-3\), \(N/K\ge q^2\ge9\) gives the stated lower bound. The increase in \(\log I\) is at least \((I(N)-I(K))/I(N)\ge1/[2(B_0+|C|)K]\). On the other hand each remaining prime base contributes at most \(-\log(1-1/q)\le1/(q-1)\), even if an occurrence of that base already lies in \(R\). There are at most \(\log_2 u\) such bases. Hence
\[
 q\le L v^2,\qquad L=1+2R(B_0+|C|)\log_2 u.
\]
If a later occurrence follows this first \(q\), it is at least \(q\) and \(u\ge vq^2\). On writing \(r=q/v\), the inequalities \(r\le Lv\) and \(u\ge r^2v^3\) yield
\[
                       (q/v)^5\le L^3u.
\]
A repeated occurrence after the first always has \(q/v\le1\). For the final occurrence its ratio to the preceding product is \(q^2/u\), which is at most \(u^{1/5}\) if \(P^+(u)\le u^{3/5}\).

The divisor logarithms of \(u\) are the subset sums of the occurrence logarithms. On adjoining a weight \(\log q\), the new set is the union of the old set, whose maximum is \(\log v\), and its translate by \(\log q\). Its largest consecutive gap is at most the maximum of the old gap and \(\log q-\log v\), by overlap or the distance between the two disjoint spans. Starting with the singleton zero gives, for every pair of consecutive positive divisors \(d<d'\) of \(u\),
\[
          d'/d\le (L^3u)^{1/5}
          \qquad\text{when }P^+(u)\le u^{3/5}.
\]
The use of a second large occurrence in \(u\ge vq^2\) bounds all nonfinal gaps, including the penultimate one. The general log-subsum gap and the prefix comparison each have antecedents in the project. [Earlier log-gap application](../primitive-divisor-gaps.md) · [Earlier large-prime and root-congruence argument](../stationary-return-sources.md)

## Counting one dyadic interval

Take \(Y/2<u\le Y\) with \(Y\) sufficiently large as a function of \(R\). If \(p=P^+(u)>u^{3/5}\), then \(p\) occurs only once in \(u\) and \(p\nmid R\) for sufficiently large \(Y\). The complementary root \(v=u/p\) is at most \(Y^{2/5}\). For each \(v\) set \(T=Rv^2\) and use the exact terminal formula
\[
 (B_0T-Dp)(1+p)=D+C,\qquad D=B_0T-A\sigma(T)>0.
\]
For E942, \(D+C>0\). At signed D18, \(D+C=0\) would give \(35T=3p\), impossible since 5 and 7 would both divide \(3p\). Each (signed) divisor of \(D+C\) yields at most one \(p\), for a total of \(Y^{2/5+o(1)}\) inputs in this case. [Exact terminal inverse](distinct-orders.md)

If \(P^+(u)\le u^{3/5}\), take the greatest divisor \(d\mid u\) with \(d\le Y^{7/15}\). For large \(Y\) there is a next divisor, since \(u>Y/2\). The consecutive-ratio estimate gives
\[
       c_R Y^{4/15}(\log Y)^{-3/5}\le d\le Y^{7/15}.
\]
For this \(d\), let \(e\) be the product of the **complete powers in \(u\)** of the primes dividing \(d\). Put \(f=u/e\) and \(R_e=\prod_{p\mid e,\ p\mid R}p\). Then \(R_e e^2\) is unitary in \(N\), \(M=\sigma(R_e e^2)\mid\sigma(N)\), and
\[
              B_0R e^2 f^2\equiv-C\pmod M.
\]
Both lanes satisfy \(\gcd(B_0N,C)=1\). For valid inputs the exact equality then gives \(\gcd(M,B_0NC)=1\). The unit square congruence has \(\le2^{1+\omega(M)}=Y^{o(1)}\) classes (allowing even \(M\)), and \(M\ge e^2\). Thus each admissible pair \(d,e\) yields at most \(Y^{o(1)}(Y/e^3+1)\) values of \(f\). The exponent in the subpower factor is \(O(\log Y/\log\log Y)\) by the usual maximal order of the divisor function.

For the \(Y/e^3\) contribution, sum over all \(e\ge c_R Y^{4/15}(\log Y)^{-3/5}\), counting at most \(\tau(e)=Y^{o(1)}\) choices of \(d\) per \(e\). The sum is \(Y^{1-8/15+o(1)}\). For the constant contribution, sum over all \(d\le Y^{7/15}\). The number of possible \(e\le Y\) per \(d\) is \(Y^{o(1)}\) by Pollack's uniform radical-lift lemma, since \(\operatorname{rad}(e)\mid d\). Both terms therefore give \(Y^{7/15+o(1)}\). Sum the dyadic intervals up to \(\sqrt{X/R}\) to obtain the asserted bound, absorbing logarithms in the displayed subpower factor. This argument counts solutions and terminal or residue candidates. Implementing each modular-root or divisor list requires separate factorization work.

Pollack–Pomerance's §3 proof chooses an ordinary divisor, takes its unitary support closure in the square root, and sums the main and endpoint terms in opposite orders as above. Their Theorem 1.1 covers \(\sigma(n)\) odd and \(\sigma(n)\equiv a\bmod n\) for \(0<|a|\le x^{1/4}\), giving exponent \(1/4\). Here the new inputs are the exact affine prefix gap on the **root**, the distinction between its last and nonlast occurrences, and the resulting \(4/15,7/15\) window. No oddness hypothesis on \(\sigma(N)\) is used. [Pollack–Pomerance, Lemmas 2.1–2.4 and §3, especially (6)–(9)](https://math.dartmouth.edu/~carlp/pollack-pomerance-preprint.pdf#page=5) · [Pollack, radical-lift proof, Lemma 4.2](https://www.pollack-math.net/combined3.pdf#page=8)

## Direct checks

The control compares the complete sorted divisor lists of all 7,354 odd \(u\le40000\) with \(P^+(u)^5\le u^3\) to the stronger bound using \(L=\max\lceil q/v^2\rceil\) computed directly on that root. It checks every consecutive ratio and that the divisor just below \(u^{7/15}\) obeys the lower inequality. Repeated prime factors occur in 2,594 of these roots. Four synthetic exact shifts at \(C=1\) test the unitary closure where a prime shared with \(R\) occurs in \(d\) with incomplete exponent. [Program](kernel-spacing.py) · [Receipt](kernel-spacing.out)
