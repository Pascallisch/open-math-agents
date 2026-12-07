# A lower bound for the reduced abundancy denominator of comparable prime squares and fourth powers

Let \(R=\prod_{i=1}^t p_i^{h_i}>1\), with distinct primes, every \(h_i\in\{2,4\}\), and all bases in \([q,2q]\), \(q\ge83\). Put \(I(R)=\sigma(R)/R\) and \(B=R/\gcd(R,\sigma(R))\), its denominator in lowest terms. Write \(k=\Omega(B)\), counting multiplicities.

**Theorem.** At arbitrary rank and for every such product,
\[
                     2t\le105k,\qquad R\le B^{245}.
\]
No abundance, primitivity, target excess, or primality assumption on \(B\) is required.

## Proof

Allocate the prime occurrences of \(\gcd(R,\sigma(R))=R/B\) among the blocks \(\sigma(p_i^{h_i})\) that supply them. More precisely, for each target \(s=p_j\) choose any distribution of \(\min(h_j,v_s(\sigma(R)))\) occurrences among the rows, never using more than \(v_s(\sigma(p_i^{h_i}))\) in row \(i\). Let \(d_i\) be row \(i\)'s outgoing count, and \(b_i=h_i-d_i\). Each target occurrence is at least \(q\). For \(h=2,4\), \(\sigma(p^h)\le(p+1)^h\le(2q+1)^h<q^{h+1}\) since \(q>3^4\). Thus \(b_i\ge0\), and \(\sum b_i=k\). Independently, the incoming deficits \(h_j-\operatorname{indeg}(j)\) total \(k\).

Let \(u_i\) be the integer quotient of \(\sigma(p_i^{h_i})\) by the product of its allocated primes. Their product is \(BI(R)\), and \(B\le(2q)^k\). If \(b_i>0\), then \(u_i\ge q^{b_i}/2^{h_i-b_i}\). Multiplication, using \(\sum b_i=k\), gives
\[
 \prod_{i:\,b_i=0}u_i \le 2^{\sum_{i:\,b_i>0}h_i} I(R)
     \le16^k I(R),\qquad
 I(R)\le\prod_{n=\lceil q\rceil}^{\lfloor 2q\rfloor}\frac n{n-1}
 \le\frac{2q}{q-1}<3.
\]
Mark every short row \(b_i>0\), every full row with \(u_i>1\), and each fourth-power vertex with zero indegree. The first class has size at most \(k\); the third has size at most \(k/4\). All \(u_i\) are odd. If \(b\) is the size of the second class, \(3^b\le16^k I(R)<3^{1+11k/4}\), as \(16^4<3^{11}\). The integer \(F\) of distinct marked vertices is therefore \(<4k+1\), hence \(F\le4k\).

A prime target of a square row is \(1\bmod3\), and a prime target of a fourth-power row is \(1\bmod5\). In fact the respective divisor sums are \(\Phi_3(p)\) and \(\Phi_5(p)\), and the order of \(p\) modulo a target prime larger than 5 is 3 or 5. The donor cannot be its own target. At an unmarked square, its base is \(-1\bmod3\), since otherwise the factor 3 would remain in \(u_i=1\). At an unmarked fourth power, its base cannot be \(1\bmod5\), and it has a positive incoming count. It must therefore receive a square-row occurrence, so its base is \(1\bmod3\). If all four of its outgoing occurrences hit unmarked vertices, they must be squares because each target is \(1\bmod5\). Their product is \(+1\bmod3\), whereas the row itself is \(5\bmod3\). This contradicts \(u_i=1\). Each unmarked fourth power thus sends an occurrence to a marked vertex.

Let \(n_4,n_2\) count the unmarked vertices of the two heights. Marked vertices receive at most \(4F\) occurrences, so \(n_4\le4F\). Unmarked squares can receive only from fourth powers. These supply at most \(4(n_4+F)\) occurrences, of which at least \(n_4\) go to marked vertices. Therefore
\[
  2n_2-k\le3n_4+4F,\qquad
  t=n_2+n_4+F\le13F+k/2\le105k/2 .
\]
This covers zero-indegree unmarked squares and implies that \(k=0\) is impossible for \(R>1\). Since \(B\ge q^k\) and \(2q\le q^{7/6}\) for \(q\ge64\), \(R\le(2q)^{4t}\le q^{245k}\le B^{245}\).

## Consequences for the actual excess

Use the complete normalized row, strictly primitive odd abundant \(N=Kpuz\) and mixed-residue three-singleton hypotheses of the [first unabsorbed prime argument](../../../nonexistence/nonexistence-i-20261207/first-unabsorbed.md). In particular \(D=2K-\sigma(K)>0\), \(D\mid K\), \(45\mid D\), \(S=2K/D-1\to\infty\), \(A=(S+1)/2\), \(w=z-p=o(S)\); a miss of the actual \(E=\sigma(N)-2N\) gives \(p,u,z\sim3S\) and \(S<e=E/D\le(8/5+o(1))S\). Use a first unabsorbed prime \(q\ge83\) whose preceding deficiency powers \(P_{<}\) obey \(2P_{<}\le w\). Let \(H\) be the full part of \(K\) with primes below \(q\), \(R=K/H\). The exact denominator identity and deficiency imply
\[
 H=A_{<}P_{<}\le Aw/2,\quad
 B\mid A_{\ge}\sigma(H),\quad B<2AP_{<}\le Aw,\quad
 U=\sigma(N)/E=1+(S+1)puz/e\asymp S^3 .
\]
Here subscripts split \(A\) at \(q\); \(R\) consists of even-height blocks since \(\sigma(K)=DS\) is odd. Suppose its bases all lie in \([q,2q]\).

* Whenever every height of \(R\) is 2 or 4, the theorem gives \(N=HRpuz\ll S^3(Aw)^{246}=o(S^{495})\). Thus \(E=2N/(U-1)=o(N^{164/165})\) along this family. At \(w=O(\sqrt S)\) one obtains \(N=O(S^{372})\), \(E=O(N^{123/124})\). The exponents use the same actual \(N,E\) throughout. This imposes a power saving on this family even as its rank varies.
* In particular \(q^6\ge U\) forces all tail heights to be 2 or 4, since strict primitivity gives \(\sigma(p^h)<U\) for each full prime-power block. Then \(q^k\le B<Aw=o(U^{2/3})\le o(q^4)\), so eventually \(k\le3\) and \(t\le157\).

For any unitary divisor \(R\) of any abundant \(N\), \(\gcd(R,\sigma(R))=R/B\) divides both \(N\) and \(\sigma(N)\), hence divides \(E\). In particular for \(E=2,6,10,18\) and every tail with least prime above 5, \(B=R\). This observation does not require the three-singleton hypotheses.

The director derived the quantitative theorem and its core application. Nonexistence I independently checked both counts, the constants 105 and 245, the consequence \(t\le157\), the power savings at actual excess and the small-excess simplification. External referee review is pending. The estimate applies only to the stated height and spread profile. For heights 2 and 6 there is already a balanced residue graph consistent with the local constraints. [Earlier argument and countermodel](mixed-height-spread.md) · [Exact arithmetic checks](check-mixed-height.py)
