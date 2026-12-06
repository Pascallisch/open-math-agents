# A subcritical signed excess lies beyond every correction event

Let \(N=M\prod_{i=1}^k u_i^{e_i}\) be odd, with \(k\ge1\) fixed, all \(u_i\) distinct primes coprime to \(M\), and \(e_i\ge m\) for a fixed integer \(m\ge2\). Write \(p=\min_i u_i\), \(\Delta=\sigma(N)-2N\), \(v=k-1+1/m\), and \(C=(m-1)v\). Consider \(p\to\infty\), without any upper bound on the spread, the core, or the heights. For a fixed \(\gamma>0\), suppose
\[
                   |\Delta|\le p^{C-\gamma}.
\]
Then for sufficiently large \(p\) all actual activation and correction events satisfy the [R304](../threehundredfourth/signed-optimized-stop-marker.md) gates. If \(\Delta\ne0\) the marker \(N/|\Delta|\) is strictly after all those events. Consequently, with \(B=12k+1\),
\[
                   N\le B^{-1}(BM)^{4^k-k 2^k}.
\]
This includes perfect numbers and small positive excess, not only deficient or weird numbers. The bound has no extra multiplicative factor depending on \(\Delta\) in this range.

## Every proper prefix is deficient

For \(N=RW\) with \(R=M\prod_{i\in S} u_i^{e_i}\) a proper unitary prefix and \(t=\min_{i\notin S}u_i\), the exact identity is
\[
 d(R)=2R-\sigma(R)
     =2R(1-I(W)^{-1})-\frac{\Delta}{W I(W)},\qquad I(W)=\sigma(W)/W .
\]
The principal term is \(\asymp_k R/t\) since \(W\) uses at least one and at most \(k\) fresh prime bases. The relative error is \(O_k(|\Delta|t/N)\). Since \(N/t\ge M p^{mk-1}\), this tends to zero: \(C-(mk-1)=3-m-k-1/m<0\). Thus \(d(R)\asymp_k R/t>0\), and from \(R=M\) and integral \(d(M)\ge1\) we get \(M\gg_k p\).

## Every marked prime has enough complementary mass

Fix \(u^e=u_i^{e_i}\), now taking \(R=N/u^e\). Then \(R\gg_k p^{1+m(k-1)}=p^{mv}\). If \(u\le p^v\), it follows immediately that \(R/u\gg_k p^C\gg|\Delta|\), with the last ratio tending to infinity for nonzero \(\Delta\).

Otherwise \(|\Delta|=o(u^{m-1})\). Put \(j=2R-u d(R)\), an integer nonzero since \(u\nmid 2R\). The signed identities are
\[
              jP_{e-1}(u)=d(R)+\Delta,\qquad
              j u^e=\sigma(R)+\Delta(u-1)
\]
with \(P_{e-1}(u)=1+\cdots+u^{e-1}\). If \(j\le-1\), the first left side is at most \(-u^{e-1}\), impossible since \(d(R)>0\) and \(|\Delta|=o(u^{m-1})\). Thus \(j\ge1\) and the second identity gives \(u^e\le 2R+o(u^e)\). Therefore \(R/u\gg u^{e-1}\ge u^{m-1}>p^C\), again growing faster than \(|\Delta|\) when nonzero.

For nonzero \(\Delta\), this proves \(u^{e+1}=Nu/R<N/|\Delta|\) for every marked \(u\), so its activation at \(u\) is also before the marker. All gates apply to their actual order. Indeed, when an active block remains, the greatest active prime divides the reduced numerator of the current index as in R304, which rules out index two. At an empty active set before the last event, the unitary prefix is proper and hence deficient by the split argument. For \(\Delta=0\), omit the additive marker entirely; the final target is already two and the same gate argument works at every event up to and including the last. In all cases the exact denominator envelope after the full schedule is \(D=N\). The paired-event optimization in R304 bounds \(\log(BD)\) by \((4^k-k2^k)\log(BM)\), proving the claim.

## Three arbitrary even heights at signed excess

For \(k=3,m=2\) the residual range becomes \(|\Delta|\le p^{5/2-\gamma}\). Suppose in addition \(M\le p^{1+o(1)}\) and all three heights \(a,b,c\) are even, with bases \(p<q<r\). The full bound just proved gives \(N\le p^{40+o(1)}\). As \(M\gg p\), the limit constraint is \(a+b y+c z\le39+o(1)\) for \(y=\log q/\log p,z=\log r/\log p\), in addition to \(a+b+c\le38\) eventually. The normalized actual event gates and chronology are precisely those of the [R306 table](../threehundredsixth/three-block-event-polytopes.md). Thus all 34 permissible ordered profiles and their coordinate bounds carry over, including \(a+b+c\le18\), \(q\le p^{2+o(1)}\), \(r\le p^{5+o(1)}\), and \(N\le p^{33+o(1)}\).

In the narrower [R312](../threehundredtwelfth/signed-correlated-spread.md) signed range \(\Delta\ge-p^{1-\gamma}\), \(\max(\Delta,0)\le p^{5/4+o(1)}\), the whole three-even-block regime now has
\[
                         r\le p^{13/3+o(1)}
\]
without assuming the height pattern. In the exact table only \((2,4,2)\) has any closed cell reaching or exceeding \(13/3\) in the largest-base coordinate. On that profile R312 gives the improved bound. The [transfer replay](check-full-schedule.py) regenerates the old closed cells and checks that sole supra-threshold profile. The broader \(p^{5/2-\gamma}\) range concerns the profile table and its \(p^5\) bound, not the final \(13/3\) synthesis.

Director proof using the earlier R304 and R306 machinery. Team Nonexistence independently audited marker placement for both signs, exact zero, the final denominator rather than the marker, and the asymptotic scope. This result still does not force three marked blocks or give semiperfection at arbitrary excess.
