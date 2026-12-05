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

## Singleton pair and an arbitrary third prime power

For the certified G=3,d=2 precursor, let m<p<q<r be fresh, with p,q singleton in the relevant prefix, k=p-m and p<=2m-3. Suppose L+1=mp-2k-1>=3q and the inherited isolated-hole and p-3 certificates hold. The previously audited lower/upper hull overlaps and the plus/minus low repair (valid for either parity of the quotient) give all lattice multiples through Cmax=S(1+p+q) using the full 1,p,q rows. Adding pqY0 leaves at most the seam [mpq-D+1,mpq-1], where D=D(Mpq)/3>0 is even. At the first abundant r-power crossing, e=E/3 is at most sigma(Mpq)/3, so only this seam can matter.

Here D=2[(k+1)q-(m-1)(p+1)]<2(k+1)q<2r(k+1), and mpq>4D: the latter follows from mp>8(k+1), valid for m>=9 and k<=m-3. Start with j=ceil(D/r); if j=m-1, increase it by one to avoid the sole missing full-M lattice digit. The above bound gives j<=S and j!=m-1, so j is represented in the full M lattice and provides an independent r-row packet 3jr. If j>=2 then r<D and jr<D+2r<3D<e. If j=1 and D>=4, saturation gives r<mpq/2 while e>mpq-2q>mpq/2. If D=2, e=mpq-1 and oddness plus r<mpq gives e>r. Therefore e-jr is nonnegative and lies below the seam, so it is represented; adding the r packet proves semiperfection at the crossing and for all higher r powers.

The hypothesis L+1>=3q is automatic when q is in the original repair band, because q<=3m-3-F and m>=9. It is also automatic for k>=6: abundance and the actual singleton p index give q<2mp/(k+1)-1, while k<=m-3 implies mp>=14k-14 and hence 3q<=mp-2k-1. These are conditional singleton-pair results; repeated p or q require separate row arguments.

## Singleton p,q with arbitrary r power

Under the certified G=3,d=2 precursor hypotheses, the isolated holes of the lower hull B=Y0+pY0 can all be filled by the plus/minus proper-M repair. An isolated hole is jp+m-1, 0<=j<=m-2. The two coefficient candidates 3j-1 and 3j+1 cannot both be old proper-sum holes; j=0 uses 1. At the final index j=m-2, the minus candidate is 3m-7=s(M)-1, represented by complementing 1. Reflecting the full 1,p row sumset fills the upper hull. Thus only the geometric seam [L+1,mp-1] remains, and its width is <=p<q.

For C=B+qY0, the feasible q-row indices for any target form an integer interval. If 2q<=e<=T_B+S q-2q and T_B+1>=3q, it contains at least 3 indices; at most one is omitted from Y0 and at most one puts the residual in B's seam. For q<=e<2q, indices 0 and 1 are available, neither is omitted, and a seam shorter than q cannot spoil both. Values below q lie below the seam when q<L; reflection handles the upper end. Therefore the entire hull is represented. Abundance with the actual singleton p factor implies q<2mp/(k+1)-1, which gives q<L and T_B+1>=3q. In the boundary k=2 case, 2mp-3q is an odd integer >3, hence >=5, supplying the exact endpoint.

Adding pqY0 then leaves only [mpq-D+1,mpq-1], D=D(Mpq)/3>0 even. At a first abundant r-power crossing the target is at most the full old divisor sum. In the earlier p<=2m-3 case, D<2(k+1)q and mpq>4D. The same endpoint argument also covers p=2m-1: p-3 remains in the certified center, q<2p-1 yields D<Sq, and mp>8m implies mpq>4D. Choose j=ceil(D/r), incrementing if necessary to avoid the sole omitted full-M lattice digit m-1. Then 1<=j<=S and 3j is represented by full M divisors. As shown in the prior seam argument, e>=jr; the independent r-row packet 3jr moves e below the sole seam. Thus every abundant Mpq r^c is semiperfect for singleton p,q and arbitrary c, under the certified assumptions, without requiring H or a repair-band hypothesis. Repeated p or q remain separate.

## Recovery of the full 3-lattice for p,q powers

In the certified precursor, with H=m(p-1)-(p-m)q>0, the singleton proof first fills every normalized digit in the lower 1,p,q hull. Append only pq[0,m-2], the proper-M top row. Its normalized gap is pq, no larger than the available 1,p,q interval length S(1+p+q)+1. The result is every multiple of 3 through s(Mpq), without using the full Mpq coin. The H>0 saturation bound supplies the q-range needed by that singleton construction.

Write Y0=[0,S]\{m-1}, S=2m-2. Induct first in the exponent of p while q remains singleton. For the previous exponent a-1, the old proper lattice span B is at least p^(a-1)[(m-2)q+S]. Add the new full p^a Y0 row (gap 2p^a), then the proper p^a q[0,m-2] row. H>0 gives S(p+1)>=(k+2)q, k=p-m, so both join; it also yields enough width to add the unused old full coin m p^(a-1)q. The only omitted divisor is the new top full-M coin.

Now fix a and induct in the exponent b of q. Before adding the bth q level, its old proper span is at least L p^(a-1)q^(b-1), L=(m-2)p+S. H>0 implies L>=2q: for k=2 this follows directly from q<m(p-1)/2, and for k>=4 from q<m(p-1)/4. Add each full row q^b p^i Y0, i<a; its maximum gap is no more than the old span. The highest such row adds S p^(a-1)q^b. The proper top row p^a q^b[0,m-2] joins because the old L margin plus that highest row satisfy L+Sq>=pq, using p<=S+2 and L>=2q. Finally the unused old full coin m p^a q^(b-1) joins since L+Sq>=mp. Row scales are distinct, and the top full-M coin remains excluded. Thus Mp^a q^b is 3-lattice complete at every positive a,b, regardless of whether that prefix is deficient.

If such a prefix is abundant, lattice completeness represents its excess; if perfect it is already semiperfect. If deficient, the one-fresh-base lattice theorem makes every abundant third-prime power semiperfect. This is conditional on the certified initial precursor, low-hole repair and H>0; it does not prove lattice completeness for arbitrary precursors or H<=0.

## Removing H>0 when q is near m

The all-exponent lattice recovery above needs only 2q<=L=(m-2)p+S and (k+2)q<=S(p+1), k=p-m, together with the certified low repair. In addition to H>0, these inequalities follow from q<=3m-3, p<=2m-1 and m>=9: L>=m²+2m-6>=6m-6, while (k+2)q<=3(k+2)(m-1)<=2(m-1)(p+1). The singleton base case has q<L and T_B+1>=3q, so its row-count argument still fills the 1,p,q hull; the inherited low-hole and p-3 repair fills its endpoints. Appending pq[0,m-2] gives genuine proper lattice completeness. At p=S+1, its required width still holds because S q=(p-1)q and S(p+1)>q.

For a middle prime q in the original repair band, q<=3m-3. If p<=2m-1, the recovered lattice survives arbitrary positive p and q exponents and the third-base one-block theorem applies. If p>=2m-1, the earlier extended-band reorder applies. Therefore the entire middle-prime-in-band case closes at arbitrary exponents under the certified precursor hypotheses; this conclusion does not cover the other band geometries by itself.

## Radius 3 at a large first prime

Assume a certified G=3,d=2 precursor M has ordinary proper center [3,s-3], s=3m-6, and take a fresh p>=11 with p<=s-5. Induct on exponent a. Let h=p^(a-1), P=ph, X=Mh, and u=s(X). The old center has [3,u-3]. Bounds u>=sh>=P+5 and X-u<=6h imply P>=X-u+5. Thus the old center and its translations by the distinct unused coins P and X join into [3,P+X+u-3]. As X+u>=2P+5, this meets the first P-scaled proper-M center interval at 3P+3. The consecutive proper-M coefficients 3,...,s-3 give the central union [3P+3,(s-3)P+u-3]. Reflecting around the new proper sum K=X+u+Ps joins the upper portion because (s-6)P>=X-u+5. All used coins are proper and the top full-M coin is omitted, so [3,K-3] is represented for every a. Since 3 divides K, the endpoints 0,K and the center also give full 3-lattice completeness.

If this is the first of three fresh bases and p>=2m-1, two-tail saturation gives q<2m(p-1)/(p-m)-1. As p-m>=m-1, this lies below (m-2)p+1<=s(Mp^a)/3+1. Thus q soft-folds into the complete 3-lattice, and the one-block lattice theorem handles the final fresh base at any exponent. This result is conditional on p<=s-5; it does not handle the two larger possible odd endpoints p=s-4,s-2 or an uncertified initial center.

## Radius-3 endpoint p=s-2

Under the certified G=3,d=2 hypotheses with F<=3, the nonempty odd proper-sum center forces F=3 because 2 is missing. It also forces 5|M: a sum of distinct odd divisors equal to 5 can only use divisor 5. Thus p=s-4=M-10 is a composite multiple of 5, while p=s=M-6 is a multiple of 3; intervening even values are not odd primes. The only fresh-prime endpoint beyond p<=s-5 is p=s-2. Write s=p+2, M=p+8 and K=s(Mp)=p²+4p+10.

For a=1 the old lower sumset covers [3,p-1]. Its p translate covers [p,2p-1] except possibly p+2, which is the old total s. In [2p,3p-1], the p plus old full row has possible residual misses p,p+3,...,p+7,p+10; the unscaled upper old row fills them because its corresponding proper-M residuals are p-8,p-5,...,p-1,p+2. The rows jp+X(M), j=3,...,s-3=p-1, cover [3p,(s-3)p+s] except possibly 3p+2 and p². The first is p+M+(p-6), and the second follows by reflection about K because K-p²=4p+10 is already represented. Together with reflection, these intervals give [3,K-3]. For a>=2, the general radius-3 induction works because u-p^a>=2p^(a-1)>=5. Thus every eligible p<=s yields radius 3 at every exponent.

If p>=2m-1, saturation of the two remaining bases gives q<2m(p-1)/(p-m)-1. For k=p-m=2 this is <mp-m-1<L=(m-2)p+S=mp-6; for k>=4 it is <mp/2<=L. Hence q passes the lattice soft fold after the p block, and the one-terminal lattice theorem handles r. The p>s geometry is the previously audited all-above-band case because F=3 makes the band upper endpoint s. This yields the conditional F<=3 three-base closure, not an unrestricted odd-weird theorem.
