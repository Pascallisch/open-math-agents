# The two single-mark gaps must differ at growing primes

Write \([n]_{S^c}=\prod_{\ell\notin S}\ell^{v_\ell(n)}\) for the part of a positive integer outside a finite prime set \(S\). Fix positive integers \(a,b,c\), two distinct primes \(p,q\), and put \(D=(p-1)(q-1)\). Suppose at least one of \(p,q\) is coprime to \(cD\). At every actual solution
\[
 a\sigma(N)=bN+c,\qquad N=uvT,\quad u=p^e,\quad v=q^f,\quad e,f\ge1,\quad (T,pq)=1,
\]
form the positive integer gaps
\[
 k_p=pa\sigma(vT)-b(p-1)vT,\qquad
 k_q=qa\sigma(uT)-b(q-1)uT.
\]
Write \(g=(k_p,k_q),\ A=k_p/g,\ B=k_q/g\). For every fixed finite \(S\) and every \(\epsilon>0\), there are positive constants depending on the fixed data such that
\[
 [k_p k_q]_{S^c}\gg_{S,\epsilon}N^{1/2-\epsilon},\qquad
 [AB]_{S^c}\gg_{S,\epsilon}N^{5/18-\epsilon}.
\]
Thus even after removing the entire common divisor from both gaps, the prime-power factors outside any prescribed set must grow. In particular the largest prime at which the gaps have unequal valuations tends to infinity along any infinite sequence of distinct solutions. The constants and the input threshold are ineffective.

In the optional-631 E942 equation take \((a,b,c,p,q)=(104,105,157,317,631)\) and \(N=Q\). The cofactor, ranks, heights and two-mark gap are unrestricted. Fixed normalizations of the single gaps have the same consequence after adjoining their prime divisors to \(S\). This strengthens the [two-single-gap finiteness theorem](single-mark-pair-addendum.md), which initially required both gaps themselves to use a fixed prime set.

## A nondegenerate six-term equality

Put \(x=pu,\ y=qv,\ U=(q-1)k_pu,\ V=(p-1)k_qv,\ C=cD\). The single-mark recovery identities give
\[
 (x-1)U=D(bN+cx),\qquad (y-1)V=D(bN+cy).
\]
For example, multiplying the original equality by \(p-1\) gives \(u k_p=a\sigma(vT)+c(p-1)>0\). Substituting it back into the definition of \(k_p\) gives \(b(p-1)vT=(x-1)k_p-cp(p-1)\), which yields the first recovery identity. Interchanging the marks gives the second. In particular
\[
          xU-U-Cx-yV+V+Cy=0.                                      \tag{1}
\]
The left triple \(xU,-U,-Cx\) has positive total \(bDN\). Its positive term exceeds the sum of the absolute values of its negative terms, so it has no nonempty zero subsum. The right triple has the opposite signs and total \(-bDN\), with the same property.

Suppose \(p\nmid C\). Every left-triple term is divisible by \(p\). In the right triple \(Cy\) is a unit modulo \(p\), and \((y-1)V\equiv Cy\pmod p\). Thus \(-yV,V,Cy\) are all nonzero modulo \(p\), while their total is zero modulo \(p\). No nonempty proper subset of three such residues sums to zero. Any zero subsum of (1) must contain none or all of the right triple. In the second case its complement is a zero subsum of the left triple. This proves that (1) has no nonempty proper zero subsum. If \(q\nmid C\), interchange the marks. This argument uses the actual integral identities and positivity.

Let \(M_0=\max(xU,yV)\). The recovery identities and \(x,y=O(N)\) give \(M_0\asymp N\). Also
\[
 g\mid C(x-y),\qquad x^2,y^2\ll N/g.                              \tag{2}
\]
Indeed the four terms \(xU,-U,-yV,V\) are multiples of \(g\), and their sum is \(C(x-y)\). As \(xU=(q-1)p k_pu^2\) with \(k_p\ge g\), its upper bound proves the assertion for \(x\). The other mark is identical. Distinct prime bases ensure \(x\ne y\).

## Outside prime powers in the original product

Enlarge \(S\) to include the divisors of \(pqC\). Write \(W=[k_pk_q]_{S^c}\). The product of the outside parts of the six terms in (1) is exactly \(W^2\). The common divisor of those six integers divides \(\gcd(Cx,Cy)=C\) because \(x\) and \(y\) are coprime. Divide the six terms by their common divisor. Their outside parts stay the same, and their maximum absolute value is \(\asymp N\).

Evertse's Corollary 1 over the rationals gives finitely many primitive nondegenerate integer zero sums in a fixed number of variables when the product of their outside parts is at most a fixed constant times the maximum absolute entry to a fixed exponent smaller than one. The original formula (12) is exactly this product for integer entries. Apply it to the primitive form of (1). For every \(\eta>0\) this gives \(W^2\gg N^{1-\eta}\). Each exceptional primitive tuple has bounded \(N\) by the just-proved comparability. Replacing \(S\) by its original smaller set only increases the outside parts. [J.-H. Evertse, *On sums of S-units and linear recurrences*, Compositio Mathematica 53 (1984), Corollary 1, pp. 227–228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=4)

## Outside prime powers in the reduced ratio

Set \(Z=[AB]_{S^c}\). Apply Theorem 2 of the same paper to the four signed integers
\[
             (xU/g,-U/g,-yV/g,V/g).
\]
Every nonempty subsum is nonzero by (1). For the finite set of places take the archimedean place and the enlarged \(S\), and select only the archimedean place in the inner estimate. For integer coordinates the first product of (14) is precisely the product of the four outside parts, here \(Z^2\). Their maximum is \(M=M_0/g\asymp N/g\) and their sum is \(C(x-y)/g\). Formula (14) gives, for every \(\eta>0\),
\[
             Z^2\frac{C|x-y|}{g}\gg M^{1-\eta},\qquad
             Z^2\gg\frac{N^{1-\eta}g^\eta}{|x-y|}.
\]
In particular \(Z\gg N^{1/2-\eta}/\sqrt{|x-y|}\). Using (2) gives \(Z\gg N^{1/4-\eta}g^{1/4}\). From the preceding product estimate and \(W=[g]_{S^c}^2 Z\le g^2 Z\) we also get \(Z\gg N^{1/2-\eta}/g^2\). For \(g\ge N^{1/9}\) the first of these last two bounds gives the exponent \(5/18-\eta\). For \(g\le N^{1/9}\) the second gives the same exponent. All uses of \(\eta\) can take an arbitrarily small positive value. [Evertse, Theorem 2 and formula (14), p. 228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5)

## The branch without 631 and finite checks

For E942 without 631, let \(q>942\) be the least prime of \(Q\) other than 317 and write \(r=\omega(Q)\). Such a prime must exist since \(317/316<105/104\). Here \(q\nmid157\cdot316(q-1)\), so the nondegeneracy condition always holds. At bounded rank the conclusions are uniform in this choice of \(q\). In fact
\[
 \frac{105}{104}<\frac{\sigma(Q)}Q
 <\frac{317}{316}\left(1+\frac1{q-1}\right)^{r-1}
 \quad\Longrightarrow\quad
 q<1+\frac{8295}{53}(r-1).
\]
Take logarithms and use \(\log(33180/32968)>212/33180\) and \(\log(1+t)<t\). Thus only finitely many second marks enter at fixed rank ceiling. For unbounded rank with a second mark tending to infinity this proof supplies no uniform constant.

Oddness is unnecessary for the moving-support theorem. The even weird control 70 with \((a,b,c,p,q)=(1,2,4,5,7)\) has gaps 8 and 6 and reduced ratio \(4/3\). The odd true equation \(7\sigma(75)=2\cdot75+718\) has gaps 551 and 116. Their common factor 29 disappears entirely from the reduced ratio \(19/4\). At \(N=6\), \(12\sigma(6)=23\cdot6+6\) has cancellation between the leading terms and violates the coprimality hypothesis. The companion source checks every proper subsum in these examples and two induced equations on the actual 317/631 marks with shift 157. Those last two have different slopes from E942. None supplies an E942 solution. [Control source](moving-single-gap-ratio.py) · [Receipt](moving-single-gap-ratio.out)

Team Existence derived the reduction and outside-part exponents from the director's single-mark identities and the earlier six-term gap argument. The small-sum and unit bounds are Evertse's. The lead read the original journal pages including the formulas. Independent review of this application is pending.
