# Effective height inversion from the least two E942 prime bases

Let \(Q\) be an actual E942 input, \(p=317\), and \(q\) its least other prime base, including 631 when present. In lowest terms write the two raw single-mark gaps as \(k_p/k_q=A/B\), and set \(H=\max(A,B)\). Then
\[
 X=\log Q \;<\;10^{20}(1+\log H)^2,\qquad
 X\le 10^{13} L^2(\log H+L),\qquad L=\log(10^6 X).
\]
These bounds are effective, with no rank, exponent or exterior prime bound. They imply \(\log H\ge X/(10^{13}L^2)-L\), including when \(q\) varies. A prescribed ratio, or even any finite numerical bound on \(H\), therefore gives a finite effective candidate construction on the full E942 problem. At each retained candidate its true divisor sum must still be tested. The estimates concern total ratio height. The earlier [outside-prime theorem](all-rank-moving-mark.md) controls the part on newly occurring primes with ineffective constants.

## The logarithmic form

Write \(Q=uvT\), \(u=p^e, v=q^f\), \(x=pu, y=qv\), \(a=104,b=105,c=157\), \(D=(p-1)(q-1), C=cD\) and \(g=(k_p,k_q)\). The [exact inverse](gap-ratio-divisor-inverse.md) gives
\[
 J=(q-1)A u(x-1)-(p-1)Bv(y-1),\qquad
 gJ=C(x-y),\qquad b(p-1)vT=(x-1)gA-cp(p-1).
\]
In particular \(g\le C|x-y|\). With \(M=\max(u,v)\), \(P=p(q-1)A\), \(R=q(p-1)B\), these identities imply
\[
 |Pu^2-Rv^2|\le (q-1)Au+(p-1)Bv+CqM
                 \le 51000 q^2 H M.
\]
Also \(Q<pu^2gA/(b(p-1))<500q^2 H M^3\). The least-exterior-prime estimate gives \(q<1+(8295/53)(\omega(Q)-1)\le160X\). It follows from \(105/104<\sigma(Q)/Q<(317/316)(q/(q-1))^{\omega(Q)-1}\) and \(\log(1+t)<t\), \(\log(33180/32968)>212/33180\).

The real logarithm
\[
        \Lambda=2e\log p-2f\log q+\log(P/R)
\]
is nonzero. Indeed \(q\nmid k_q\) by its definition modulo \(q\), and the recovery equation \((x-1)k_p\equiv cp(p-1)\pmod q\) gives \(q\nmid k_p\), since \(q>317\). Consequently \(v_q(P/R)=-1\) and \(v_q(Pu^2/(Rv^2))=-1-2f\). In particular all three individual logarithms are nonzero as well. If \(M>102000q^2 H\), the two leading positive terms differ by at most half their maximum, which is at least \(M^2\). The mean-value estimate for their logarithms gives
\[
                         |\Lambda|\le 102000q^2H/M.
\]

Use Matveev's original Corollary 2.3, formulas (1.4), (2.4), and (2.6), on these three positive rationals. In degree one this gives
\[
 \log|\Lambda|>-2^{38} A_1 A_2 A_3(1+\log B^*),
 \quad B^*=\max(2e,2f,1).
\]
The numerical factor is the second alternative \(2^{6n+20}\) at \(n=3\). Each \(A_i\) may be any upper bound for \(\max(h(\alpha_i),|\log\alpha_i|,0.16)\), where the height of a positive reduced rational is the logarithm of its largest entry. No multiplicative independence assumption is used in this corollary. The original Russian journal PDF was checked at pages 126–127. [Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II*, original paper](https://m.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=314&what=fullt&option_lang=eng#page=3) · [English publication](https://doi.org/10.1070/IM2000v064n06ABEH000314)

We may take \(A_1=6, A_2=L, A_3=\log H+L\), since \(p q<10^6 X\). Also \(B^*\le X\), so \(1+\log B^*\le L\). The upper estimate, or the trivial small-\(M\) case, gives
\[
            \log M\le3\cdot10^{12} L^2(\log H+L).
\]
Here \(6\cdot2^{38}<2\cdot10^{12}\) and \(\log(102000q^2H)\le\log H+3L\). Using \(Q<500q^2 H M^3\) gives the displayed implicit bound on \(X\). The function \(X/(L^2(\log H+L))\) increases when \(L>3\), by logarithmic differentiation. For \(t=1+\log H\ge1\) and \(X_0=10^{20}t^2\), one has \(L(X_0)<62\sqrt t\) and \(\log H+L(X_0)<63t\), using \(\log t\le\sqrt t\). Thus \(10^{13} L(X_0)^2(\log H+L(X_0))<X_0\), proving the explicit bound.

## An exact all-height test on a rough cofactor

Take the reduced ratio
\[
 \frac{A}{B}=\frac{2177404328672056349062}{558520247469681799810101626958305113}
\]
at the optional second mark 631. It arises by choosing \((e,f)=(4,1)\) in the E942 progression for \(T\), with \(j=1000000003982\). The resulting \(T\) is prime to every integer from 2 to 942, and its forced divisor-sum value is integral. The complete calculation below eliminates this ratio at every exponent pair and every cofactor.

At \(q=631\) the leading-difference upper estimate sharpens to \(2\cdot10^{10}HM\), since \(Cq+(q-1)+(p-1)<2\cdot10^{10}\). Write \(w=\log M\) and \(t=\log(200000H)\). Matveev now permits \((A_1,A_2,A_3)=(6,7,t)\) and \(B^*\le w\). Therefore \(w<K(1+\log w)\) for \(K=3\cdot10^{13}t\), including \(M\le4\cdot10^{10}H\). Inverting this monotone inequality gives \(w<2K\log(2\mathrm e K)\), since \(2z\ge z+\log z\) for \(z=\log(2\mathrm e K)\). Here \(t<200\), \(2\mathrm e K<2^{60}\), hence \(e,f<10^{18}\). The tighter decimal estimate of \(w\) is unnecessary.

Set \(\alpha=\log317/\log631\) and \(\beta=\log(P/R)/(2\log631)\). The following integer certificates use only outward-rounded rational logarithm intervals:
\[
 m=523220106764030664874,\quad n=467353847516083345669,\quad
 k=-1346195385210567156074,
\]
\[
 0<m\alpha-n<10^{-21},\qquad 0.29<m\beta-k<0.30.
\]
Thus for any positive \(e<10^{18}\) and integer \(f\),
\[
 m|e\alpha-f+\beta|\ge\|m\beta\|-e|m\alpha-n|>1/5,
\]
where \(\|\cdot\|\) denotes distance to the nearest integer. But \(e\alpha-f+\beta=\Lambda/(2\log631)\), and the upper estimate is \(|\Lambda|\le4\cdot10^{10}H/M\) whenever \(M>4\cdot10^{10}H\). For all cases \(M<2\cdot10^{11}Hm\). Exact integer comparison gives \(e\le27,f\le24\).

For every one of the 648 pairs, test \(J\ne0\), \(g=C(x-y)/J\) a positive integer, and reconstruct \(T\) by the single-mark recovery equation. Exactly one triple remains, namely
\[
 (e,f,g)=(4,1,2),\quad T=665824310133859544609915933,\quad
 \sigma(T)_{\rm forced}=669045584626496074499285164 .
\]
The prime 947 divides \(T\) exactly once. Hence \(948\mid\sigma(T)\), while the forced value is 676 modulo 948. This proves zero actual equalities at the stated raw ratio in the optional-631 branch. It uses neither a full factorization of \(T\) nor a separate bound on \(N_1\). The formal pin is beyond the previously reported initial progression segment at \((4,1)\).

The verifier uses \(2\operatorname{arctanh}(z)\) at \(0\le z\le1/3\), an explicit geometric bound for its tail, and outward integer rounding on a \(2^{-320}\) grid. The rotation integers may be discovered by continued fractions, but their certification uses only the two displayed inequalities. [Complete standard-library replay](effective-fixed-ratio.py) · [Exact receipt](effective-fixed-ratio.out)

Team Existence derived the effective E942 height bound and the finite ratio test, using Matveev's published logarithm estimate and the earlier gap identities. The full equation and the case of unbounded ratio height remain open. Independent review of the new application is pending.
