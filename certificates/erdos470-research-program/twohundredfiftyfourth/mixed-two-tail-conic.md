# Singleton and square: exact mixed-terminal equations

Use the [R252 hypotheses](../twohundredfiftysecond/two-tail-height-compression.md): deficient odd \(H\), \(S=\sigma(H)\), \(\delta=2H-S>0\), fresh odd primes \(p<q\), and deficient first extension \(Hp^a\). The target \(E>0\) is the exact excess of \(Hp^aq^b\). In this note \(\delta,E\) are fixed but the core rank is not bounded.

If exactly one of \(a,b\) is one, the other is **two** for sufficiently large \(p\). Moreover if the singleton is at the smaller base, \(q=O_{\delta,E}(p)\), and this case reduces to a finite list of explicit quadratic equations in the two bases with an exact core reconstruction. In the coprime excess-six branch with even \(1\le\delta\le16\) and \(3\nmid\delta\), the smaller singleton is in fact excluded at **all** prime sizes. This does not exclude the opposite orientation.

## Exact mixed-terminal identities

Write \(u\) for the singleton base, \(v\) for the repeated base, \(m\ge2\) for the repeated height, and \(V=v^m\). By applying the exact [one-power identity](../twohundredfiftyfirst/exact-repeated-terminal.md) to \(Hu\) and the block \(v^m\), or just expanding geometric sums, one gets
\[
 c=S(u+v)-\delta u(v-1)>0,\qquad c V=S(u+1)+E(v-1).
\]
Here \(c\) is the saturated numerator of the last block with the denominator cleared, and positivity follows from the exact second equation. Multiplying the second equation by \(u+v\), substituting \(S(u+v)=\delta u(v-1)+c\), and canceling \(v-1\) yields
\[
 c\big[u\,\sigma(v^{m-1})+\sigma(v^m)\big]
 =\delta u(u+1)+E(u+v).
\]
These equations are valid independently of which base comes first, provided the stated exact completion exists.

## Why the repeated height is at most two

Write \(L=2H-p\delta\) as in R252. If the smaller base is the singleton, \(Hp\) deficient gives \(S<\delta p\). If \(L>0\), R251 applied to the repeated larger block gives \(q+1\le\delta-\!L+E\), bounded at fixed \(\delta,E\). Otherwise the R252 switch bound \(q<\delta p^2\) holds, and hence \(c q^m=S(p+1)+E(q-1)=O_{\delta,E}(p^2)\). Since \(q>p\) and \(c\ge1\), this gives \(m=2\) and \(q=O_{\delta,E}(p)\) at large bases.

If the larger base \(q\) is the singleton, the positivity of the preceding deficiency \(2Hp^a-\sigma(Hp^a)=\delta-L\sigma(p^{a-1})\) excludes \(L>0\) for \(p>\delta\), since now \(a\ge2\). Thus again \(q<\delta p^2\), \(S<\delta p\). The equation \(c p^a=S(q+1)+E(p-1)\) implies \(a\le3\) at large \(p\). Suppose \(a=3\). Then \(q\gg_{\delta,E}p^2\) and \(c=O_{\delta,E}(1)\). Put \(h=p\delta-2H=-L>0\). Now \(c=pS-hq>0\), so \(h\) is bounded since \(q\gg p^2\). Fix the positive bounded integers \(c,h\) on an unbounded subsequence. Since \(S=\delta p-\delta-h\),
\[
 hc p^3=S(pS-c+h)+hE(p-1).
\]
Cancellation of the cubic would require \(hc=\delta^2\), but the quadratic term on the right is \(-2\delta(\delta+h)p^2\), with no other quadratic term to cancel it. Thus height three is impossible on an unbounded subsequence. This proves the mixed large-base assertion.

## Exact conic and a low-deficiency exclusion

For \(m=2\) the identity is precisely
\[
 c v^2+cuv-\delta u^2+(c-E)v+(c-\delta-E)u+c=0 .
\]
Conversely, at an integer solution of this conic with \(c>0\) and distinct odd primes \(u,v\), recover \(S=[\delta u(v-1)+c]/(u+v)\). It is integral: reducing the conic modulo \(u+v\) yields \(c\equiv\delta u(u+1)\pmod {u+v}\). Require \(S>0\), \(H=(S+\delta)/2\) positive odd, \(\sigma(H)=S\), and freshness of both primes; also test a deficient first extension when applying the preceding theorem. Under these conditions the exact equation gives excess \(E\). A conic point alone does not certify a cofactor with the required divisor sum.

When \(u<v\), \(c\) is bounded at fixed \(\delta,E\) by the estimates above; when \(v<u\), it is bounded in each fixed comparable-prime range \(u\le Bv\). For each allowed \(c\), this is one explicit quadratic equation. In generalized Pell form, put \(X=2cv+cu+c-E\), \(A=c^2+4c\delta\), \(B_1=2c(2\delta+E-c)\), \(C_1=(c-E)^2-4c^2\), and \(Y=2Au+B_1\). It gives \(Y^2-4AX^2=B_1^2-4AC_1\), with the original integrality and prime conditions still necessary. No assertion about prime values on these norm equations is made.

In the coprime excess-six branch with \(3\nmid\delta\), every prime factor congruent to \(-1\bmod3\) has even exponent (otherwise its divisor sum is divisible by three). Thus \(H\equiv1\), \(S\equiv H\equiv1\), \(\delta\equiv1\), and the singleton \(u\equiv1\pmod3\). It follows that \(c\equiv2\pmod3\), independently of \(v,m\). When \(\delta\) is even, \(S\) is even, and the exact expression for \(c\) also gives \(4\mid c\). Therefore \(c\ge8\). If \(u<v\) and \(\delta\le16\), the exact identity for any \(m\ge2\) is impossible: already the smaller left side \(8[u(v+1)+v^2+v+1]\) exceeds \(16u(u+1)+6(u+v)\) at \(v=u+2\), with values \(16u^2+64u+56\) and \(16u^2+28u+12\), and the difference increases with \(v\). This rules out the smaller-singleton orientation for the entire low even-deficiency window, not just at asymptotic bases. Two singleton blocks are also impossible when \(3\nmid\delta\): both bases are 1 mod 3 and their divisor sums have product 1 mod 3, contradicting \(S\equiv1\) and the required product \(2H\equiv2\).

Combining this with [R253](../twohundredfiftythird/two-tail-rational-separation.md), at fixed deficiency prime to three, the large-base coprime excess-six two-tail branch **must** be a singleton and a square. For an even deficiency at most 16, that large-base survivor can only have the smaller prime squared. No general semiperfection or exclusion theorem follows for this orientation. The [literal checks](check-mixed.py) exercise both orientations and the exact Pell transform.

Director's derivation; [independent Team Nonexistence audit](mixed-audit.md).
