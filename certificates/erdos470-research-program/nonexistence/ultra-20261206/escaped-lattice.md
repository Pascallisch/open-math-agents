# Two escaping primes over a complete divisor-sum lattice

Let an odd deficient integer \(A\) have a positive divisor \(h\mid\gcd(A,\sigma(A))\). Put \(a=A/h,\ S=\sigma(A)/h,\ s=S-a,\ d=a-s\). Assume every \(ht\) for \(0\le t\le s\) is a sum of distinct proper divisors of \(A\). Suppose \(s\ge4\), \(d=2\) or \(3\), and \(p<q\) are fresh odd primes above \(s+1\).

**Theorem.** For any \(u,v\ge1\), suppose \(N=A p^u q^v\) is abundant and \(N/q\) is deficient. Write \(e=(\sigma(N)-2N)/h\). If \(e\ge q\), then \(N\) is semiperfect. If \(e<q\) and \(N\) is weird, the remaining necessary alternatives are

- At \(d=2\), \(e=a-1+t p<q\) with \(t\ge2\) even, and \(2\sigma(q^v)\equiv1\pmod p\).
- At \(d=3\), \(e=a-2\) or \(a-1\). In the first case \(6p^u q^v\equiv1\pmod S\), and in the second case \(6p^u q^v\equiv-1\pmod S\). Both require \(3\nmid a\).

In particular, **every strictly primitive completion in the \(d=2\) family with \(q\le a-1+2p\) is semiperfect**, at all positive heights. Any surviving \(d=2\) pair needs \(q>a-1+2p\); combining this with saturation also forces
\[
           2p^2-(2a+1)p-a^2+2a<0 .
\]
At \(v=1\) it additionally needs \(p\mid2q+1\). These statements follow immediately from the low alternative and \(q<a(p-1)/(p-a)\).

The deficient predecessor includes the strictly primitive case. The result uses only the complete normalized lattice of R355, and covers the region above the larger prime without any subsidiary center or nested lattice. The earlier general central-target congruence at \(e<a\) is from R356.

## Sizes of the two primes

Since \(a=s+d\) is odd, the size and freshness conditions give \(p\ge a+2\). For \(d=2,3\), saturation of both prime powers and \(q\ge p+2\) give
\[
  q<\frac{2a(p-1)}{dp-2a},\qquad
  -dp^2+2Sp+2a>0.
\]
The denominator is positive. The last quadratic is negative at \(p=S+1\) and decreases thereafter, so \(p\le S\). For \(d\ge2\) its value there is at most \(2(a-S-1)<0\). The single \(p\)-power extension is deficient since \(dp>2a\).

For \(d=2\) put \(t_0=p-a\ge2\). The bound \(q<a(p-1)/t_0\) implies all three inequalities
\[
  4q\le p(S+1),\qquad 2q\le p(a-1),\qquad (p-s)q\le pS.
\]
For the first use \(4q<2a(p-1)\le p(2a-1)\). If \(t_0=2\), then \(q<p(a-1)/2+1\) and \(p(a-1)/2\) is integral. Both remaining bounds follow since \(p-s=4\). For \(t_0\ge4\), \(2q<a(p-1)/2<p(a-1)\) and \((p-s)q=(t_0+2)q<3ap/2\le pS\).

For \(d=3\) the saturation bound gives \(q<2a(a+1)/(a+6)<2a-3=S\), using \(p\ge a+2\), monotonicity of the upper bound in \(p\), and \(a\ge7\). Substituting \(p\ge a+2,\ q\ge a+4\) in the original two-block saturation inequality gives \(a^2-8a-24>0\), hence \(a\ge11\). In particular \(s\ge8,\ q<2p-1,\ 7q\le p(S+1)\), and \((p-s)q\le pS\).

## Three full rows have a contiguous middle

In units of \(h\), full rows of divisors at weights \(1,p,q\) can use the digits
\[
   D=[0,s]\ \cup\ [a,S].
\]
The second interval adds the whole core coin \(A\). The rows are physically disjoint, and these whole-core coins are all proper divisors of \(N\). Let \(b=d-1\), the number of excluded integers in \([0,S]\), and \(T=S(1+p+q)\). We claim
\[
               [q,T-q]\ \subseteq\ D+pD+qD.
\]

Set \(U=p(S+1)-1\). For a target \(x\) and integer \(k\) in \([0,S]\) with \(0\le x-kq\le U\), Euclidean division \(x-kq=pn+r,\ 0\le r<p\) gives \(n,r\in[0,S]\). Failure of these digits to certify \(x\) requires at least one of \(k,n,r\) in the excluded set \([s+1,a-1]\). Along any \(3b+1\) consecutive candidate \(k\)'s, at most \(b\) fail in each coordinate. Indeed \(n\) strictly decreases since \(q>p\), and \(r\) runs through distinct residues since \((p,q)=1\) and \(3b+1\le p\).

There are this many consecutive choices for each \(3bq\le x\le T/2\). Before truncation to \(0\le k\le S\) the interval contains at least \(\lfloor(U+1)/q\rfloor\ge3b+1\) integers. At the bottom \(x\ge3bq\), and at the top \(x\le U+(S-3b)q\). For the latter inequality use \(S\ge6b\) and \(2U-S(1+p)=(p-1)(S+2)>0\). These endpoint bounds, together with \(S\ge3b\), preserve at least \(3b+1\) consecutive values after truncation. Reflection in \(T\) gives the opposite half.

For \(2bq\le x<3bq\), use \(k=0,\ldots,2b\). They all lie in \([0,s]\), all residuals lie in \([0,U]\), and at most \(2b\) choices fail at \(n\) or \(r\).
At \(d=2,\ q\le x<2q\), \(x<2q\le p(a-1)\) makes \(n\le s\), and \(k=0,1\) give distinct residues for the single excluded low digit. At \(d=3,\ 2q\le x<4q\), \(x<4q<8p\) gives \(n\le7\le s\); three choices \(k=0,1,2\) avoid the two excluded residues. For \(q\le x<2q\), the two choices \(k=0,1\) suffice even here. Their residues differ by \(q\bmod p\), which cannot be \(0,1,-1\) since \(p<q<2p-1\) and both primes are odd. They cannot both belong to the two consecutive excluded residues. This proves the claim, including its upper fringe by reflection.

## Propagation to every height and the actual excess

The initial interval has width \(W_0=T-2q\ge pq-1\), since \(p\le S\) and \(S(1+p)\ge U\ge4q-1\). At weight \(pq\) use only proper-core digits \([0,s]\). The translates join and the new width \(W_1\) is at least \(sqp\).

Suppose the rows through \(p^i\) and \(qp^i\) have been attached, \(W_i\ge sqp^i\), and the left fringe is \(q\). Adjoin the full-core digits \(D\) at \(p^{i+1}\). The largest distance between consecutive digits in \(D\) is \(d\); \(s q\ge dp\) implies the translates join. The enlarged width is at least \(sqp^i+S p^{i+1}\ge q p^{i+1}\), by \((p-s)q\le pS\). Hence the proper-core digits \([0,s]\) at \(qp^{i+1}\) also join. This preserves the fringe and gives \(W_{i+1}\ge sqp^{i+1}\). Each row is disjoint and proper, including when \(v=1\).

After height \(u\) the represented interval runs from \(q\) through
\[
      S\sigma(p^u)+q\bigl(S+s(\sigma(p^u)-1)\bigr)-q
      \ \ge\ S\sigma(p^u).
\]
For \(\delta=(2N/q-\sigma(N/q))/h\ge1\), multiplicativity and deletion give \(e=S\sigma(p^u)-q\delta\). Thus \(e\ge q\) belongs to the represented interval. Complementing the physical proper divisors representing \(he\) yields \(N\).

## Low targets and controls

At \(d=2\), \(e<q\) implies \(\lfloor e/p\rfloor\le s\). The rows \(1,p\) therefore cover \(e\) unless \(e\equiv a-1\pmod p\). In that case \(e=a-1+tp\), with \(t\) even by the evenness of \(S\) and \(e\). For \(t=0\), reducing the exact equality \(e=S\sigma(V)-2aV\), \(V=p^u q^v\), modulo \(a-1\) gives \((a-1)/2\mid V\), impossible since \(1<(a-1)/2<p<q\). Reducing the same equality modulo \(p\) yields \(2\sigma(q^v)\equiv1\pmod p\), using \(p\nmid a-1\). At \(d=3,\ e<q<S\) leaves only the two unscaled gaps. The exact identity gives \(2e\equiv-6V\pmod S\). At \(e=a-2\), \(2e=S-1\), yielding \(6V\equiv1\). At \(e=a-1\), \(2e=S+1\), yielding \(6V\equiv-1\).

**Correction to R356.** The signs in the two specialized \(d=3\) lines of [R356](../../threehundredfiftysixth/normalized-unscaled-gap.md) were interchanged. Its symbolic formula \(2dV\equiv2r-d\) for \(e=a-r\) is correct. At the odd gap \(e=a-2\), \(N\), \(A\) and \(V\) are squares because their divisor sums are odd. Each odd prime dividing \(S\) consequently requires \(+6\) to be a square. If \(h\) is square and \(3\nmid a\), then \(a\equiv1\bmod24\) and \(S\equiv23\bmod24\); the Jacobi symbol \((6/S)=+1\). The director observed a stronger explanation at every prime power. Write \(a=Rz^2\) where \(R\) is squarefree; \(R\) is also the squarefree kernel of \(h\) since \(A=ah\) is a square. Writing \(V=w^2\) and using \(6\equiv4a\bmod S\), the odd gap needs \(R(2zw)^2\equiv1\bmod S\). For square \(h\), \(R=1\), so every prime-power character condition is automatic, though the specified root \(2zw\) still has to square to one. Thus the previous Jacobi exclusion of that odd gap does not follow. The even-gap valuation conclusion at square \(h\) remains valid. A formal control \(a=35,\ p=43,\ q=47\) gives \(e=34=a-1\) and \(6pq\equiv-1\bmod67\) at the exact normalized equation. No associated actual core is asserted.

The [literal checker](escaped_lattice_controls.py) verifies 8,457 entire three-row intervals for odd \(7\le a\le71\), and 23,986 first crossings in that range at \(1\le u,v\le3\). It verifies two complete propagated intervals at \(u=2\). The [receipt](escaped_lattice_controls.out) separates the two deficiencies. One actual strictly primitive abundance control has \(A=315,\ h=3,\ p=107,\ q=3691,\ e=318=a-1+2p\). Its target really is omitted by the model that uses only complete \(h\)-lattice digits in each row. In physical proper divisors its excess is \(954=35+63+107+749\). The distinction matters for the low alternatives. No unrestricted odd-weird exclusion follows.

The initial normalized complete lattice, escaped-pair saturation and low unscaled congruences come from R355, R356 and R358. The three-row digit bound, its propagation across both prime-power heights and the high actual-excess conclusion are derived here.
