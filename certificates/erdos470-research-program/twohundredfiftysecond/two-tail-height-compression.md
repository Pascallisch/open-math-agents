# Two repeated terminal prime powers have only a few possible heights

Let \(H\) be odd and deficient, \(S=\sigma(H)\), \(\delta=2H-S>0\). Let \(p<q\) be distinct fresh odd primes, \(P=p^a\), \(Q=q^b\), and suppose the first extension \(HP\) is also deficient. For an exact excess \(E>0\) of \(HPQ\), with \(\delta,E\) fixed and **both** \(a,b\ge2\), only
\[
 (a,b)=(2,2),(2,3),(2,4),(3,2),(4,2)
\]
are possible for sufficiently large \(p\). The cutoff depends on \(\delta,E\), not on the rank, size, or factorization of \(H\). In particular, two repeated odd heights are impossible there. If \(E=6\), \(\gcd(HPQ,\sigma(HPQ))=1\) and \(3\nmid\delta\), only \((2,4),(4,2)\) remain, with the height-four prime 1 mod 3 and height-two prime −1 mod 3. This is a necessary height restriction, not an existence or full nonexistence result.

## The deficiency switch and base cutoff

Write \(U=\sigma(p^{a-1})\), \(V=\sigma(q^{b-1})\), and \(T=\sigma(PQ)-PQ\). Directly,
\[
 T=U+(qU+P)V,\qquad PQ-(p-1)T=(q-pP)V+1 .
\]
For \(L=2H-p\delta=S-(p-1)\delta\), the exact relation \(S T=\delta PQ+E\) implies
\[
  L T=\delta(q-pP)V+\delta+E,\qquad
  2HP-\sigma(HP)=\delta-L U .
\]
The switch \(L\) is nonzero because \(p\nmid H\) and \(L\equiv2H\pmod p\). In particular, an exact completion cannot approach the ridge \(q=p^{a+1}\) more closely than allowed by
\[
 \big|\delta(q-p^{a+1})+(\delta+E)/V\big|\ \ge\
 qU+P+U/V .
\]
For example, when \(P\ge 2(\delta+E)\), no \(q\) within \(P/(2\delta)\) of that ridge can be used, regardless of its height.

If \(L>0\), deficiency of \(HP\) forces \(L U\le\delta-1\). The [R251 one-prime repeated rule](../twohundredfiftyfirst/exact-repeated-terminal.md) gives \(q+1\le\delta-LU+E\le\delta+E-1\), since the terminal \(q\) is repeated. Thus \(p,q,a,b,H\) are all bounded in terms of \(\delta,E\): \(U\) is bounded, \(H=(p\delta+L)/2\), and \(V\le\delta-LU+E\).

If \(L<0\), \(L\le-1\) gives
\[
 q(\delta+U)\le(\delta p-1)P-(\delta+E+U)/V .
\]
As \(U=(P-1)/(p-1)\) and \(\delta\ge1\), it follows that \(q<(\delta p-1)(p-1)<\delta p^2\). Also \(S<\delta p\) and \(2H<p\delta\). This bound does not require a cut on the exponent height or assume that the smaller fresh prime is the least base of \(N\).

## Compressing both heights

Put \(D=Spq-2H(p-1)(q-1)\). Clearing denominators in the exact excess equation yields
\[
 D P Q= S p P+S q Q-S+E(p-1)(q-1).
\]
The right side is positive, so \(D\) is a positive integer. Dividing by \(PQ\) and using \(S<\delta p\) in the negative-switch case gives
\[
 \min(P,Q)\le S(p+q)+E(p-1)(q-1)< Cpq,\qquad C=2\delta+E .
\]
Also both residuals in
\[
 (D P-Sq)Q=S(pP-1)+E(p-1)(q-1),\qquad
 (D Q-Sp)P=S(qQ-1)+E(p-1)(q-1)
\]
are positive integers. Hence either right-hand side bounds the corresponding undisplayed power, not just its absolute value.

Assume \(p\) is large compared with \(\delta,E\), so only the negative switch is possible. If \(b\ge3\), then \(Q>Cpq\) for \(p>C\), since \(q^2>Cp\). Thus \(P<Cpq<C\delta p^3\), forcing \(a\le3\) for \(p>C\delta\). If \(a=3\), the same inequality requires \(q>p^2/C\), whence \(Q>p^6/C^3\), while the first residual bounds \(Q\) by \(\delta(1+E)p^5\). This is impossible for \(p>\delta(1+E)C^3\). Therefore \(a=2\); now the first residual is bounded by \(\delta(1+E)p^4\), so \(b\le4\) for sufficiently large \(p\).

If \(b=2\) and \(P\le Cpq\), again \(a\le3\). Otherwise \(Q<Cpq\) forces \(q<Cp\), and the swapped residual gives \(P<(\delta C^3+EC)p^4\), so \(a\le4\). These are the stated five height pairs. For a fixed bounded range of smaller primes \(p\), the negative-switch bounds already make \(H,q\) finite. For each of those pairs of bases at least one power lies below \(Cpq\), and the appropriate residual determines the other power exactly. Consequently one can compute a finite height ceiling for **all** these two-repeated completions at specified \(\delta,E\), even when the prime bases are not given.

Finally, for coprime \(E=6\), \(H,S,p,q\) are all units mod 3. If \(3\nmid\delta\), then \(S\equiv H\pmod3\), so the two prime-power divisor sums have product \(-1\pmod3\). Height two is possible only for a base \(-1\bmod3\) and then its sum is \(1\bmod3\). Height three is possible only at a base \(1\bmod3\), again giving \(1\bmod3\). Thus the only available \(-1\) factor among these height pairs comes from height four at a base \(1\bmod3\), as claimed.

## Scope and evidence

The [literal controls](check-two-tail.py) test both signs using exact abundant numbers with deficient preceding cores. An illustrative finite sweep at excess six, \(1\le\delta\le32,\ p\le13\), uses the exact residuals and finds no double-repeat completion. It uses no rank cap in that restricted window. This is not an exclusion for all \(\delta,p\). The disparate Dickson-style unrestricted rank-box work was reviewed for overlap: it searches fixed-rank domains, whereas this theorem bounds only the terminal heights without bounding the core rank.

Director's mathematical derivation; see the [independent Team Nonexistence audit](two-tail-audit.md).
