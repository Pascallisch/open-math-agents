# Three-base d=2 repair-order audit

In the certified G=3 lattice subclass let normalized m be odd, S=2m-2, and p<q<r be fresh bases at a d=2 first failure. For p=2m-1 every pair is deficient even at saturation. At q>=2m+3, the saturated index of Mp^infinity q^infinity divided by 2 is at most 1-3/[4m(m+1)], so abundance with r forces r<4m(m+1)/3<S sigma(p)+1. At q=2m+1 the saturated deficit is 1/(4m²), giving r<4m², which fits S sigma(p^a)+1 for a>=2. If a=1, retaining the actual singleton p factor yields the larger deficit 1/[m(2m-1)] even after saturating q, so r<m(2m-1)<S sigma(p)+1. If q is in the inherited repair band, p and r fold around q and the first-crossing lemma applies to any q exponent.

More generally there is a checkable sufficient condition using the actual finite pair deficit. Put Z=S sigma(p^a), n=2m p^a q^b and D_pq=n-Z sigma(q^b). If D_pq>0 and (Z+1)D_pq>=n, abundance of Mp^a q^b r^c implies rD_pq<n by saturation, hence r<Z+1. If additionally p<=S+1 and q is in the repair band, the p then r rows fold and q serves as the repair coin. The prefix Mp^a r^c is deficient in any hypothetical weird candidate by the previously certified two-base theorem, so the crossing argument applies. This tests the actual finite q exponent and can work when replacing q by its saturated index is inconclusive.

When F<=m-10, every q in [m+2,2m+7] is in the G=3,d=2 repair band [F+3,3m-3-F]. The remaining obligation for this order is to handle a larger q, p>S+1, or an actual finite deficit D_pq/n<1/(Z+1); none is excluded by this lemma alone. The result is conditional on the certified precursor, lattice and two-base results, and does not close unrestricted odd weird numbers.

## Extended repaired digits and the H<=0 branch

For general G,d, let a fresh repair prime q lie in [G(d-1)+F,G(m-d+1)-F]. Besides repairing the old compressed seam through S=2m-d, it extends the represented digits to
T=S+floor((q-F)/G).
For S+1<=x<=T, the residual Gx-q lies in the ordinary full-M center M+[F,s(M)-F]: the lower bound is the repair band's upper inequality, and the upper bound is the definition of T. Use the independent q coin plus the represented full-M center sum. In every scaled row the q coin and full-M coin are distinct proper divisors even at the top p^a r^c row. The rows now fold under p<=T+1 and r<=T sigma(p^a)+1.

For G=3,d=2, the repair-band upper bound implies 2q+F<=3S+3, and hence T+1>=q. Thus if the largest remaining prime lies in the band, it can be designated and both smaller bases fold. If the middle prime q is in the band and p>=2m-1, pair saturation gives r<4m². Because q>=2m+1 and q-F>=m+5, T>=2m; and sigma(p^a)>=2m, so T sigma(p^a)>=4m² and the r row folds. Deficiency of the other two-base prefix in a hypothetical weird completion follows from the certified two-base theorem.

There is also an exact finite-deficit consequence for p<=2m-3. Put H=m(p-1)-(p-m)q and D_pq=[2M p^a q^b-sigma(M) sigma(p^a) sigma(q^b)]/3. If H<=0, expansion of the exact excess gives D_pq>=2(m-1)q^b/(p-1). With Z=S sigma(p^a),
Z D_pq/(2m p^a q^b) >= 2(m-1)²/[m(p-1)] >= (m-1)²/[m(m-2)] >1.
Thus the actual-deficit repair-order condition holds automatically. Consequently a candidate with middle q in the band must have H>0, after the large-p case is removed. These are conditional recovered-subclass statements, not an unconditional bound on all odd weird numbers.

## Arbitrary rank inside a fixed repair band

For a G=3 lattice-complete deficient precursor with normalized deficiency d>=1, proper center radius F and band [3(d-1)+F,3(m-d+1)-F], every banded repair prime z has T(z)+1>=z. Indeed the upper band gives 2z+F<=6m-6d+6-F<=3(2m-d)+3, which is equivalent to the floor inequality for T(z)=2m-d+floor((z-F)/3). Thus every smaller prime-power row folds over the same extended repaired digits, at any rank. In an abundant extension with every added base in the band, take the first nondeficient prefix in ascending base order and designate its largest base z. A perfect prefix is semiperfect; otherwise the exact first-crossing excess is at most the divisor sum of the preceding deficient prefix, and the repaired rows represent it.

If the least prime of M is 3 and F<=m-4d+5, any fresh base below the original band's lower endpoint satisfies p<=m-d+1=b+1. The soft lattice fold applies because s(M)>=M/3, and b increases after each block. Consequently, if all added bases are at most the original band upper endpoint, an earliest crossing below the original band is handled by lattice completeness, while a crossing in the band is handled by using the original M's repaired row and designating that crossing prime. One need not assume a moving repair band remains valid after the smaller blocks. This is conditional on the original lattice, proper-center and size hypotheses.

## Three bases all above the repair band, F<=3

Assume additionally F<=3, m>=9 odd, and exactly three fresh bases p<q<r all exceed the original G=3,d=2 repair-band upper endpoint. For m>=11 their smallest possible odd values are 3m-4,3m-2,3m+2, because 3m is composite. Every alternative triple is componentwise at least (3m-4,3m-2,3m+4); its saturated numerator is -(m-1)(3m-32)<0. Thus only p=3m-4,q=3m-2,r=3m+2 can remain.

If two of their exponents are 1, the maximal possible index is obtained by saturating the smallest prime p while q,r remain singletons. Its cleared numerator is -3m²+25m-12<0. Any abundant completion therefore contains one of the corners (1,2,2),(2,1,2),(2,2,1). Exact symbolic expansion gives the respective normalized excess packets

m r²+(m+3)q+6q²r+(2m-3)p+(m+9)pq;
(2m-3)r+(m+6)qr+(m+3)p+2pr²+7pqr+9p²;
(m-4)+(2m-3)r+(m+5)qr+(m-11)q²+6pqr+8p²q.

Every coefficient is nonnegative and belongs to Y0=[0,m-2] union [m,2m-2], and every monomial is a distinct row below its corner's top monomial. Thus each positive excess is represented by disjoint full-M packets on proper divisor rows, so every such corner and its multiples are semiperfect. For m=9 the componentwise minimum prime triple is (23,29,31), whose saturated numerator is -904. This is conditional on the original lattice and band hypotheses; it does not cover primes outside the band on both sides or F>3.
