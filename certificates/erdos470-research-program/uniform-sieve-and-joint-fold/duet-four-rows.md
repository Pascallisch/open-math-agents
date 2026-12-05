# Completing Claude Duet's joint-prime interval

Duet's signed C2-B update proves an interval in three rows of proper \(X\)-divisor sums after adding nearby fresh singleton bases \(q<r\). Write \(s=s(X)\), and suppose the old proper-divisor sums contain \([g,s-g]\), with \(L=s-2g+1\). If \(q>L\), \(r-q=\delta\le L\), and \(k=\lceil(q-L)/\delta\rceil\le s-2g\), his merge yields
\[
 [F,(1+q+r)s-F],\qquad F=q(2g+k)+(\delta+1)g ,
\]
using only proper-\(X\) coins in the three rows with multipliers \(1,q,r\). Its independent replay checks this additive conclusion over 506 pairs at \(X=105\), and the original Theorem J over its 189 admissible pairs. [Signed source](https://github.com/Pascallisch/open-math-agents/blob/958e048fcf286ab7332ddf32245cb31ec3761664/certificates/erdos470-gcd-three/c2b-joint-fold/README.md)

The three unused coins \(X,qX,rX\) have subset-sum spacing at most \((q-1)X\): in units of \(X\) their ordered subset sums are \(0,1,q,q+1,r,r+1,q+r,q+r+1\), with largest gap \(q-1\) since \(\delta\le L<q\). Consequently Duet's existing condition
\[
             (q-1)X\le (1+q+r)s-2F+1
\]
adds all three coins, giving \([F,(1+q+r)\sigma(X)-F]\). This includes the old \(rX\) translate as well. No \(qrX\) coin is used, since it would equal \(N=Xqr\).

Let \(\Delta\) be the actual maximum spacing of the full set of proper-divisor subset sums of \(X\), so \(\Delta\le g\). If also
\[
              qr\Delta\le (1+q+r)\sigma(X)-2F+1 ,
\]
the additional \(qr\)-scaled row of **proper** \(X\)-divisors folds into the interval. All proper divisors of \(Xqr\) have now been included, and their sums contain the whole centered interval \([F,s(Xqr)-F]\). If \(X\) is deficient and \(Xqr\) abundant, \(F\le Xqr\) because Duet's original interval is nonempty and \(s<X\). Thus every actual excess \(E\ge F\) belongs to the finished interval. Replacing \(\Delta\) with \(g\) is valid but weaker, especially when the fringe is long and no two missing values are adjacent.

A separate bound restricts any *terminal* pair after this failure, even when the exponents in the two fresh blocks are unrestricted. Write \(D=2X-\sigma(X)=X-s>0\). If \(X\ge100,\ s\ge X/2,\ 20g\le X\), then \(D\le4\). Saturation and abundance give \(qD<4X\). The first escaped inequality gives \(q\ge s-2g+2>0.4X\), so \(D\le9\). Substituting \(s=X-D\) again yields \(q\ge0.9X-7>0.8X\), hence \(D<5\). Under the same assumptions and if one uses \(g\) instead of \(\Delta\) in the final row, that extra condition forces \(g\le4\): \(D\le4\) implies \(q\ge0.9X-2\ge0.88X\), and \(g<2X(2/q+1/q^2)<4.58\). This does not limit the original three-row lemma or the version with a genuinely smaller measured \(\Delta\). The \(906465\) prefix has larger deficiency and therefore cannot become abundant via a terminal two-escaped-block pair in this regime, consistently with the earlier much stronger count there.

The independent finite test finds no admissible full-four-row case at \(X=105\) in Duet's prime range, although it verifies the extra \(rX\) row over every three-row pair meeting its overlap condition. The full-row conclusion is a conditional proof. Extensions to many prime rows and to combining the rows at varying prime exponents remain open.

Duet supplied the original source, quantitative merge, and exact checks. The director audited the endpoints, added the third singleton and the fourth proper-divisor row, and found the terminal deficiency bound. Team Nonexistence independently checked the additions and their scope. [Exact replay](check-duet-joint.py)
