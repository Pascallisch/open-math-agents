# Two fixed powers, all proper divisors and exterior primes

## Audit of the two fixed powers and reserve constructions

For distinct odd primes \(u,v\) the earlier proportional rectangle supplies proper divisors of \(H=u^av^b\) whose sums include \([C,U]\), \(U=\lfloor\delta H\rfloor\), eventually in both exponents. If \(C(p+1)\le U+1\), successive disjoint proper rows at powers of \(p\) extend the upper endpoint to \(U\sigma(p^e)\). In row \(j\) the previous width is at least \(p^{j-1}(U-C+1)\ge p^j C\), encompassing the largest spacing in the certified offsets \(p^j(\{0\}\cup[C,U])\). If \(N=HM\) is primitive abundant, let \(Q=\min(u^a,v^b)\), and write \(t^f\) for the other selected power. The exact identity \(E(N)=tE(N/t)+\sigma(Q)\sigma(M)\) gives \(E(N)<(3/2)Q\sigma(M)\). Eventually \(U>(3/2)Q\) as \(H/Q\) grows. The finite low exceptions are precisely the possible unrestricted additive holes below \(C\). This verifies Team Nonexistence's stated exterior-prime alternative, including unbalanced powers. The positive controls \(7425,78975\) and nonprimitive control \(4725\) distinguish its deletion hypothesis. [Manuscript](two-fixed-powers-exterior-gap.md) · [Independent exact checks](two-fixed-exterior-audit.txt)

The companion reserve theorem uses \(I(M_0)<2-2/q\), the asymptotic Mertens sum over \([Q^{1/4},Q^{3/4}]\), and the prime number theorem over fixed-ratio intervals. At the tuned crossing the overshoot is less than the loss from deleting one occurrence of any prime, including \(q\) because \(E(N)<M<\sigma(M)\). The alternative deletion packet \(r=\sigma(C)\) certifies semiperfection. For a finite menu of at least two primes with saturated index below 2, simultaneous recurrence makes the selected full powers asymptotically equal. A truncated grid of two bases has a bounded fringe by the disjoint Birch columns and has total mass \(\gg Q_{\min}\log Q_{\min}\); its folded middle reaches \(E(N)\) and both required targets after deletion of one \(q\). The \(q-1\) distinct units \(1,r,\ldots,r^{q-2}\) supply every residue modulo \(q\) and permit an actual complement among the proper \(M_q\)-divisors. These arguments justify the simultaneous minimum-reserve limit \(2/q^2\) and maximum limit \(1/q\). Independent bitsets from the proper-divisor lists give the four published minima \(109544,234722,1406,222\). [Reserve manuscript](unbounded-prime-row-reserves.md) · [Birch's primary paper](https://doi.org/10.1017/S0305004100034150)

## A stronger fold using the full proper-divisor list

Let \(H=3^a5^b\), \(a\ge3,b\ge2\), and \(J=\{2,7,11,22\}\). Write \(A(W)\) for the subset sums of the distinct proper divisors of \(W\), including zero, and \(s(W)=\sigma(W)-W\). The known starting rectangle has exactly the holes \(J\cup(s(H)-J)\). In the restricted rows from proper \(H\)-divisors the old coefficient \(2p\le s(H)\sigma(R)-45\) is valid. At an overlap \(g=s(H)\sigma(R)-2p\ge22\), the join still works if \(g\notin J+J\), since a shared missing bit in the adjacent translates would give \(g=j+j'\). At \(H=675\) the latter adds \(263,269,271\), while the restricted bag at \(277\) has a real middle hole. The full bag removes that hole. [Earlier finite rectangle and source comparison](fixed-support-review.md) · [Restricted and full tests](two-fixed-exterior-audit.py)

**Full fold.** Suppose a deficient prefix \(W=HR\) has \(F=s(W)\) and its only possible missing sums are \(J\cup(F-J)\). Every fresh prime \(p\le F-45\), raised to any positive exponent, preserves this property with the new full proper sum.

Indeed \(W\ge675\) and \(F/W\ge565/675\), by monotonicity of abundancy along multiples. Hence \(W\le3(F-45)/2\), and \(W\le pF\). Put \(A=A(W)\). All gaps between consecutive sums of \(A\) have length at most 2. The possible missing positions are pairwise at distance at least 4. To attach row \(j\), use the fresh coins \(Wp^{j-1}\) and \(p^j d\) for all proper \(d\mid W\). The normalized offsets include
\[
 O=pA\ \cup\ (W+pA).
\]
This set is symmetric about \((pF+W)/2\). When \(2p\le F-45\), each translate has gaps at most \(2p\), and their hulls overlap. Hence the gaps in \(O\) are at most \(F-45\).

For \((F-45)/2<p\le F-45\) we have \(p<W<3p\) and \(W-p<F-45\). It suffices by symmetry and the overlapping hulls to fill gaps on \([0,pF]\). At any missing digit \(h\) of \(A\), \(h\ge2\), and the adjacent digits are present. If \(p<W<2p\), insert \(W+(h-2)p,W+(h-1)p\) between \((h-1)p,(h+1)p\). If \(2p<W<3p\) and \(h\ge3\), insert \(W+(h-3)p,W+(h-2)p\). All the indicated digits are present by separation. At \(h=2\) in this second case just \(W\) is needed; the two subgaps are \(W-p\) and \(3p-W\). In all cases the spacing is at most \(\max(p,W-p)\le F-45\). Equality \(W=2p\) cannot occur for this fresh odd prime.

Before row \(j\) the central interval in \(A(Wp^{j-1})\) has length \(s(Wp^{j-1})-45\ge p^{j-1}(F-45)\). All translates by \(p^{j-1}O\) thus join. Its endpoints are 0 and \(p^{j-1}(pF+W)\), precisely the total weight of the coins in this row. The enlarged center runs from 23 through \(s(Wp^j)-23\); all previously available low sums persist, and the full list is symmetric. This proves the invariant by induction on \(j\).

For a primitive weird \(N=HM\), every proper prefix is deficient. Either \(E(N)\in J\), or the first failing prime satisfies
\[
             p>s(HR)-45=s(H)\sigma(R)+H s(R)-45
\]
where \(R\) is the product of all earlier full exterior powers. If every prime joined, any \(E\ge23\) would lie in the full proper center, since \(s(N)-E=N\ge23\), and any smaller nonexceptional \(E\) is already a known sum. Its complementary summands represent \(N\). If \(E\) is odd it can only be 7 or 11 in the exceptional alternative and \(N\) must be a square. If \(E\) is even the only alternatives are 2 and 22.

The numeric offset 45 is sharp for this all-\(p\) fold. At \(H=675\), \(F=565\), all 94 eligible primes through 520 preserve the full center, and \(p=521=F-44\) misses \(543=F-22=p+22<W\). The next prime, 523, still joins. Repeated powers and a second exterior prime have additional exact full-list controls. Universally, if \(p>F-2\), \(F-2\) remains missing at the original deficient \(H\), since all added coins are \(H\) or at least \(p\), and \(F-2\) is the reflection of the original missing 2.

## Combining the sharpened fold with the director's common-divisor argument

If \(3\mid\sigma(H)\) or \(5\mid\sigma(H)\), every coprime extension of \(H\) has excess divisible by 3 or 5, respectively. Neither divides an element of \(J\). Thus for any weird multiple with these exact base exponents, every successful prefix is deficient, since a perfect prefix or an abundant prefix with represented excess would make its multiples semiperfect. The same factor-one prime conclusion holds at arbitrary rank, including imprimitive odd weird numbers. Here \(3\mid\sigma(H)\) exactly when \(b\) is odd, and \(5\mid\sigma(H)\) exactly when \(a\equiv3\bmod4\).

In particular, let \(j\ge1\), \(4\cdot5^{j-1}\mid a+1\), \(2\cdot3^{j-1}\mid b+1\), and \(g=15^j\). Lifting the exponent at \(3^4-1=80\) and \(5^2-1=24\) gives \(g\mid H,\sigma(H)\). This persists at every coprime prefix. At the last successfully processed \(W\), write \(d=2W-\sigma(W)\ge g\). Every one of its \(t\) remaining primes exceeds \(s(W)-45\), and abundance implies \(d/(2W)<\sum_{p\mid N/W}1/p\). Hence
\[
 t>\frac{d(W-d-45)}{2W}.
\]
Since \(d/W\le 1-565/675\), the function \(x(W-x-45)\) increases throughout \([g,d]\) for \(W\ge675\). The exponent conditions and \(b\ge2\) imply \(a,b\ge2j+1\), so \(W\ge H\ge15g^2>g(g+45)\). It follows that \(t>(g-1)/2\). Thus at least \((15^j+1)/2\) exterior primes exceed \(s(H)-45\). This uses the director's common-divisor and reciprocal-budget method with the full fold above. [Director's general theorem](common-divisor-gap.md) · [Exact example thresholds](two-fixed-exterior-audit.txt)
