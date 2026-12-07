# Rank nine without 631, at 317-height four, needs two repeated exterior blocks

An E942 solution with exactly nine prime bases, \(317^4\Vert Q\), and \(631\nmid Q\) must have at least two repeated prime-power blocks outside 317. There is no solution with eight fresh singleton primes, and no solution
\[
 Q=317^4 r^h s_1s_2\cdots s_7,\quad h\ge2,\quad
 942<s_1<s_2<\cdots<s_7,\quad r>942
\]
with the eight exterior primes distinct. No exterior base, upper magnitude, or exponent cutoff is prescribed.

## Local shape and sorted singleton tree

From the target, \(\sigma(Q)\equiv2\bmod3\). A singleton prime \(s\) must satisfy \(s\equiv1\bmod3\), and contributes \(-1\bmod3\), while \(\sigma(317^4)\equiv1\bmod3\). This already contradicts eight fresh singletons, as the director observed on auditing Posca's initial card. In the seven-singleton lane a repeated \(r\equiv2\bmod3\) has even height; at \(r\equiv1\bmod3\) one must have \(3\mid h\). The output also requires \((s+1,105\cdot157\cdot317)=1\).

Pick the first six singleton bases in increasing order. At a prefix \(H=317^4\prod_{i=1}^n s_i\), write \(A=104\sigma(H), B=105H\). A remaining singleton \(s\) that is first among the \(m=7-n\) remaining must satisfy
\[
 \frac AB\frac{947}{946}(1+1/s)^m>1 .
\]
The repeated base can lie anywhere among the primes exceeding 942. In the prefix recursion \(0\le n\le5\), one has \(947A<946B\); the program verifies this at every node. Since \((1+1/s)^m\le(1-m/s)^{-1}\), a convenient inclusive integer cap is \(\lfloor(946mB-1)/(946B-947A)\rfloor\). No candidate is lost by using this looser bound. The recursion checks this cap against the sieved table at every node. Six-singleton prefixes need no cross-primality assumptions beyond those stated. A badly overlapping output can only enlarge the list.

After the six singleton bases are fixed there remain a repeated prime \(r^h\) and the seventh singleton prime \(q>s_6\). Set \(d=B-A>0\). By saturating both blocks, their smaller base \(t\) satisfies \((A/B)(t/(t-1))^2>1\), which gives \(t<2B/d\) by \((1-1/t)^2\ge1-2/t\). Test every rough fresh prime through \(\lfloor(2B-1)/d\rfloor\). The prefix index must stay below \(105/104\) before its last block, since one more block would otherwise yield a surplus exceeding 157.

## Singleton first

For \(q<r\), take \(A'=A(q+1)\), \(B'=Bq\), \(d'=B'-A'>0\). The exact equation \(A'\sigma(r^h)=B'r^h+157\) is equivalent to
\[
 (B'-d'r)\sigma(r^{h-1})=d'+157 .
\]
As \(r>157\) and \(h\ge2\), the coefficient is strictly between zero and \(d'\). Thus \(r=\lfloor B'/d'\rfloor\). Dividing \(d'+157\) by the remainder of \(B'\) modulo \(d'\) determines a possible \(\sigma(r^{h-1})\); verify that \(1+(r-1)\sigma(r^{h-1})\) is a pure \(r\)-power to recover \(h\). This is the [preceding repeated-terminal inverse](repeated-pair.md).

## Repeated prime first

For \(r<q\), put \(z=r^h,\ j=rd-B,\ \eta=A+157(r-1)\). The exact singleton quotient and its rearrangement are
\[
 q=\frac{rAz-\eta}{jz+A},\qquad z(rA-jq)=Aq+\eta .
\]
The denominator must be positive. The case \(j=0\) would give \(r\mid B=105H\), contrary to freshness. For \(j<0\), \(z\le\lfloor(A-1)/(-j)\rfloor\). For \(j>0\), let \(K\) be the largest integer \(1\bmod6\) not exceeding \(\lfloor(rA-1)/j\rfloor\). Every eligible \(q\le K\). If \(K\le\max(r,s_6)\) discard the branch. Otherwise
\[
 r^h\le \left\lfloor\frac{AK+\eta}{rA-jK}\right\rfloor .
\]
The denominator often closes the whole infinite-height branch below its first admissible power. Every retained power is tested by integer division and substitution in the original equation. This strengthens the earlier fixed-base singleton inverse's positive-denominator cap. No factorization or primality assumption for a potentially enormous inferred prime is needed to certify a zero result: every arithmetic equality is reported before any such test.

## Receipt

The prefix level counts were \(1,17,166,1145,7690,61421,806199\). The maximum singleton-prefix cap was 5128, and the smaller-terminal cap was at most 3795. The program used 831041 singleton-first and 47379842 repeated-first branch occurrences; only 44225 actual powers survived to singleton quotient divisions. No arithmetic equality occurred. Independent planted inputs recover \(11^2\cdot13,\ 13^3\cdot11,\ 7^2\cdot31\) for induced positive coefficients, exercising both orderings. The unbounded arithmetic uses GMP, with checked native 128-bit operations on bounded prefix quantities.

The lead developed the mixed terminal generation; the director supplied the all-singleton parity observation, and the earlier rank-eight all-height exclusion is [R374](../../threehundredseventyfourth/dominant-saturation-error.md). The result concerns the displayed 317-height and rank. Producer replay is complete; independent review remains pending.

From this directory compile with `c++ -O3 -std=c++17 mixed-terminal-rank-nine.cpp -lgmpxx -lgmp -o /tmp/e942-mixed-nine`, then run `/tmp/e942-mixed-nine` and `/tmp/e942-mixed-nine controls`. [Source](mixed-terminal-rank-nine.cpp) · [Complete receipt](mixed-terminal-rank-nine.out) · [Planted controls](mixed-terminal-rank-nine-controls.out)
