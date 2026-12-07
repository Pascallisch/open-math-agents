# The gap-ratio growth bound covers every E942 rank

Write \(Q=317^e V\) for any actual E942 input. If 631 occurs, mark 317 and 631. Otherwise designate two possible second marks in \(V\): the least prime base \(q_0\), and the base \(q_1\) of the least full prime power \(q^{v_q(V)}\). They may coincide. There is at least one exterior base by the strict abundancy comparison. For every fixed finite prime set \(S\) and every \(\epsilon>0\), at least one designated pair satisfies **both**
\[
 [k_{317}k_q]_{S^c}\gg_{S,\epsilon}Q^{1/2-\epsilon},
 \qquad
 \left[\frac{k_{317}k_q}{(k_{317},k_q)^2}\right]_{S^c}
       \gg_{S,\epsilon}Q^{5/18-\epsilon}.
\]
Here \(k_p=104p\sigma(Q/p^{v_p(Q)})-105(p-1)Q/p^{v_p(Q)}\) is the raw single-mark gap. The constants apply at all input ranks and heights, including when every exterior prime base grows. The second mark may depend on the input and the desired exponent loss. The conclusion is ineffective and leaves the E942 equality open.

## Fixed rank and variable rank

Set \(r=\omega(Q), p=317, a=104, b=105,c=157\). The existing fixed-mark result covers 631 immediately. In the other branch, when \(r\le r_0\) is bounded, \(q_0<1+(8295/53)(r-1)\), so the fixed-mark result is uniform over this finite set. For large \(r\) use \(q=q_1\) and put \(u=p^e, v=q^{v_q(V)}\). Then
\[
                         q\le v,\qquad v^{r-1}\le Q.
\]
The cost of keeping the second mark outside the fixed sieve set is polynomial in \(v\), independently of the exponent at 317. [Fixed-mark theorem and least-prime estimate](moving-single-gap-ratio.md)

Enlarge \(S\) once by the primes of \(pc(p-1)\), independently of \(q\). Use the six terms and notation of the fixed-mark proof, with \(D=(p-1)(q-1), C=cD, x=pu,y=qv,U=(q-1)k_pu,V'=(p-1)k_qv\). The terms are
\[
                   xU,-U,-Cx,-yV',V',Cy .
\]
Their proper subsums never vanish since \(q\nmid cD\) for \(q>942\). Their primitive height is \(\gg Q\): they have maximum at least \(bDQ\), while their common divisor divides \(\gcd(Cx,Cy)=C\). All constants in this proof may depend on the fixed E942 coefficients and first mark. At \(r\ge3\), \(y\le v^2\le Q, x\le pQ\). The two exact recovery identities consequently give
\[
       M_0=\max(xU,yV')\asymp qQ .
\]

## Outside-part losses for the moving second mark

Let \(W=[k_pk_q]_{S^c},\,g=(k_p,k_q),\,Z=[k_pk_q/g^2]_{S^c}\). The square root of the product of the six unnormalized absolute entries is \(cD^2pq u^2v^2 k_p k_q\). Its outside part is at most \(q(q-1)^2v^2 W\le v^5W\). Primitive normalization only reduces this product. Evertse's Corollary 1 at the single fixed \(S\) gives, for every \(0<\eta\le1/2\),
\[
                         W\gg_{S,\eta} Q^{1/2-\eta}/v^5 .
\]
This includes finite exceptional primitive tuples by reducing the positive constant, since their heights dominate \(Q\).

For the four entries \((xU,-U,-yV',V')/g\), the product of the outside parts is at most \(q(q-1)^2v^3 Z^2\le q^3v^3 Z^2\). Their sum is \(C(x-y)/g\), their maximum is \(M_0/g\), and each nonempty subsum is nonzero. Evertse's Theorem 2 therefore gives
\[
 q^3v^3 Z^2\cdot \frac{C|x-y|}{g}
       \gg_{S,\eta} (qQ/g)^{1-\eta}.
\]
The bound \(M_0\ll qQ\), together with \(xU=(q-1)p k_pu^2\) and \(yV'=(p-1)q k_qv^2\), gives \(x^2\ll Q/g\) and \(y^2\ll q^2 Q/g\). Hence \(|x-y|\ll q\sqrt{Q/g}\). Using \(C\ll q\) and \(q\le v\) gives
\[
 Z\gg \frac{Q^{1/4-\eta/2}g^{1/4+\eta/2}}
                 {q^{2+\eta/2}v^{3/2}}
   \gg \frac{Q^{1/4-\eta}g^{1/4}}{v^4}.
\]
Also \(Z\ge W/g^2\). If \(g\ge Q^{1/9}\), use the last four-term bound. If \(g\le Q^{1/9}\), use the six-term bound on \(W\). Both give \(Z\gg Q^{5/18-\eta}/v^5\). [Evertse, Corollary 1 and Theorem 2, pp. 227–228](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=4)

Finally choose \(\eta=\min(1/4,\epsilon/2)\) and use this argument when \(r-1\ge5/\eta\). Then \(v^5\le Q^\eta\). At smaller ranks use \(q_0\) and the fixed-mark proof. Taking the smaller of the two positive constants proves the simultaneous claim. Restricting back to the original \(S\) can only increase both outside parts.

The director supplied the primitive-height and moving-mark factor accounting in the general deletion problem. Team Existence applied it to both exact E942 tuples and used two designated marks to cover all ranks. The earlier two-gap argument and the original integer controls apply to the displayed identities. Independent review of this all-rank transfer is pending.
