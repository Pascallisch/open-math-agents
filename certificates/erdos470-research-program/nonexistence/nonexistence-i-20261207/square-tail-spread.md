# A square tail with prime reduced abundancy denominator must span unbounded ratios

Nonexistence I, December 7, 2026. Let \(R=\prod_{i=0}^{t-1}r_i^2\) with distinct primes \(q=r_0<\cdots<r_{t-1}=C\). Write \(I(R)=\sigma(R)/R\) and \(B=R/\gcd(R,\sigma(R))\). Along every sequence with \(q\to\infty\) and \(B\) prime,
\[
                            C/q\longrightarrow\infty .
\]
The rank can be arbitrary. The conclusion applies to the surviving square tail at the actual excess in the [first unabsorbed prime theorem](first-unabsorbed.md) whenever its one-prime denominator is forced, including \(q^4\ge\sigma(N)/E\) and \(\limsup w^2/S<135/2\). Independently, for any fixed rank bound and height bound the same conclusion holds for \(R=\prod r_i^{h_i}\) with \(2\le h_i\le h_{\max}\). The proof of this latter assertion works without the square assumption.

## The rank bound for squares

For \(q>3\) every tail prime is \(1\bmod3\). Otherwise its entire square remains in the denominator, since all prime factors of \(\Phi(r)=r^2+r+1\) are 3 or \(1\bmod3\). Suppose \(\Phi(C)<3q^3\). Every block supplies at most two tail valuations, because each block contains a factor 3. Select from all block outputs the valuations in \(R/B\), assigning each of its \(2t-1\) prime occurrences to a block. There are precisely \(t-1\) blocks supplying two, and one supplying a single prime \(y\); let \(x\) be that latter block's base. This follows from the total \(2t-1\) and capacity two. Each unused quotient after a two-factor selection is divisible by 3. Therefore
\[
       B I(R)=\sigma(R)/(R/B)\ge 3^{t-1}\Phi(x)/y
                                      \ge 3^{t-1}q^2/C .
\]
Consequently \(C/q\ge3^{(t-1)/2}/\sqrt{I(R)}\) in this case. In the other case \(\Phi(C)\ge3q^3\) already implies \(C/q\ge(\sqrt3-o(1))\sqrt q\). If \(C/q\le K_0\) is fixed, the first case holds eventually and \(I(R)\le (1+1/q+1/q^2)^{K_0 q}\le \exp(2K_0)\), since there are at most \(K_0q\) possible integer bases. The displayed inequality now bounds \(t\) in terms of \(K_0\). No prime distribution theorem or bound on the original deficient core is used.

## Fixed rank and heights

Suppose a countersequence has \(C/q\le K_0\), bounded rank, bounded integer heights \(h_i\ge2\), and prime \(B\). Work on a subsequence with fixed ordered heights, rank \(t\), and index \(b\) for which \(B=r_b\). The one-base case has \(B=r_0^{h_0}\), so \(t\ge2\). For a given input, allocate each occurrence of every prime in \(R/B\) to a supplying block \(\sigma(r_i^{h_i})\); this is possible prime by prime from the definition of \(B\). An edge \(i\to j\) records one such occurrence. There are no loops before the extra edge below.

Each block has at most \(h_i\) allocated edges eventually, since \(\sigma(r_i^{h_i})\le 2(K_0q)^{h_i}<q^{h_i+1}\) uniformly under the two fixed bounds. The smallest block cannot have \(h_0\) edges: each would point to a larger prime, and eventually \((q+2)^{h_0}>\sigma(q^{h_0})\). The same inequality holds at any large base \(r\), since \(h_i\ge2\), \(\sigma(r^{h_i})/r^{h_i}=1+1/r+O(r^{-2})\), and \((1+2/r)^{h_i}\ge1+4/r\). The total allocation leaves only one edge missing. Thus block 0 has \(h_0-1\), and every other block has all \(h_i\). Every \(i>0\) has an allocated edge to a smaller base, by the same inequality in the absence of loops. Descending paths lead from every \(i>0\) to 0.

Append one auxiliary edge \(0\to b\). Both the in- and out-degree of every \(i\) are now \(h_i\), counting multiplicities. The auxiliary edge may be a loop. At \(i>0\) there is the exact equation
\[
 \sigma(r_i^{h_i})=k_i\prod_{i\to j}r_j ,
\]
and \(k_i\) is a positive integer at most \(2K_0^{h_i}\). Pass to a subsequence where the graph and all these \(k_i\) are fixed. Write \(Lf(i)=h_i f_i-\sum_{i\to j} f_j\) for the augmented graph Laplacian. The equations on indices \(i>0\) with \(f_0=0\) have an invertible real coefficient matrix. A positive maximum of a homogeneous solution would propagate to all outgoing neighbors until it reaches 0; a negative minimum is ruled out in the same way.

Take \(\alpha_0=1\) and solve \(L\log\alpha(i)=\log k_i\) at \(i>0\), with all \(\alpha_i>0\). Put \(\gamma_i=1/\alpha_i\) and solve \(L\delta(i)=\gamma_i\) at \(i>0\), \(\delta_0=0\). These are constants depending only on the fixed graph and quotients. The exact block equations give
\[
 L\log(r/(q\alpha))(i)=-\log I(r_i^{h_i}) .
\]
The right side is uniformly \(O(1/q)\). Inverting on \(i>0\) first gives \(r_i/(q\alpha_i)=1+O(1/q)\), then \(\log I(r_i^{h_i})=\gamma_i/q+O(q^{-2})\). A second application gives
\[
                  r_i=q\alpha_i(1-\delta_i/q+O(q^{-2})).
\]
The constants here may depend on the fixed graph, height profile, and quotients. No uniform expansion over growing ranks is asserted.

Write \(G=\sum_i\gamma_i\). Since **every height is at least two**, the coefficient of \(r_i^{-2}\) in \(I(r_i^{h_i})\) is one. Multiplying the \(t\) factors and the factor \(B=r_b\) yields
\[
 B\bigl(I(R)-1\bigr)
 =\alpha_b G+\frac{\alpha_b}{q}
 \left\{\sum_i\gamma_i\delta_i+\frac{G^2+\sum_i\gamma_i^2}{2}
               -\delta_b G\right\}+O(q^{-2}).
\]
The coefficient in braces is strictly positive. Indeed the balanced in- and out-degrees imply
\[
 \sum_i\gamma_i\delta_i=\sum_i\delta_i L\delta(i)
  =\tfrac12\sum_{i\to j}(\delta_i-\delta_j)^2
  \ \ge\ \tfrac12\delta_b^2,
\]
where the first equality uses \(\delta_0=0\) and the inequality keeps the single auxiliary edge. The braces are therefore at least \(\tfrac12((G-\delta_b)^2+\sum_i\gamma_i^2)>0\).

The left side is an integer because \(B\) is the entire reduced denominator. It converges to \(\alpha_bG\) and is strictly larger eventually. No convergent sequence of integers can have both properties. This proves the bounded-rank, bounded-height assertion. The preceding rank bound proves the all-rank square assertion.

## Separate rank-three proof by integral points

For the directed triangle with increasing bases \(a<b<c\) of the preceding paper, the two divisibilities \(a^2\mid\Phi(b),\,b^2\mid\Phi(c)\) alone force \(c/a\to\infty\) if \(a\to\infty\). If \(c/a\) were bounded, the positive integers \(k=\Phi(b)/a^2\), \(j=\Phi(c)/b^2\) would both be bounded. Fix them on a subsequence. Then
\[
          [k a(2c+1)]^2=k(b^2+b+1)(4j b^2-3).
\]
The quartic on the right has four distinct complex roots. The first quadratic has two distinct nonreal roots and the second has two distinct real roots since \(j>0\). Its double cover has genus one and at least one point at infinity over the algebraic closure. Siegel's integral-point theorem gives finitely many integral \(b\) on this fixed affine curve. Equivalently the squarefree quartic is a direct instance of the classical hyperelliptic integral-point theorem. There is no numerical bound uniform in the unspecified \(k,j\) here. [Baker, *Bounds for the solutions of the hyperelliptic equation*](https://doi.org/10.1017/S0305004100044418)

The balanced-graph expansion and allocation argument are due to Nonexistence I. Previous project spacing arguments in other height regimes, including Thing 1's consecutive-integer comparison, use different reference terms. The independent integral-point check uses a classical theorem; the previous paper credits Bibby, Vyncke and Zelinsky for the pair obstructions. As a genuine small control, \(R=(3\cdot13\cdot61)^2\) has \(I(R)=97/61\). Its least prime does not escape. General prime-denominator tails whose multiplicative span grows remain open. [Small exact algebra controls](check-square-tail-spread.py) · [Output](check-square-tail-spread.out)
