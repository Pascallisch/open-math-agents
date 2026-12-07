# An effective bound for the largest prime at which the least two gaps differ

Let \(p=317\) and let \(q\) be the least other prime base of an actual E942 input \(Q\), including 631 when it occurs. Set
\[
     X=\log Q,\quad L=\log(10^6 X),\quad W=\log X .
\]
If the reduced ratio \(A/B=k_p/k_q\) is supported on a finite set of primes \(S\), put
\[
 s=|S|,\qquad K=1000\cdot 2^{6(s+6)+20}\prod_{\ell\in S}\max(1,\log\ell).
\]
Then \(X\le10 K^4 L^{12}\). Thus any specified support of the reduced ratio gives an effective finite decision problem even if the individual gaps have arbitrary common factors and \(q\), all heights and the cofactor rank vary. Since \(X/L^{12}\) eventually increases without bound, doubling the trial value of \(X\) produces a provable stopping point.

Let \(Y\) be the largest prime for which \(v_\ell(k_p)\ne v_\ell(k_q)\), with value 2 if none exists. For \(W\ge10^6\) the theorem implies
\[
           Y\ge \frac{W\log W}{112\log(64\log(3W^2))}.
\]
This bounds the prime itself, independently of the exponents of the small primes in either gap. It applies to a single designated pair at every rank. The thresholds are large, and no E942 witness or unconditional exclusion follows.

## Three related linear forms

Keep \(u=p^e, v=q^f, Q=uvT, x=pu, y=qv, a=104,b=105,c=157\) and \(D=(p-1)(q-1)\). Set
\[
 U=(q-1)k_p u,\qquad V=(p-1)k_q v,\qquad
 m=\min(x,y),\qquad h=\max(x,y).
\]
Write \(K_x=U,K_y=V\), and use \(K_h,K_m\) accordingly. The exact recovery equations say
\[
       (x-1)U=D(bQ+cx),\qquad (y-1)V=D(bQ+cy).
\]
Both gaps are positive and smaller than \(Q^2\), since each is at most \(q a\sigma(Q)=q(bQ+c)\), while \(q\le Q/317\). The [least-mark height argument](effective-fixed-ratio.md) gives \(q\le160X\) and gives the \(q\)-valuation \(-1-2f\) of \(xU/(yV)\).

We shall also use \(h^2\le10^5 q^2Q\). There must be at least two exterior primes, since \((317/316)(631/630)<105/104\), so \(q^2\le Q\). At a marked base \(t\), let \(z=t^{v_t(Q)+1}\). Its recovery equation gives
\[
       z^2\le b t(t-1)Q+(1+ct(t-1))z
\]
by positivity and integrality of \(k_t\). If \(z\ge2(1+ct(t-1))\), then \(z^2\le2bq^2Q\). Otherwise \(z^2\le4(c+1)^2q^4\le 99856 q^2Q\), proving the bound.

The following estimates apply to the real natural logarithms themselves.

1. Set \(\Lambda_1=\log(xU/(yV))\), which is nonzero by its argument's \(q\)-valuation. The recovery equations express it as the difference of \(\log(x/(x-1))\) and \(\log(y/(y-1))\), plus the difference of \(\log(1+cx/(bQ))\) and \(\log(1+cy/(bQ))\). As \(xy=pq uv\le pqQ\), this gives \(|\Lambda_1|\le 1000q/m\).
2. Set \(\Lambda_2=\log(hK_h/((m-1)K_m))\). It equals \(\log(h/(h-1))+\log((bQ+ch)/(bQ+cm))>0\). Hence \(\Lambda_2\le 2/h+ch/(bQ)\le2\cdot10^5q^2/h\).
3. Set \(\Lambda_3=\log((x-1)U/((y-1)V))=\log((bQ+cx)/(bQ+cy))\). Distinct prime powers make this nonzero and \(|\Lambda_3|\le2h/Q\).

## Keeping the prime support fixed in Matveev's theorem

Expand \(A/B\) over \(S\) with signed exponents of magnitude at most \(2X/\log2<3X\). The first logarithm comes from the rational
\[
             \frac{q-1}{p-1}\frac AB p^{2e+1}q^{-(2f+1)}.
\]
The second is obtained from this rational or its inverse by multiplication by \(m/(m-1)\), so that the only additional logarithm is that of \(m-1\). The numerator \(m\) combines with the existing power at \(p\) or \(q\). The third rational is
\[
             \frac{q-1}{p-1}\frac AB p^e q^{-f}\frac{x-1}{y-1}.
\]
It adds the logarithms of \(m-1,h-1\). In all cases the integer coefficients are at most \(5X\) in absolute value, and there are at most \(s+6\) logarithms. Repetitions may be retained since the nonzero-form corollary permits dependent logarithms.

Apply Matveev's original Corollary 2.3, with the rational case and \(B^*\) as set out in the [preceding paper](effective-fixed-ratio.md). The factors for \(p,p-1\) are each at most 6, those for \(q,q-1\) each at most \(L\), and \(1+\log(5X)\le L\). The coefficient \(2^{6n+20}\) and all fixed prime heights are absorbed by \(K\). Consequently each form satisfies
\[
  -\log|\Lambda_i|<K L^3\prod_{z\text{ additionally used}}\max(1,\log z),
\]
where the three extra lists are empty, \((m-1)\), and \((m-1,h-1)\). [Matveev, original Corollary 2.3, p. 127](https://m.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=314&what=fullt&option_lang=eng#page=3)

Insert the three upper bounds successively. The first gives \(\log m\le2K L^3\), including \(\log(1000q)\). The second gives \(\log h\le3K^2 L^6\), including \(\log(2\cdot10^5q^2)\). The third gives
\[
 X\le\log(2h)+K L^3(2K L^3)(3K^2 L^6)\le 10K^4 L^{12}.
\]
For a fixed given \(S\), applying the preceding finite ratio method to the bounded candidate region, or directly enumerating and checking the finite integers, is an effective decision procedure. Its worst-case size is not economical.

## Recovering the largest unequal-valuation prime

Take all primes through \(Y\) for \(S\) and set \(K_0=1000\cdot2^{56}\). Then \(K\le K_0(64\log(3Y))^{\pi(Y)}\), so
\[
 W\le \log(10K_0^4)+4\pi(Y)\log(64\log(3Y))+12\log(W+\log(10^6)).
\]
For \(W\ge1000\) the constant and last term together are at most \(W/2\); this holds at 1000 and their derivative is less than \(1/2\) thereafter. Thus \(W/8\le\pi(Y)\log(64\log(3Y))\).

For completeness \(\pi(t)\le7t/\log t\) for \(t\ge2\). The primes in \((n,2n]\) divide \(\binom{2n}{n}<4^n\). Summing at dyadic endpoints gives \(\vartheta(t)\le4(\log2)t\), whence \(\pi(t)\le\sqrt t+2\vartheta(t)/\log t\le7t/\log t\).

Suppose \(W\ge10^6\). If \(Y\ge W^2\) the asserted bound is immediate. Otherwise \(\log(64\log(3Y))\le\log(64\log(3W^2))\le\log W\le\sqrt W/8\). The last two elementary inequalities hold at \(10^6\) and persist by differentiation. Using \(\pi(Y)\le Y\) first gives \(Y\ge\sqrt W\). Using the sharper prime bound next and substituting \(\log Y\ge\tfrac12\log W\) proves the stated lower bound.

The Existence lead derived the successive logarithmic estimates and the effective moving-prime conclusion. Matveev supplied the explicit lower bound for linear forms. The [integer logarithm certificate](effective-fixed-ratio.py) concerns a separate concrete ratio. The estimates in this paper are analytic. Independent review is pending.
