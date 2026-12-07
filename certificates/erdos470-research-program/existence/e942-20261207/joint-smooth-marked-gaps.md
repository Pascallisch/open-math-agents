# Two linked marked gaps cannot both stay on a fixed prime support

In the optional-631 E942 equation write \(Q=u v T,\ u=317^e,\ v=631^f\), with \(e,f\ge1\) and all primes of \(T\) above 942. Let
\[
 k=8242\sigma(vT)-8295vT,\qquad d=2600351\sigma(T)-2612925 T.
\]
For every finite set \(S\) of primes, there are finitely many actual solutions for which **all prime divisors of both \(k\) and \(d\) belong to \(S\)**. There is no restriction on the relative growth of either gap, the marked exponents, the number of primes of \(T\), or their heights. Equivalently the largest prime dividing the product of the two gaps tends to infinity in any infinite sequence of distinct solutions. The conclusion is qualitative. The proof supplies neither a height bound nor a listing of the exceptional solutions. The case of smooth \(d\) alone at unrestricted growth remains open.

The Existence lead derived the linkage and finiteness argument from the director's R373 single-mark gap and Claude Duet's actual two-mark gap. The earlier fixed-\(d\) theorem and its polynomial-growth extension are separate results. [R373 single-mark identity](../../threehundredseventythird/e942-reverse-and-norm.md) · [Duet's original return](../../actual-excess-directive/evidence/duet-84b68188e465-claude-duet-2026-12-07T0725Z-progress.md) · [Earlier fixed-gap theorem](two-marked-prime-gap.md) · [Earlier smooth-gap scope](marked-support-smooth-gap.md)

## Exact linkage

Set \(L=12403=79\cdot157,\ C=3906945=315L,\ F=317u+631v-1\). The known identities are
\[
 ku=26\sigma(v)\sigma(T)+L,\qquad duv=13\sigma(T)F+C.
\]
Both gaps are positive integers. Using \(630\sigma(v)=631v-1\) and subtracting the constant terms gives the new identity
\[
 \boxed{315k(317u+631v-1)-dv(631v-1)=315\cdot317L.}
\]
In detail, multiply the first identity minus \(L\) by \(315F\). Replace \(13\sigma(T)F\) using the second identity. On moving all terms to one side, the terms with \(L(631v-1)\) cancel because \(C=315L\). Divide the resulting equality by \(u\).

## The constant term in a minimal zero sum

Let \(z_1,\ldots,z_m\) be positive rational numbers in a fixed finite-rank multiplicative group. Assume \(\sum a_i z_i=c_0\) with fixed nonzero rational coefficients and \(c_0\ne0\). For every solution partition the left-hand terms and \(-c_0\) into minimal nonempty zero sums. The block containing \(-c_0\) contains another term. Divide this block by \(c_0\): no nonempty sum of its variable terms vanishes, by minimality. For each possible block, the Evertse–Schlickewei–Schmidt theorem bounds the number of such tuples of variable values; a one-variable block is immediate. There are finitely many partitions. Thus at least one of the \(z_i\) takes a value in a finite set that depends only on the coefficients and group. Other blocks may vanish independently; the proof uses no nondegeneracy assumption on the full equation.

The source is Theorem 1.1 on page 808 of Evertse, Schlickewei and Schmidt, *Linear equations in variables which lie in a multiplicative group*, Annals of Mathematics 155 (2002), 807–836. Take the characteristic-zero field \(\overline{\mathbb Q}\) and the direct power of the group of rational \(S\cup\{317,631\}\)-units. The coefficients are permitted to be arbitrary nonzero constants. The theorem gives an explicit bound on the number of nondegenerate tuples, without a bound here on the sizes of their entries. [Original paper, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) · [Journal record](https://doi.org/10.2307/3062133)

## All specializations

Expand the linkage. The five nonconstant monomials are \(ku,kv,k,dv^2,dv\), all positive integers in the prescribed finite-rank group. By the constant-block argument some monomial is bounded on each of finitely many branches. This bounds \(k\) or \(d\) because all factors are positive integers.

1. If \(d\) is fixed, apply the argument to the same expanded equation with \(d\) absorbed into the coefficients. Its terms now involve \(ku,kv,k,v^2,v\). This fixes \(k\) or \(v\) up to finite sets. If \(v\) and \(d\) are fixed, the positive product \(315k(317u+631v-1)=dv(631v-1)+315\cdot317L\) bounds \(u\) and \(k\). If \(k\) is fixed, use the next step.
2. For fixed \(k\), collect the nonzero constant \(315(k+317L)\). The varying monomials are \(u,v,dv^2,dv\), again with nonzero coefficients. The argument fixes \(u\) or \(v\) up to finite sets.
3. For fixed \(u,k\), the direct single-mark formula
\[
 vT=\frac{(317u-1)k-317L}{8295}
\]
fixes the positive integer \(vT\). Its 631-adic valuation gives \(f\), since \(631\nmid T\), and division gives \(T\). Even among formal positive quadruples satisfying only the linkage, \(dv(631v-1)=315k(317u+631v-1)-315\cdot317L\) bounds \(v\): the left is at least quadratic and the right is linear in \(v\).
4. For fixed \(v,k\), the remaining equation is
\[
 v(631v-1)d-315\cdot317k\,u=315[k(631v-1)-317L].
\]
The right-hand side cannot vanish: \(631v-1\) is even and \(317L\) odd. This is a nondegenerate two-variable unit equation after normalization, giving finitely many \(u,d\). For fixed \(d,u,v\) one can also recover \(\sigma(T)=(duv-C)/(13F)\), then \(T=(2600351\sigma(T)-d)/2612925\). These are unique forced values; actual membership requires integrality and the true divisor-sum equality.

This accounts for every possible partition, including a fixed marked coordinate. The proof uses Evertse–Schlickewei–Schmidt alone, independently of the earlier Corvaja–Zannier fixed-gap conclusion.

## General slopes, arbitrary cofactor and the exceptional ray

Let \(a,b,c\) be positive integers, \(p,q\) distinct primes, \(u=p^e,v=q^f\) with positive exponents, and \(a\sigma(uvT)=buvT+c\), \((T,pq)=1\). Define the unnormalized gaps
\[
 k_p=p\,a\sigma(vT)-b(p-1)vT,\qquad
 d_{pq}=pq\,a\sigma(T)-b(p-1)(q-1)T.
\]
They are positive integers because
\[
 u k_p=a\sigma(vT)+c(p-1),\qquad
 uv d_{pq}=a\sigma(T)(pu+qv-1)+c(p-1)(q-1).
\]
The same subtraction gives
\[
 (q-1)k_p(pu+qv-1)-d_{pq}v(qv-1)=cp(p-1)(q-1).
\]
For a fixed finite joint prime support, the proof through fixed \(u,k_p\) or fixed \(v,k_p\) applies with the same five monomials. At fixed \(u,k_p\), the first two displayed definitions give
\[
 b(p-1)vT=(pu-1)k_p-cp(p-1).
\]
At fixed \(v,k_p\), the two-variable equation has constant \((q-1)[k_p(qv-1)-cp(p-1)]\). A zero constant requires \(k_p(qv-1)=cp(p-1)\), leaving finitely many choices of \(v,k_p\); on each such possible ray
\[
 d_{pq}=\frac{(q-1)p k_p}{v(qv-1)}\,u .
\]
Thus the general joint-smooth result holds whenever \(v_p(d_{pq})\) is bounded, or whenever this resonance is known to be absent. In particular \(p\nmid b(q-1)\) ensures \(p\nmid d_{pq}\) on every genuine solution by direct reduction of its definition modulo \(p\). E942 satisfies this condition as well as the simpler normalized parity argument. The resonance matters for the formal polynomial equation: \(p=3,q=2,c=1,v=2,k_p=2,d_{pq}=u=3^e\) satisfies it for every \(e\). This control concerns the linkage alone.

Run `python -B joint-marked-gap-controls.py`. Four induced true divisor-sum equations check the general algebra. A hundred original-coefficient pins check the E942 identities with their forced sum, without asserting that the pinned integer has this divisor sum. The final controls exercise the general exceptional ray. [Control source](joint-marked-gap-controls.py) · [Receipt](joint-marked-gap-controls.out)
