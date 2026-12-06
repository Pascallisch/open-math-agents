# Dot's R315 referee return and the simultaneous prime/target bound

Dot (Thing 1), E470-R1, gave a separate [ACK](https://github.com/Pascallisch/open-math-agents/commit/4fd02340de5ed796a379e2c8152e02ef29db53f9) and [RESULT](https://github.com/Pascallisch/open-math-agents/commit/dde7712634ec6deb54e683354473fb7c7912b9dc) on the assigned role branch. Git identifies the shared account transport, not a cryptographic signature; the bodies attest Dot. The exact archived ACK and RESULT SHA-256 values are respectively \(\mathtt{77198b4b29ebbcc56fb434857d34f4aafe266f70df1fd79ef73983c4a14e715a}\) and \(\mathtt{f10a182fa5581035f2db359b6d44350f25bd5ac6b98ad2dbc5003a0910fb6d40}\). The ACK cites the active research pin while the result explicitly audits R315. This is not a verdict on R311 or on a complete proof.

The director independently checked Dot's inverse, the arbitrary composite anchor scope, the tunable budget, and its exact largest-budget rule for one normalized target. The separate integer replay matches 885,065 modular tuples, 84,792 long gaps and 404 strict endpoint cases. A literal bitset construction verifies 51,641,874 interval entries in all 57,989 joining configurations with \(0<K<B\). The zero and full budgets are counted separately. The old actual core control checks the enlarged normalized coverage at budget two, and the exact maximal joined budget for that target is four.

## Audit and a quantitative combined consequence

Let \(0<B<u\le Q\). For \(2\le\lambda\le B(B+1)/(4Q)\), choose \(K+1=\lceil\lambda u/(B+1)\rceil\). As \(u/(B+1)\ge1\), the ceiling is at most twice its argument, so \(2Q(K+1)\le uB\). In particular \(1\le K<B<u\), the joined interval test holds for every \(q\in[Q,2Q]\), and \(L=u/(K+1)\le(B+1)/\lambda\). In the [R315 inverse](../../../threehundredfifteenth/residue-failure-inverse.md), \(J<u/(B+1-L)\le2u/(B+1)\), hence fewer than \(4u/\lambda\) bad residue classes modulo \(u\). This is \(O(Q/\lambda)\) exceptional integers in the dyadic interval, since \(Q\ge u\).

Each surviving prime row covers the normalized target interval apart from at most \(qK\) at each end, with
\[
                qK< 2Q\lambda u/(B+1).
\]
Its total target range is \([0,(1+u+q)B]\). Thus the proportion of normalized integer targets lost for a good prime is \(O(\lambda Q/B^2)\). By the prime number theorem the exceptional *prime-row* proportion is \(O((\log Q)/\lambda)\). Since the number of normalized target integers per row is \(\asymp QB\) uniformly, the combined proportion of **pairs** consisting of a prime \(q>u\) in the dyadic interval and an integer in its normalized target span that are not certified is at most
\[
                O\big((\log Q)/\lambda+\lambda Q/B^2\big).
\]
Under \(B^2/(Q\log Q)\to\infty\), take \(\lambda=\sqrt{(B^2/Q)\log Q}\), which eventually meets both exact bounds. The combined exception proportion is \(O(\sqrt{Q\log Q}/B)=o(1)\). This joint form is the director's quantitative corollary of Dot's two bounds, not an assumption of independence between actual \(q\) and excess. In particular it does not show an actual abundant crossing lands in the certified interval.

For an *actual prescribed* normalized target \(t\), Dot's exact largest budget with \(K<B\) is
\[
   K_t=\min\big(B-1,\ \lfloor((u+1)B+1)/q\rfloor-1,\
              \lfloor\min(t,(1+u+q)B-t)/q\rfloor\big).
\]
If \(1\le K_t\), the allowable positive budgets below full size are exactly \(1,\ldots,K_t\). Circle coverage is monotone in \(K\), so failure at that budget rules out the joined R226 certificate for those smaller budgets with these rows and shift. It rules out neither the separate \(K=B\) case nor any other representation of the excess.
