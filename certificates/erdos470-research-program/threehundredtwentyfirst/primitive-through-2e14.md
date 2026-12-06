# Strict primitivity through excess \(2\cdot 10^{14}\)

**Theorem.** If an odd weird number \(N\) has excess \(E=\sigma(N)-2N\le B=2\cdot10^{14}\), all its proper divisors are deficient. No bound on \(N\), the rank, or the exponents is assumed. This extends the [earlier cutoff \(141421400237333\)](../thirtyninth/height.md). It does not exclude any strictly primitive input, and relies on the stated published search of a smaller predecessor.

## Exact deletion and the height target

If a proper divisor of \(N\) is nondeficient, there is a nondeficient immediate divisor \(M=N/p\) by monotonicity of the abundancy index. Every semiperfect divisor makes \(N\) semiperfect by scaling, including a perfect divisor. Thus \(M\) is itself abundant and weird. Write \(M=Ap^a\), \(p\nmid A\), \(Q=p^a\), \(s=\sigma(A)\), \(k=\sigma(M)-2M\). Then \(k\ge2\), since the divisor 1 represents excess 1. The deletion identity and the geometric sum yield
\[
E=pk+s,\qquad \ell Q=E-k,\qquad
\ell=ps-2A(p-1)>0,\qquad s=\ell Q-(p-1)k .
\]
These identities are classical. See [Pomerance, Theorem 5, equation (2)](https://math.dartmouth.edu/~carlp/PDF/paper7.pdf#page=4) and the [priority audit](../literature/fixed-excess-nonprimitive-priority.md). Our new part is to force \(M<10^{28}\) at the enlarged \(B\). The other inequality \(k<E/3<10^{14}\) is automatic, so the two **strict** search hypotheses of Fang's Theorem 1.2 apply to \(M\). [Fang, Theorem 1.2](https://arxiv.org/pdf/2207.12906#page=2)

For \(\ell\ge3\), the proof is immediate:
\[
M=QA<\frac{p(E-k)s}{2\ell(p-1)}
       <\frac{3E^2}{4\ell}\le \frac{E^2}{4}\le10^{28}.
\]

## Saturation numerator one

If \(\ell=1\), then \(s\) is odd, hence \(A=x^2\) for odd \(x\), and \(2x^2\equiv1\bmod p\). Because 2 is a square modulo \(p\), \(p\equiv1,7\bmod8\) and \(p\ge7\). Also
\[
x^2<\frac{ps}{2(p-1)}\le\frac{7B}{12},\qquad
p=\frac{2x^2-1}{2x^2-\sigma(x^2)} .
\]
Thus \(x\le10801234\). The denominator must be positive. The [C++ replay](square-core.cpp) factors each of the 5,400,617 odd roots by a smallest-factor sieve, computes its exact square divisor sum and tests the quotient. None gives even an integral fresh base \(\ge7\) in the necessary prime classes when \(s\le B\). [Output](square-core.out)

The [independent inverse replay](check-inverse.py) instead tries actual fresh prime bases and heights. Exponents zero and one are impossible since \(Q=s+(p-1)k>p\). For each \(Q\le B-2\) with \(a\ge2\), put \(G=(pQ-1)/(p-1)\). An ancestor of height at least \(10^{28}\) needs
\[
\left\lceil\sqrt{10^{28}/Q}\right\rceil\le x
\le\left\lfloor\sqrt{(G-pk_{\min})/2}\right\rfloor,
\qquad k=(G-2x^2)/p .
\]
Use \(k_{\min}=3\) if \(Q\) is square (then \(M\) is square and \(k\) odd), otherwise 2. Test the two square roots modulo \(p\), exact height and excess limits, and a separately factored divisor sum. It visited 462,544 prime-height pairs, 68,870 nonempty square windows and 51,937 literal numerator tests. No tall \(\ell=1\) ancestor survives. [Output](inverse.out)

## Saturation numerator two

Here \(s=2Q-(p-1)k\) is positive and even. If \(a=0\) it is nonpositive. If \(a=1\) it is at most 2, but no odd \(A\) has divisor sum exactly 2. Also
\[
Q\le10^{14}-1,\qquad M<\frac{pQ^2}{p-1}.
\]
When \(a=2\), \(p<10^7\) and \(p^5/(p-1)<(p+1)^4\le10^{28}\), by the binomial inequality. For \(a\ge3\) we need only primes \(p\le46415\). Two exact sieves independently check all 5,498 prime powers in this range and find a unique possible tall pair \((p,a)=(5,20)\), \(Q=95367431640625\).

At \(p=5\) the remaining equation is \(5\sigma(A)=8A+2\) with \(A<5B/8\) and \(5\nmid A\). It implies \(v_2(\sigma(A))=1\). By multiplicativity there is exactly one odd exponent in \(A\). Writing \(A=r^b x^2\) with \(r\nmid x\), the condition on its geometric sum mod 4 forces \(r\equiv b\equiv1\bmod4\). In particular \(r\ge13\) since it is not 5. The height cap leaves \(b=1,5,9\), since \(13^{13}>5B/8\).

For \(b=1\), given odd \(x\le3100868\) with \(5\nmid x\), the prime is uniquely forced by
\[
r=\frac{5\sigma(x^2)-2}{8x^2-5\sigma(x^2)}.
\]
Its numerator is positive so a nonpositive denominator cannot contribute. For \(b=5,9\), loop over the bounded prime bases and \(x\) within the exact height/cap interval, checking the divisor sum directly.

Two replays check 1,240,347 singleton square parts, zero admissible integral singleton outputs and all 1,098 repeated pairs at the required height. The C++ version computes each square divisor sum from a least factor, while Python builds the square-divisor-sum table by multiplying each Euler factor on exactly its valuation stratum. Neither finds a solution. [C++ source](check-numerator-two.cpp) · [C++ output](numerator-two.out) · [Python source](check-numerator-two.py) · [Python output](numerator-two-independent.out)

The director developed the numerator-two odd-exponent inverse and ran both routes. Team Nonexistence independently audited the identities, strict endpoints and possible singleton/repeated heights, and independently reproduced the sole prime-power pair before the cofactor scans. Combining these computations and the \(\ell\ge3\) bound contradicts the hypothetical nonprimitive weird input at \(E\le2\cdot10^{14}\). The original Erdős question remains open.
