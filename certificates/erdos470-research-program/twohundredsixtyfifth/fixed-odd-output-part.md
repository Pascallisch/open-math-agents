# Effective enumeration at fixed excess and fixed odd part of the divisor sum

Fix positive integers \(E,S\), with \(S\) odd. There is an effective finite enumeration of every odd weird \(N\) with
\[
\sigma(N)=2N+E,\qquad \operatorname{oddpart}(\sigma(N))=S,
\]
without assuming a bound on the number of input primes, their exponents or the valuation of 2 in the divisor sum. Here \(S\) is the full odd part as an integer, **not just its prime support**. This distinction is essential and is complementary to [R160's finite repeated-block menu at fixed output support](../hundredsixtieth/fixed-output-flexible-input.md).

## An effective rank bound

Call an input block binary if its divisor sum is a power of two. For an odd prime input this occurs exactly at exponent one with a Mersenne prime. In fact an even positive exponent has an odd divisor sum greater than one. If the positive exponent is odd and at least three, its length has either an odd prime divisor, giving an odd geometric factor greater than one, or is divisible by 4, giving the factor \(p^2+1\equiv2\pmod8\) with odd part greater than one. Thus every nonbinary block contributes at least one to \(\Omega(S)\), and there are at most that many.

If \(E\not\equiv2\pmod4\), there are no binary blocks, because any such block forces \(4\mid\sigma(N)\). This already bounds the rank. Otherwise put \(m=E/2\), so \(m\) is odd.

* If \(m\ne S\), collect all nonbinary blocks into \(H\), possibly 1, and let \(T\) be the remaining binary tail. The [nonresonant Mersenne lemma](general-mersenne-tail.md) bounds every tail prime by \(S(S+m)\), **even if \(H\) varies**, because its bound uses only \(S=\operatorname{oddpart}\sigma(H)\) and \(m\). Thus \(\Omega(S)\) plus the count of Mersenne primes up to that explicit ceiling bounds the rank.
* If \(m=S\), then \(N=S(2^J-1)\), where \(J=v_2(\sigma(N))-1\ge1\). For every composite divisor \(d\) of \(J\) other than 6, Bang–Zsigmondy gives a prime divisor \(r_d\) of \(2^d-1\) of exact order \(d\) for 2. It divides \(N\). Distinct orders require distinct primes, and none can be a Mersenne prime, whose order for 2 is its prime length. Thus each of these \(r_d\) is a nonbinary input prime. With \(j=\omega(J)\), counting just the squarefree composite divisors, with at most one exception at 6, gives
  \[
  2^j-j-2\le\Omega(S).
  \]
  This bounds \(j\) explicitly. A binary input not dividing \(S\) divides \(2^J-1\), so its prime length divides \(J\). There are at most \(j\) such binary inputs and at most \(\omega(S)\) binary inputs dividing \(S\). The rank is therefore at most \(\Omega(S)+j+\omega(S)\).

The primitive divisors are charged to distinct **input** primes here, not to distinct divisor-sum outputs across possibly reused cyclotomic labels. No primitive divisor is presumed at order 6.

## Bounding heights and executing a finite search

For a block \(p^a\parallel N\), the odd part of \(\sigma(p^a)\) divides \(S\). If \(a\) is positive even, then \(p^a\le\sigma(p^a)\le S\). If \(a\ge3\) is odd, LTE yields
\[
2^{v_2(\sigma(p^a))}\le (p+1)(a+1)/2,
\quad\text{so}\quad
3^{a-1}\le p^{a-1}\le S(a+1).
\]
Only effectively finitely many \(a\) can satisfy these bounds. Exponent one is allowed separately.

Now enumerate in increasing order of prime bases with the explicit rank and height limits. At a deficient prefix \(A\) with positive deficiency \(d\) and at most \(k\) positions left, if the least future prime is \(p\), then
\[
\log I(N)-\log I(A)\le k/(p-1),\qquad
\log(2/I(A))\ge d/(2A).
\]
Hence any abundant continuation must have \(p<1+2k A/d\). At an abundant prefix of excess \(E_A>0\), multiplicativity gives \(E\ge E_A(N/A)\), which bounds the whole remaining factor. At a perfect prefix every multiple is semiperfect, so that branch contains no odd weird numbers. It is safe to discard any prefix whose odd part of the divisor sum fails to divide \(S\). The search tree has finite depth and effectively finite branching in every non-pruned branch.

At each exact hit, test whether \(E\) is a subset sum of distinct proper divisors (only divisors at most \(E\) could participate). If not, that hit is an odd weird witness. The proof is an effective decision procedure for the given parameters, not a uniform cutoff in \(S,E\). In particular a class with merely fixed prime support of \(\sigma(N)\) does not make \(S\) fixed.

Director's rank and enumeration arguments, independently checked by [Team Nonexistence](general-mersenne-tail-audit.md). This statement complements the fixed-core Mersenne classification, since nowhere requires the nonbinary core to stay fixed.
