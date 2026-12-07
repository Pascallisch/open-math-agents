# Exact terminal completion with distinct prime divisors of exponent successors

For the E942 equation \(104\sigma(Q)=105Q+157\), fix any finite set of exceptional bases \(S\). Each prime \(q\mid Q\) outside \(S\) must admit a choice of an odd prime \(d_q\mid v_q(Q)+1\) such that all the chosen \(d_q\) are distinct. Under **this hypothesis**, the number of possible exact solutions \(Q\le X\) is

\[
 X^{1/6}\exp\{O_S(\log X/\log\log X)\}.
\]

There is a complete finite search at every cap with the same bound on the number of cofactor/divisor candidates. The fixed set may include 317, 631 and 1171, with arbitrary admissible exponents. No fixed squarefree kernel or dominant block is needed. Alternatively, for a fixed unitary factor \(H\), take \(X\) as a cap on \(U=Q/H\), with implied constants depending on \(H\). For precision the E942 family here includes the R372 support rules (least base 317, other bases either 631 or above 942, prescribed 317 height). [R372 witness criterion](../../threehundredseventysecond/adjacent-minimum-two-targets.md) · [R375 prefix deficiency](../../threehundredseventyfifth/shadow-prime-orders.md) · [R377 dominant-block comparison](../../threehundredseventyseventh/exact-dominant-blocks.md)

## The support estimate

Let \(H\) consist of the complete prime powers of \(Q\) on \(S\), including the empty product. Write \(Q=HU\), so \((H,U)=1\). For \(U>1\) let \(P\) be its largest **prime base**, write \(P^e\Vert U\), and put \(m=U/P^e\). Then

\[
                          \operatorname{rad}(m)^6\le U.
\]

For \(t\ge0\), let \(j\) be the number of primes of \(U\) with \(\log q\ge t\). The sum of their exponents is at least the sum of the \(j\) least possible distinct odd primes, each decreased by one. In particular it is at least \(j(j+1)\), because the \(i\)th distinct odd prime is at least \(2i+1\). For \(j\ge1\), the inequality \(j(j+1)\ge6(j-1)\) amounts to \((j-2)(j-3)\ge0\) for integer \(j\). Above this threshold there are exactly \(j-1\) primes counted in \(\operatorname{rad}(m)\). When \(j=0\) both contributions vanish. Integrating in \(t\) proves the result. This argument also proves it when \(P^e<\sqrt Q\), when the largest block belongs to another base, and at odd heights. If a height is odd and its successor has an odd prime divisor \(d\), it is at least \(2d-1\). A singleton height outside \(S\) cannot satisfy the hypothesis.

More generally, if the permissible distinct orders in increasing order are \(d_1,d_2,\ldots\), one may replace \(1/6\) by
\[
 \gamma=\sup_{j\ge1}\frac{j-1}{\sum_{i=1}^j(d_i-1)}.
\]
For a finite menu, take the supremum over its available lengths. For primes starting at 5 the first successive weights are 4, 6, 10, 12. Their partial sums are at least \(10(j-1)\), and all subsequent weights exceed 10. Thus \(\gamma=1/10\). Starting at 7 they are 6, 10, 12, 16, after which all weights exceed 14, giving \(\gamma=1/14\). The sixth-root bound in the unrestricted odd-prime menu is sharp for this radical inequality: take two comparable primes going to infinity with exponents 2 and 4. These supports only test the inequality.

Merely having two different orders fails already at \(U=3^4 5^2 7^2=99225\), where the retained radical is 15 and \(15^6=11390625\). Both 5 and 7 require order 3. Conversely, two successor values both equal to 15 admit distinct assigned primes 3 and 5. An arbitrarily large number of distinct orders somewhere in a support does not establish a system of representatives for the full support. R376 can repeat one padding successor arbitrarily many times. [R376 construction](../../threehundredseventysixth/finite-screen-barrier.md)

## Recovery from actual excess

Given the actual cofactor \(T=Hm\), set \(D=105T-104\sigma(T)\). In the E942 family, \(D>0\) at each such proper prefix. Indeed the geometric identity for deleting one occurrence gives
\[
 104\sigma(Q/P)-105(Q/P)=(157-104\sigma(T))/P<0
\]
whenever \(T>1\) in the stated support. Since \(T\mid Q/P\), monotonicity of the divisor-sum ratio handles \(T\). If \(T=1\), directly \(D=1\). No gcd inversion modulo \(D\) is needed.

With \(G_e(P)=1+P+\cdots+P^{e-1}\), multiplicativity and \(P^e=(P-1)G_e(P)+1\) yield
\[
                  (105T-DP)G_e(P)=D+157.
\]
Thus \(t=105T-DP\) is a **positive** divisor of \(D+157\). For each such divisor test exact division \(P=(105T-t)/D\), primality, \((P,T)=1\), membership outside \(S\), \(P>P^+(m)\) if \(m>1\), and the support restrictions. For a surviving \(P\), the value \((D+157)/t\) determines at most one \(e\ge1\), since \(G_e(P)\) is strictly increasing. Check the power cap, the order matching, and the exact equality. This terminal identity is the affine counterpart of earlier project terminal inversion. The new input is the bound on the retained radical and its application without complete-block dominance. [Earlier arbitrary-exponent terminal identity](../../../divisor-37/repeated-terminal/README.md) · [Earlier use of a signed cofactor in an exact counting argument](../stationary-return-sources.md)

For \(Q\le X\), enumerate the \(O_S((1+\log X)^{|S|})\) choices of \(H\). The case \(U=1\) is tested immediately. Otherwise enumerate squarefree \(r\le (X/H)^{1/6}\), coprime to \(H\), and every \(m\le X/H\) with \(\operatorname{rad}(m)=r\). The prime divisors of \(m\) must lie outside \(S\), including members of \(S\) absent from \(H\). Pollack's Lemma 4.2 bounds the number of such lifts for each \(r\) by \(\exp(O(\log X/\log\log X))\). Its exact hypotheses are positive integer \(b\le x\) and \(n\le x\) with \(\operatorname{rad}(n)\mid b\). The proof replaces the prime divisors of \(b\) by the least primes, bounding the count by the number of integers smooth up to the largest prime in the largest primorial at most \(x\). The prime number theorem and the cited smooth-number estimate supply the subpower bound. Pollack–Pomerance restate the bound for \(x\ge3\) in Lemma 2.1. Theorem 1.1 of the latter paper assumes \(\sigma(n)\) odd in \(\sigma(n)\equiv a\bmod n\), so its fourth-root conclusion is not being applied to \(104\sigma(Q)=105Q+157\). [Pollack, author version, Lemma 4.2 and proof](https://www.pollack-math.net/combined3.pdf#page=8) · [Pollack–Pomerance, Theorem 1.1 and Lemma 2.1](https://math.dartmouth.edu/~carlp/pollack-pomerance-preprint.pdf#page=3)

For \(D>0\), \(D+157\le105X+157\), so the maximal-order bound for the divisor function gives the same subpower bound for the number of terminal divisors per lift. This proves the count. For a cap on \(U\) with \(H\) fixed, replace \(105X+157\) here by \(105HX+157\). Enumerating the divisors requires factoring these integers or another exact method. The count of candidates does not bound deterministic bit complexity by the same exponent. The argument does not establish finiteness without a size cap.

## Integer controls

At \(Q=2025=3^4 5^2\), \(1876\sigma(Q)=3475Q+1\). A full scan of odd integers and an independent radical/terminal-divisor enumeration through 300000 each recover precisely this input at shift 1, and neither finds a solution at shift 3. The two searches also recover precisely 151875 at parameters (49114, 91933, 1), with an odd height in its factorization \(3^5 5^4\). For these synthetic parameters each shift is smaller than the leading divisor-sum coefficient, so one-occurrence deletion places all proper prefixes below the target ratio. Seven hundred seventeen matched exponent vectors on up to four small primes pass the radical inequality, including the repeated-height control above.

An arithmetic control with the actual coefficients 104 and 105 uses \(H=317^4\cdot1171\) and the fresh prime powers
\[
1181^{18}\,1187^{16}\,1193^{12}\,1201^{10}\,1213^6\,1217^4\,1223^2.
\]
Every complete block is smaller than \(\sqrt Q\), including the two fixed ones. The preceding \(D\) is positive, and using the actual residual \(C=104\sigma(Q)-105Q\) in place of 157 recovers \(P=1223,e=2\). Here \(C\) has 221 digits, whereas the E942 criterion requires \(C=157\). [Control program](distinct-orders.py) · [Exact output](distinct-orders.out)
