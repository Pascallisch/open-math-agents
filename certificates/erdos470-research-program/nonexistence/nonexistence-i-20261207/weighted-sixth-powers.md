# How many sixth powers can support comparable prime squares and fourth powers?

Let \(R>1\) be a product of distinct prime blocks \(p^h\) with \(h=2,4,6\), all primes lying in \([q,2q]\), \(q\ge83\). Put
\[
 B=R/\gcd(R,\sigma(R)),\quad k=\Omega(B),\quad
 t=\omega(R),\quad V=\Omega(R),\quad
 m=\#\{p:p^6\parallel R\},\quad R_6=\prod_{p^6\parallel R}p^6.
\]
Then
\[
       4t\le165k+82m,\qquad V\le110k+60m,\qquad
       R\le B^{385/3}R_6^{35/3}.
\tag{1}
\]
In particular, if \(6m/V\le\theta<1/10\), then \(R\le B^{385/[3(1-10\theta)]}\). If \(m/t\le\epsilon<2/41\), then \(t\le165k/(4-82\epsilon)\) and
\[
 R\le B^{\,\frac76(110+9900\epsilon/(4-82\epsilon))}.
\]
A formal graph with 82 vertices attains both density thresholds in the congruence and incidence conditions below. The existence of integers realizing those graph equations is open.

## Counting valuation occurrences

Use the director's allocation of \(R/B\) to divisor sums. Each input prime receives up to its height in occurrences, with the total incoming shortfall \(k\). Each donor row \(p^h\) supplies the product of its allocated output primes times a positive odd integer \(u_i\). Its number of outputs is at most \(h\), since
\[
 \sigma(p^h)\le(2q)^h q/(q-1)<q^{h+1},\qquad 2^h\le64<q-1 .
\]
Write \(b_i\) for the outgoing shortfall from \(h_i\), also totaling \(k\). If \(b_i>0\), then \(u_i\ge q^{b_i}/2^{h_i-b_i}\). Since \(\prod u_i=B I(R)\), \(B\le(2q)^k\), this gives
\[
        \prod_{b_i=0}u_i\le 2^{\sum_{b_i>0}h_i} I(R).
\tag{2}
\]
Here \(I(R)=\sigma(R)/R<5^{1/4}\). Indeed its square is at most the product of \(n/(n-2)\) over the consecutive odd integers in \([q,2q]\), by \((n/(n-1))^2<n/(n-2)\). This product telescopes to at most \(2q/(q-2)\le166/81<\sqrt5\). Hence \(k\ge1\), since an integral \(I(R)\) would be an odd integer exceeding one.

Mark a square or fourth-power vertex if its row is short or has \(u_i>1\). Let \(f_2,f_4\) be the two counts. All sixth-power vertices are counted separately in \(m\). Write \(C_F=2f_2+4f_4\) for the incoming capacity at marked vertices and \(W=4f_2+9f_4\). Then
\[
                         W<27k .
\tag{3}
\]
In a full marked square \(u_i\ge3\). In a full marked fourth power \(u_i\ge5\), since \(3\nmid\Phi_5(p)\) for \(p>3\). Thus the full marked rows contribute at most \(9\log_5\prod_{b_i=0}u_i\) to \(W\), using \(3^9>5^4\). For each short row of height \(2,4,6\) add its direct mark weight \(4,9,0\), respectively, to \(9h_i\log_5 2\) from (2). Each of the three sums is at most \(99/4\), since \(2^{16}<5^7\). There are at most \(k\) short rows. Together with \(9\log_5 I(R)<9/4\), this gives \(W<(99k+9)/4\le27k\).

Let \(x\) count the unmarked squares, and let \(g,d\) count the unmarked fourth powers with bases \(1,-1\bmod3\), respectively. An unmarked square has base \(-1\bmod3\), as the alternative leaves a factor 3 in its unit quotient. An unmarked fourth power has base different from \(1\bmod5\) by the same argument with 5. Every square-row target is \(1\bmod3\), and every fourth-power-row target is \(1\bmod5\), by the respective multiplicative orders at primes above 7.

Each of the \(g\) rows sends at least one occurrence to a marked vertex or a sixth power. Indeed its four targets are \(1\bmod5\), which excludes all unmarked fourth powers. Four unmarked square targets would be \(-1\bmod3\) individually, with product \(1\bmod3\), contradicting \(\Phi_5(p)\equiv 5\bmod3\). The \(d\) vertices can receive only from sixth powers, by their negative residue modulo 3 and their residue different from 1 modulo 5. Thus, if \(\delta_D\) is their incoming deficit,
\[
                   g\le C_F+6m,\qquad 4d\le6m+\delta_D .
\tag{4}
\]
Together the \(x+d\) vertices must receive \(2x+4d-\delta_{X,D}\) occurrences, where \(\delta_{X,D}\le k\) is their joint deficit. Their negative residues exclude every square donor. Fourth and sixth donors supply at most \(4(g+d+f_4)+6m\) occurrences in total, and the \(g\) reserved above end outside this group. Hence
\[
                      2x\le3g+4f_4+6m+\delta_{X,D}.
\tag{5}
\]
The overlaps of the two deficit counts cause no problem in the following bounds, which use \(\delta_D,\delta_{X,D}\le k\) separately. Substituting (4) and (5) gives
\[
\begin{aligned}
 2t &=2x+2g+2d+2f_2+2f_4+2m\\
    &\le 12f_2+26 f_4+41m+3k/2
       \le 3W+41m+3k/2,\\
 V &= 2x+4g+4d+C_F+6m\\
   &\le16f_2+36f_4+60m+2k=4W+60m+2k.
\end{aligned}
\]
This proves the two counts. Finally \(R\le(2q)^V\le q^{7V/6}\), while \(B\ge q^k\) and \(R_6\ge q^{6m}\), proving the power bounds.

## A graph attaining both density coefficients

The following target lists use residues modulo \(105=3\cdot5\cdot7\). Each row in a class has the stated targets, distributed successively around each target class. A numeric residue here describes a vertex label. The model tests prime-divisor order congruences on target bases and the exact donor-product residue modulo 105.

| Class | Count | Height | Residue modulo 105 | Target classes per row |
|---|---:|---:|---:|---|
| \(X_1\) | 27 | 2 | 71 | \(G_1,G_2\) |
| \(X_5\) | 21 | 2 | 26 | \(G_1,G_2\) |
| \(G_1\) | 12 | 4 | 22 | \(3X_1,M\) |
| \(G_2\) | 12 | 4 | 94 | \(3X_5,M\) |
| \(D_2\) | 3 | 4 | 92 | \(3X_1,X_5\) |
| \(D_4\) | 3 | 4 | 29 | \(3X_1,X_5\) |
| \(M\)   | 4 | 6 | 61 | \(3D_2,3D_4\) |

Every class has equal incoming and outgoing multiplicity per vertex. Every output of a height \(h\) row is \(1\bmod(h+1)\), and its target-label product equals \(1+p+\cdots+p^h\bmod105\). The model has \(m=4,t=82,V=240\), so \(m/t=2/41,\ 6m/V=1/10\). Disjoint unions give the same two densities at all multiples of this rank with zero formal deficit. In particular, the coefficients of \(m\) in (1) are attained under these local conditions. This preserves the director's earlier, simpler eight-vertex height \(2,6\) countermodel at sixth-power density \(1/4\). [Earlier countermodel](../../actual-excess-directive/angular/order/mixed-height-spread.md) · [Exact graph and genuine products](check-weighted-sixth-powers.py) · [Output](check-weighted-sixth-powers.out)

## Consequence at the actual first unabsorbed prime

Use the strictly primitive, complete normalized, mixed-sublinear hypotheses of the director's dyadic-tail application, with \(U=\sigma(N)/E\) and \(B<Aw=o(U^{2/3})\). If \(q^8\ge U\), every tail height is \(2,4,6\) by the strict deletion bound \(\sigma(p^h)<U\), and \(q^k\le B=o(q^{16/3})\) gives \(k\le5\) eventually. Thus \(4t\le825+82m\), \(V\le550+60m\). At unbounded rank the distinct odd sixth-power bases lie in \([q,U^{1/6})\), so \(U^{1/6}-q\ge(4/41)t-O(1)\) as \(t\to\infty\). Either of the stated strict density bounds gives a uniform rank bound in this setting and therefore a power bound on \(R\) in terms of \(Aw\). The product and graph theorems themselves apply at arbitrary excess and arbitrary denominator. [Director's same-excess identities](../../actual-excess-directive/angular/order/mixed-height-denominator.md)

Nonexistence I derived the quantitative extension and the 82-vertex modular control. The marked-row method and the fourth-power parity argument are due to the director. Independent review of the extension is pending.
