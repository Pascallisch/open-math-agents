# Two exact divisor descents in the smaller-square branch

Let \(N=Hp^2q\) with fresh odd primes \(p<q\), deficient odd \(H\), and deficient \(Hp^2\). Fix \(\delta=2H-\sigma(H)>0\) and exact excess \(E=\sigma(N)-2N>0\). As \(p\to\infty\), with no prior bound on the factorization or rank of \(H\),
\[
 q=O_{\delta,E}(p^{5/3}).
\]
In the branch \(\delta\equiv E\equiv2\pmod4\) one has the stronger
\[
 q=O_{\delta,E}(p^{7/5}).
\]
In particular the latter applies at deficiency ten and excess six. The statements bound a prime range; they do not exclude the remaining near-comparable or moderately separated primes.

## The exact resultant and the first exceptional curve

For sufficiently large \(p\), the [R252 deficiency switch](../twohundredfiftysecond/two-tail-height-compression.md) is negative, since its positive sign would give \(\sigma(p)\le\delta-1\) from deficiency of \(Hp^2\). Set \(h=p\delta-2H>0\) and \(S=\sigma(H)=\delta p-\delta-h\). The [R254 exact mixed residual](../twohundredfiftyfourth/mixed-two-tail-conic.md) gives the positive integer \(c=pS-hq\) and relation
\[
 c p^2=S(q+1)+E(p-1).
\]
Collecting the terms with \(q\) and canceling \(p-1\) gives
\[
 q(hp+\delta+h)=\delta p^3-hp^2-hp-(\delta+h+E).
\]
Since \(hp+\delta+h\) divides the right side, multiplying by \(h^3\) and evaluating at the formal residue \(hp=-(\delta+h)\) shows
\[
 hp+\delta+h\ \mid\ R(h)=\delta(\delta+h)^3+h^2(\delta+h)^2+E h^3 .
\]
No inversion of \(h\) modulo \(hp+\delta+h\) is needed for this argument. The right side is positive and \(O_{\delta,E}(h^4)\), so \(h\gg_{\delta,E}p^{1/3}\). Since \(hq=pS-c<\delta p^2\), this proves \(q\ll p^{5/3}\); the residual then also gives \(c\ll p^{2/3}\).

Define the integer \(j=\delta^2p-h(c+2\delta)-\delta^2\). Eliminating \(q\) from the residual, equivalently multiplying \(c=pS-hq\) by the displayed linear denominator, gives
\[
 jp=(\delta+h)(c-h)-hE,\qquad
 (j-\delta^2)(p+1)=\delta c-h^2-(3\delta+E)h-2\delta^2 .
\]
If \(q>2\delta p^{3/2}\), then \(h<\sqrt p/2\) and \(c=O(p^{2/3})\), so the second right side has absolute value strictly less than \(p+1\) for large \(p\). Thus \(j=\delta^2\). On this branch the exact equations require
\[
 \delta^3p=h^3+(3\delta+E)h^2+4\delta^2h+2\delta^3 .
\]
If \(\delta\equiv E\equiv2\pmod4\), then \(H,p\) odd force \(4\mid h\). The first three terms on the right are divisible by \(2^5\), while the final term has valuation four and the left side valuation three. This rules out the polynomial branch and gives \(q\le 2\delta p^{3/2}\) for sufficiently large \(p\). The cutoff again depends on \(\delta,E\).

## The second resultant and the parity-protected nonzero remainder

Continue in that parity branch. Since \(S=2H-\delta\) is divisible by four, \(c=pS-hq\) is divisible by four. Thus \(j\equiv0\pmod8\) and \(\ell=\delta^2-j\equiv4\pmod8\). Also \(h\gg\sqrt p\): if \(h>\delta p/2\) this is immediate, and otherwise the positive quotient for \(q\) above gives \(q\gg p^2/h\), which combines with the \(p^{3/2}\) upper bound. The residual also gives \(c=O(\sqrt p)\). Consequently
\[
 \ell(p+1)=h^2+(3\delta+E)h+2\delta^2-\delta c
\]
is positive for all sufficiently large \(p\), and \(\ell\ll h^2/p\).

Eliminating \(c\) from that equation and its defining expression in \(j\) yields
\[
 (\delta^3+\ell h)p
  = h^3+(3\delta+E)h^2+(4\delta^2-\ell)h+2\delta^3-\delta\ell .
\]
Multiply by \(\ell^3\) and reduce using \(\ell h=-\delta^3\) modulo the left coefficient. It shows that \(\delta^3+\ell h\) divides \(-\delta R_2(\ell)\), where
\[
 R_2(\ell)
 =\delta^8-(3\delta+E)\delta^5\ell+4\delta^4\ell^2-3\delta^2\ell^3+\ell^4.
\]
The remainder is nonzero. Indeed \(z=\ell/\delta^2\) is an odd 2-adic unit and \(E/\delta\) is also an odd 2-adic unit, whereas
\[
 R_2(\ell)/\delta^8=(z-1)^2(z^2-z+1)-(E/\delta)z
\]
is the difference of an even term and a unit. It follows that \(\ell h\ll\ell^4\), so \(h\ll \ell^3\). With \(\ell\ll h^2/p\), this gives \(h\gg p^{3/5}\), and \(q\le\delta p^2/h\ll p^{7/5}\).

Neither divisibility step is used as a sufficient condition for a valid core. The prescribed cofactor still has to pass its exact divisor-sum equality. [Independent Team Nonexistence audit](resultant-audit.md) and [literal plus symbolic checks](check-resultants.py) verify signs, remainders, and the parity obstruction.
