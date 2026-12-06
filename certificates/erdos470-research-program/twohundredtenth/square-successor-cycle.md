# Crossed square successors are incompatible

Write \(R_q(x)=(x^q-1)/(x-1)\) for \(x>1\) and \(W_q(x)=R_q(x^q)=\Phi_{q^2}(x)\) for \(q\) prime.

**Cross-cycle lemma.** Let \(x,y\) be odd primes and \(q,r\) odd primes. Suppose \(A=R_q(x)\) and \(B=R_r(y)\) are distinct primes and there are positive \(\alpha,\beta\) with
\[
W_q(x)=B^\alpha,\qquad W_r(y)=A^\beta,
\]
where \(B\) has order \(q^2\) on base \(x\) and \(A\) has order \(r^2\) on base \(y\). Then such a pair cannot exist. The lemma itself has no bound on the integer bases or on the successor lengths.

Indeed \(W_q(x)<A^q\), since in expanding \((1+x+\cdots+x^{q-1})^q\) the terms that choose one degree in every factor sum to \(W_q(x)\), and the remaining terms are positive. Likewise \(W_r(y)<B^r\). Multiplying the two log-ratio inequalities gives \(\alpha\beta<qr\).

For the valuations, first observe \(x\not\equiv1\bmod q\), since otherwise \(q\mid A>q\), contrary to primality. Fermat gives \(A\equiv1\bmod q\). The identity \(R_q(x)-1=x(x^{q-1}-1)/(x-1)\) and lifting the exponent give
\[
v_q(W_q(x)-1)-v_q(A-1)
=\begin{cases}1&x\ne q,\\q-1&x=q.\end{cases}
\]
For \(x\ne q\), both denominators at \(x,x^q\) are units at \(q\), and raising \(x^{q-1}\) to the \(q\)-th power raises the numerator valuation by one. For \(x=q\) the factor \(x\), respectively \(x^q\), carries the entire valuation. The same formula holds at \(r\) for base \(y\).

Suppose \(q\ne r\). The order of \(x\) at \(B\) gives \(q^2\mid B-1\), so \(y\ne q\) (otherwise \(B\equiv1+q\bmod q^2\)). If \(y\equiv1\bmod q\), the valuations \(v_q(R_r(y)-1)\) and \(v_q(R_r(y^r)-1)\) both equal \(v_q(r-1)\) by lifting. Otherwise \(q\mid B-1\) forces \(\operatorname{ord}_q(y)\mid r-1\). Thus neither denominator \(y-1,y^r-1\) vanishes modulo \(q\), and the numerator's valuation is unchanged on taking the \(r\)-th power. In both cases \(v_q(W_r(y)-1)=v_q(B-1)\). Apply lifting to \(B^\alpha-1\) and \(A^\beta-1\), then add. This gives
\[
v_q(\alpha\beta)=v_q(W_q(x)-1)-v_q(A-1)>0 .
\]
The symmetric argument gives \(v_r(\alpha\beta)>0\), contrary to \(\alpha\beta<qr\). If \(q=r\), cross-orders imply both \(A,B\equiv1\bmod q^2\), so neither base equals \(q\). The two own-layer gains are both one, and the same sum gives \(v_q(\alpha\beta)=2\). This too contradicts the size inequality.

## Consequence for the two-large-output family

Suppose an odd weird \(N\) has exactly three even input exponents and exactly two odd divisor-sum primes, both above 313. The [previous exact results](../twohundredninth/ramified-mixed-exclusion.md) give even bases at most 15991, no ramification in the even blocks, and at least one mixed even block. Here a mixed block means that both output primes divide its divisor sum. A prime-square successor has one distinct primitive output for each of its two layers. Its short repunit \(R_q(x)\) is an actual prime by the [small positive-base result](../twohundredsecond/duet-repunit-corrected.md), and two distinct such small bases cannot share their short repunit by the small-base Goormaghtigh theorem. If two square-successor blocks appeared, the two long layers would therefore have exactly the forbidden crossed form. This proves there is **at most one square successor**.

If one square successor appears, at least one other even block is mixed. Otherwise the two pure blocks must use distinct outputs by Goormaghtigh, but neither can use the square block's short repunit, again by Goormaghtigh. Thus the square has a **mixed prime-successor companion**. In either case, with or without a square successor, at least one even block has prime successor and uses both outputs primitively.

## Distinct lengths with a pure short-layer output

If \(A=R_q(x)\) is prime with \(\operatorname{ord}_A(x)=q\), every nonidentity root of \(z^q=1\bmod A\) is one of the integers \(x^j\) for \(1\le j<q\), all strictly below \(A\). None other than \(x\) itself is prime. Thus a different prime base \(p\) whose prime-length repunit \(R_q(p)\) contains \(A\) primitively must satisfy \(p>A\).

The sole finite exception range under the even-base cap is therefore \(313<A\le15991\). Here \(q\in\{3,5,7\}\) by \(R_q(x)>3^{q-1}\ge 3^{10}\) for \(q\ge11\). The [prime-base-first check](same-length.py) and [independent root-class and inverse-repunit check](same-length-independent.py) agree on seven possible prime short values and thirteen pairs with a nontrivial quotient \(U=R_q(p)/A^{v_A(R_q(p))}\). Each of the thirteen is coprime to the square block's long value \(W_q(x)\). Hence a mixed prime-successor companion to a square block has length **different from its short length**.

In addition, none of the thirteen \(U\)'s is a positive power of a repunit \(R_d(y)>313\) with \(d,y\) odd primes and with a different bounded base \(y\le15991\). The first check permits composite companion repunits as a relaxation and checks full stripping. The independent check takes exact integer roots of \(U\); for each possible root \(B=R_d(y)\), the inequality \(y^{d-1}<B<(y+1)^{d-1}\) determines \(y\) as the floor \((d-1)\)-st root. Thus if a mixed prime-length block has both outputs represented as pure prime repunits at the other two even bases, its length differs from both of their representation lengths. In particular this holds in the all-prime-successor case with only one mixed block. It does not bound the remaining distinct lengths.

The director derived the cross-cycle argument, residue obstruction and two exact finite exception checks. Team Nonexistence independently checked the cross-cycle valuation hypotheses and both equal- and unequal-length cases. The result assumes neither a finite search in height nor a resolution of the original question. External referee review is pending.
