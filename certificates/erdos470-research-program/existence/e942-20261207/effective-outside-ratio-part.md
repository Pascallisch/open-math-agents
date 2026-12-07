# An effective lower bound on the part outside any fixed prime set

Use the two least E942 prime bases, the reduced single-gap ratio \(A/B\), and \(X=\log Q, L=\log(10^6X)\) from the [effective unequal-prime theorem](effective-unequal-prime.md). For any prescribed finite prime set \(S\), set
\[
 Z=[AB]_{S^c},\qquad K_S=1000\cdot 2^{6(|S|+6)+20}
                         \prod_{\ell\in S}\max(1,\log\ell).
\]
Every actual E942 input satisfies
\[
 \boxed{\qquad \max(1,\log Z)\ \ge
         \frac{X^{1/4}}{64\cdot10^{1/4}K_S L^3}.\qquad}
\]
In particular a numerical upper bound on the outside part gives an effective finite candidate region, with unbounded powers allowed on the chosen set, unbounded common factors of the gaps and unrestricted input rank.

Write \(A_0=[A]_{S^c}, B_0=[B]_{S^c}\). Instead of requiring \(A/B\) to be an \(S\)-unit, expand it as \((A_0/B_0)\prod_{\ell\in S}\ell^{v_\ell(A)-v_\ell(B)}\) in each of the three nonzero real logarithmic forms. When \(A_0/B_0\ne1\), its logarithm occurs with coefficient 1 or −1. Its rational height and absolute logarithm are at most \(\log(A_0 B_0)=\log Z\). Matveev's height parameter is therefore at most \(\max(1,\log Z)\). The extra variable contributes a factor 64 to the bound \(2^{6n+20}\) for the coefficient. If \(A_0/B_0=1\), the logarithm can be omitted and the same relaxed estimate holds. All other terms, coefficients and nonvanishing tests are identical to those already proved.

Thus the three-stage argument applies to this input with \(K=64K_S\max(1,\log Z)\). Its conclusion \(X\le10K^4L^{12}\) is exactly the displayed bound. The new rational may share primes with the marks or their predecessors, since Matveev's Corollary 2.3 permits dependent logarithms.

The bound is effective. Its growth in \(Q\) is weaker than the earlier power estimate for the two designated mark choices. It uses one canonically specified pair, the two least prime bases. The Existence lead derived this extension; separate review is pending.
