# Counting exact completions after removing the largest prime base

Let \(Y\) satisfy either the R372 witness equation \(104\sigma(Y)=105Y+157\) on its stated support or the R371 precursor equation \(32\sigma(Y)=35Y-3\) with \(13\mid Y\) and \((Y,105)=1\). Fix a finite set \(S\) of exceptional primes whose exponents are free. Split \(Y=HU\) into complete prime powers inside and outside \(S\). For any fixed real \(\theta>1\), consider the exponent condition
\[
 \sum_{q^f\parallel U}(\theta-f)_+\le\theta,\qquad (x)_+=\max(0,x).
\]
For \(Y\le X\), the number of exact solutions in this class, and of terminal divisor choices needed to enumerate them, is at most \(X^{1/\theta+o(1)}\) as \(X\to\infty\). The bound applies at all ranks, across squarefree kernels and regardless of which prime-power block is largest.

**Support bound.** For \(U>1\), remove its largest prime base \(P\) with its full exponent \(e\), and put \(m=U/P^e\). Then
\[
 \theta\log\operatorname{rad}(m)-\log U
 =\sum_{q^f\parallel U}(\theta-f)\log q-\theta\log P\le 0 .
\]
This uses the sum of positive deficits and \(\log q\le\log P\). It is sharp as a guarantee that depends only on the list of exponents. If the sum exceeds \(\theta\), place the positive-deficit exponents on distinct primes in \([L,2L]\) as \(L\) grows and place the others on fixed small primes. The expression then diverges to \(+\infty\). These controls concern the radical inequality alone.

**Actual terminal equation.** Write \(a\sigma(Y)=bY+c\), \(T=Hm\), \(D=bT-a\sigma(T)\) and \(G_e=1+P+\cdots+P^{e-1}\). Multiplying out gives
\[
 (bT-DP)G_e=D+c .
\]
In both lanes \(D>0\). If \(D\le0\), then the excess over \(bY\) is at least \(bT(\sigma(P^e)-P^e)\ge bT\). This is impossible when \(c=-3\), or in the positive lane when \(T>1\) since its least prime is at least 317. For \(T=1\) in the positive lane \(D=1\). For \(c=-3\) the only zero right side would require \(D=3\) and \(35T=3P\), impossible since \(3\nmid T\). Consequently each signed nonzero divisor \(t\) of \(D+c\) determines at most one prime base \(P=(bT-t)/D\), and then \(G_e=(D+c)/t\) determines at most one exponent. Exact division, primality, coprimality, the size cap, and the original equation are all tested in the enumeration.

**Counting without a smooth-number estimate.** The part \(H\) has \(O_S((1+\log X)^{|S|})\) possibilities. For each, the retained squarefree radical is at most \(X^{1/\theta}\). The number of lifts of a specified radical \(r\le X\) is uniformly \(X^{o(1)}\). Indeed for every fixed \(\epsilon>0\), Rankin's elementary bound is \(X^\epsilon\prod_{p\mid r}(1-p^{-\epsilon})^{-1}\). Each factor outside a fixed finite set is at most two, and \(2^{\omega(r)}=X^{o(1)}\) since \(\omega(r)!\le r\). Letting \(\epsilon\) tend to zero proves the stated subpower estimate. The standard divisor bound supplies \(O(X^{o(1)})\) terminal choices since \(0<|D+c|\le bX+|c|\). The case \(U=1\) uses only the initial enumeration of \(H\). This counts candidates. Factoring all the terminal integers has its own computational cost.

At \(\theta=6\), distinct choices of odd primes dividing the fresh \(f+1\) imply the deficit bound. The only possible heights below 6 are 2, 4 and 5, with allowed representative orders 3, 5 and 3 respectively. The sum of deficits is at most \(4+2=6\). Conversely, the criterion includes arbitrarily many fresh height-6 blocks, all with the same successor prime 7. At \(\theta=2\) it includes arbitrary higher powers together with up to two fresh singletons. No size-independent finiteness claim or verified witness follows.

The literature scout derived the distinct-order support and E942 terminal count, with a primary-source audit. The director derived the positive-deficit extension, signed D18 transfer, sharpness criterion and elementary lift count. The scout independently audited the extension. [Scout proof and controls](../literature/ultra-20261206/distinct-orders.md)
