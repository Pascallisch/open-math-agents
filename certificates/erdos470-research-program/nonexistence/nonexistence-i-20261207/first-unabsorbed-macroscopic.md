# A macroscopic first deficiency prime must come from A itself

Retain all assumptions and the increasing full-height denominator chain of the [half-core bound](first-unabsorbed-half-core.md). Fix \(\lambda>0\). At sufficiently late misses with \(q\ge\lambda A\), the \(q\)-rough part of \(A\) must consist of exactly one prime \(B\ge q\) to its first power, the reduced denominator of the rough core tail. Also
\[
                   A\ll_\lambda P\log S\ll_\lambda w\log S .
\]
In particular along any sequence with \(w=o(S/\log S)\), the first unabsorbed deficiency prime satisfies \(q=o(S)\). This includes every fixed quadratic-variance width. The macroscopic-\(q\) conclusion holds for arbitrary mixed sublinear \(w\) and any number or spacing of rough primes. The proof uses the actual small excess and its physical denominator rows.

Indeed \(Aw=o(q^2)\) and \(q^4\ge U=\sigma(N)/E\asymp S^3\) eventually. From the earlier [tail index identity](first-unabsorbed.md) the rough core \(R\) has square prime blocks, all bases \(1\bmod3\), and a single prime denominator \(B\ge q\). If \(A_{\ge}\) denotes its part supported at primes at least \(q\), then \(A_{\ge}\mid B\), and its rank \(t\le v_3(DS)\ll\log S\), since \(v_3(D)=v_3(P)\), \(P\le w/2\). For the actual index \(I(R)\), \(\log I(R)\le 2t/q\) and \(I(R)-1=O_\lambda(\log S/S)\).

If \(A_{\ge}=B\), write \(A=aB\), \(1\le a\le1/\lambda\), \(H=aP\). Then \(k=B(I(R)-1)\) is a positive integer and \(k\ll_\lambda t\), since \(B/q\le1/\lambda\). The exact index equation gives \((B+k)\sigma(H)=(2aB-1)P\), hence
\[
                B\,d(H)=k\sigma(H)+P\le(2ak+1)P,\qquad d(H)=2H-\sigma(H)\ge1.
\]
It follows that \(A=aB\ll_\lambda P\log S\).

It remains to exclude \(A_{\ge}=1\). Then \(H=AP\) and \(B\mid\sigma(H)\). A donor \(r^h\parallel H\) contributing \(B\) cannot have \(r\mid P\): the physical \(q\)-residue supply from such a donor in the half-core proof contradicts \(2Pq\le w\), impossible at \(q\ge\lambda A\). Thus \(r^h\parallel A\), \(r\notin P\), and \(h\ge2\) is even. Write \(A=a r^h\). The bound \(q\le B\le\sigma(r^h)<(3/2)r^h\) gives \(a<3/(2\lambda)\). On a subsequence fix this bounded \(a\). Set \(H_0=aP\), which is an odd square and is coprime to \(r\). Then \(K=H_0 r^h R\).

If \(P\) remains bounded, fix \(H_0\) on a subsequence. If \(r\to\infty\), then \(I(R)\to1,\ I(r^h)\to1\) imply \(I(H_0)=2\), impossible for a divisor of the deficient core. For bounded \(r\) fix it, giving \(h\to\infty\) and \(r\sigma(H_0)=2H_0(r-1)\), impossible for the odd prime \(r\nmid H_0\). We may take \(P\to\infty\).

There is a physical wider interval \([l,u]\) in full divisor sums of \(H_0\) with \(W=u-l>0.16H_0,\ u<0.489H_0\). To see this, reapply the purely numerical interval construction underlying the \(4/25\) chain, starting at the full 3,5-part of \(H_0\), at least \(m\). Each successive denominator prime fits the same cutoff while one takes its entire \(H_0\)-height; the resulting virtual modulus dominates the corresponding earlier denominator product. At the end any primes of the bounded \(a\) still missing are bounded and fit the cutoff since \(P\to\infty\). This interval construction requires no divisibility of \(H_0\) into \(D\); its digits are actual divisors of \(AP\), as required. If \(r/P\to0\), then \(W\ge r\); the least-level supplier proof applied on \(H_0 r^h\) gives \(C_0/(Pq)\le\max(0.489 a/q,4r/P)\to0\). This closes that case.

Otherwise pass to \(r/P\ge\delta>0\). Thus \(r\to\infty\), \(H_0=O(r)\), and \(t=O(h\log r)\) since \(S=2a r^h-1\). With \(q\ge\lambda a r^h\) the exact core index yields
\[
 I(H_0)=\frac{2-1/(a r^h)}{I(r^h)I(R)}
       =2(1-1/r)+O_{\lambda,a}\bigl(h\log r/r^h\bigr).
\]
This uses \(I(r^h)^{-1}=(1-1/r)/(1-r^{-(h+1)})\). The integer \(r d(H_0)-2H_0\) is nonzero because \(r\nmid2H_0\). It follows that \(r^{h-2}\ll_{\lambda,a,\delta}h\log r\). Uniformly for even \(h\ge4\) this is impossible as \(r\to\infty\); \(r^{h-2}/h\) increases in \(h\ge4\) for \(r\ge2\). So \(h=2\) eventually and \(r d(H_0)/H_0=2+o(1)\).

No square block at a prime supplies 5. The exact identity \(\sigma(K)=D S\) consequently forces \(5^{v_5(P)}\mid\sigma(H_0)\) and hence \(5^{v_5(P)}\mid d(H_0)\). If \(v_3(K)=2\), the assumption \(m=9\cdot5^{v_5(P)}\ge100000\) forces \(v_5(P)\ge6\). Thus \(r/H_0\le(2+o(1))/15625\), well inside the preceding width \(W/H_0\). In levels 0 and 1 the full interval \([l(1+r),u(1+r)]\) has width at least \(r(1+r)=\sigma(r^2)-1\ge q-1\). Its upper endpoint divided by \(Pq\) is \(O_\lambda(1/r)\), since \(H_0=aP\) and \(q\ge\lambda a r^2\). Again the physical \(q\) extension is impossible at a miss.

If \(v_3(K)\ge4\), the full physical 3,5-part of \(H_0\) has 3-exponent at least four and 5-exponent at least two. It has the earlier proper-divisor fringe \([23,s-23]\), \(s=\sigma(H)-H\) on the current prefix \(H\). This whole fringe persists through the pure denominator chain while taking full \(H_0\)-heights: each next base is at most \(0.16H\), while \(s(H)-45>0.8H\) by the initial index of \(3^4 5^2\), monotonicity and \(H\ge100000\). The other bounded bases of \(a\) fit after these additions. All such prefixes are deficient. Hence the full fringe holds at \(H_0\). Now \(d(H_0)\ge5\) and \(r/H_0\le0.4+o(1)\); also \(d(H_0)\) is bounded here since \(r/P\ge\delta\). Thus \(r\le s(H_0)-45\) and its full square folds, giving the same fringe at \(H_1=H_0r^2\). This is \(q\)-free and divides \(AP\). Its proper mass satisfies \(s(H_1)\gg H_0r^2\gg q\), since \(q\le\sigma(r^2)\) and \(H_0\to\infty\). Its fringe supplies every residue with amounts at most \(q+22\), producing the last contradiction. [Earlier full-fringe theorem](../three-five-full-fringe.md)

This is an actual-abundance and physical extension of Nonexistence I's prior half-core proof. Its use of the director and Nonexistence II's underlying physical results is as in that proof. The implicit bound depends on \(\lambda\). A general sublinear width can exceed \(S/\log S\), and an actual \(A=aB\) with a large single prime remains the obstruction there. The near-square passage in the proof uses \(r\nmid H_0\); a generic closeness of an index to 2 does not give the same nonzero integer without this coprimality. [Half-core literal controls](check-half-core-cap.py) · [Recorded output](check-half-core-cap.out)
