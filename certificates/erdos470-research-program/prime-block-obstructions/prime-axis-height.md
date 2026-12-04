# An effective saving on a fixed prime-power block at odd signed excess

4 December 2026. Let \(E\ne0\) be any fixed odd integer and \(N\) odd with \(\sigma(N)=2N+E\). Team Existence obtained \(p^{v_p(N)}=o_p(\sqrt N)\) for each fixed odd prime \(p\) from a finite family of Mordell equations. Applying von Känel's quantitative Mordell height theorem gives, uniformly over \(p\le(\log N)^{1/6-\eta}\) for any \(0<\eta<1/6\),
\[
 p^{v_p(N)}\ll_{E,\eta}p\sqrt N\frac{(\log\log N)^{1/3}}{(\log N)^{1/6}}.
\]
The bound is effective. On the subfamily \(3\mid v_p(N)+1\), replace the leading \(p\) by \(p^{2/3}\) and extend the uniform range to \(p\le(\log N)^{1/4-\eta}\), \(0<\eta<1/4\). A bounded number of small \(N\) can be absorbed by increasing the constants.

Write \(P=p^a\parallel N\) for a prime dividing \(N\). The parity of \(\sigma(N)\) implies \(N=Pm^2\), with \(a\) positive and even and \(p\nmid m\). Set
\[
 B=2(p-1),\quad S=\sigma(m^2),\quad J=pS-Bm^2,
 \quad C=J+pE(p-1).
\]
Expanding the prime-power divisor sum gives
\[
 PJ=S+E(p-1),\qquad Bm^2=Jp^{a+1}-C.
\]
We have \(J\equiv 2m^2\not\equiv0\bmod p\), hence \(J,C\ne0\) automatically. Also \(S=(2Pm^2+E)/\sigma(P)\le2m^2+|E|/P\), so \(|J|\le2m^2/P+2|E|\). The identity modulo \(p\) avoids both singular Mordell models and any extraneous positivity hypothesis on \(J\).

Write \(a+1=3t+r\), \(r\in\{0,1,2\}\), and \(A=Jp^r\). Then \(X=ABp^t\), \(Y=AB^2m\) satisfy
\[
 Y^2=X^3+k,\qquad k=-A^2B^3C\ne0.
\]
Their signs are immaterial. Moreover \(3\log|X|\ge\log P\) because \(r+t=(a+1+2r)/3\). For an integral point on \(Y^2=X^3+k\), von Känel's Corollary 7.4 with the empty denominator-prime set gives
\[
 \log |X|\le\log |k|+4M(\log M)^2,\qquad M=2^8 3^5\prod_{\ell\mid k}\ell^{\min(2,v_\ell(|k|))}.
\]
This is a primary effective bound valid for either sign, independently of the rank of the curve. [Original Corollary 7.4 and parameter definition](https://arxiv.org/pdf/1310.7263#page=44) · [Published paper](https://doi.org/10.1112/tlms/tlu003)

Put \(U=1+m^2/P\). Submultiplicativity of the displayed local product gives, with \(\operatorname{rad}(n)=\prod_{\ell\mid n}\ell\),
\[
 M\ll p^{2[r\ne0]}\operatorname{rad}(2(p-1))^2\,J^2\,|C|
 \ll_E p^{4+2[r\ne0]} U^3.
\]
Indeed \(|C|\ll_E p^2U\), and \(\log|k|\ll_E\log(2pU)\). Thus \(\log P\ll_E p^{4+2[r\ne0]}U^3(\log(2pU))^2\). If \(P<N^{1/3}\) or \(U>\log N\), the stated conclusions already hold. Otherwise \(\log P\ge(\log N)/3\) and \(\log(2pU)\ll\log\log N\) in the indicated ranges. Taking cube roots gives a lower bound tending to infinity for \(U\), so \(U-1=N/P^2\ge U/2\) eventually. This proves both claims.

## A varying signed excess and two kinds of complementary kernels

The same argument works without assuming odd \(E\) or even \(a\), including at excess two. More quantitatively, let \(N\) be odd, \(E=\sigma(N)-2N\ne0\), \(P=p^a\parallel N\), \(H=N/P\), \(s=\operatorname{sf}(H)\), and \(G=\operatorname{cf}_3(H)\). Put
\[
 V=(1+|E|)\min\big\{
    s^2p^{4+2[3\nmid(a+1)]},\quad
    \operatorname{rad}(G)^2p^{4+2[2\nmid(a+1)]}
    \big\}.
\]
For any fixed \(0<\eta<1\), uniformly whenever \(V\le(\log N)^{1-\eta}\),
\[
 P\ll_{\eta}\sqrt N\ V^{1/6}
                (\log\log N)^{1/3}(\log N)^{-1/6}.
\]
In particular the bound is simultaneous in \(E,p,a\) and the kernels within the displayed domain. The assumptions on \(s,G\) leave primes in the cofactor completely unrestricted when their exponents are multiples of the corresponding 2 or 3.

Put \(S=\sigma(H), J=pS-2(p-1)H\) and \(C=J+pE(p-1)\). Again \(J,C\equiv2H\not\equiv0\pmod p\),
\[
 PJ=S+E(p-1),\qquad 2(p-1)H=Jp^{a+1}-C.
\]
It is enough to consider \(P\ge N^{1/3}\) and \(U=1+H/P\le\log N\); the other cases already satisfy the conclusion. Under the hypothesis on \(V\), we have \(|E|p/P\le1\) for all sufficiently large \(N\), so \(|J|\ll U\) and \(|C|\ll(1+|E|)p^2U\) with absolute constants.

If the first term achieves the minimum, apply the preceding square construction with \(H=s m^2\), \(B=2s(p-1)\). Its extra squared radical factor is at most \(s^2\). If the second term is smaller, write \(H=Gm^3\), \(a+1=2t+r\), \(A=2(p-1)G\), \(B=Jp^r\). The identity is now \(B(p^t)^2=A m^3+C\); thus \(X=ABm,Y=AB^2p^t\) give \(k=A^2B^3C\). Here \(2\log|Y|\ge\log P\). In either orientation the truncated radical of \(k\) is \(O(V U^3)\), and \(\log|k|\ll\log\log N\) in the remaining range. For this last assertion note \(G\le\operatorname{rad}(G)^2\). Applying Corollary 7.4 to \(X\) or \(Y\) as appropriate and rearranging completes the proof.
