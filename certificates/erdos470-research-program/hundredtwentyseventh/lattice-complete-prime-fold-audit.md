# Lattice-complete prime-power transfer

Let G divide M and sigma(M), with m=M/G, d=(2M-sigma(M))/G>0 and b=s(M)/G=m-d. Suppose every multiple of G from 0 through s(M) is a proper-divisor subset sum. For a fresh odd prime p, abundance of Mp^a implies p d<2m by saturation.

If d>=2, this inequality forces p<=b+1: otherwise p>=m-d+2 and pd>=2m+(d-2)(m-d)>=2m. It also gives pb=pm-pd>(p-2)m>=m. The proper-m lattice rows p^j[0,b], j=0,...,a, therefore fold into one integer interval. Add the unused coins m p^j, j<a, in order; each joins because pb>m. The final interval is every compressed lattice point from 0 through s(Mp^a)/G.

If d=1, b=m-1 and the full-divisor lattice sums cover [0,2m-1]. Since p<2m, every full lower row through degree a-1 joins, then the top proper row p^a[0,m-1] joins. These are proper divisors of Mp^a and yield the same complete lattice interval. The excess is a multiple of G, so every abundant extension is semiperfect.

More generally, without assuming abundance, p<=b+1 and pb+1>=m suffice. In the only equality case pb=m-1, the contribution of the preceding proper row supplies the extra width needed to insert the largest optional coin m p^(a-1). This preserves lattice completeness under successive fresh blocks. At any deficient prefix with only one fresh base left, an abundant final block either satisfies the general fold or falls under the d=1 full-row argument, so it cannot produce a weird number. The result is rank-free and conditional on the lattice certificate.

For M=5*3^a, a>=1, G=3 divides M and sigma(M), and the required lattice certificate follows from the exact recurrence X_a={0,1,5,6}+3X_(a-1). Inductively X_a's missing integers are separated by at least 3. Indeed the residue-0 sums are 3(X_(a-1) union (X_(a-1)+2)), covering their entire range; residue-1 holes encode old holes, and residue-2 holes encode the preceding old holes, preserving separation. The endpoints are covered using 0,1 and reflection. Thus every multiple of 3 through s(M) is represented. Maximum gap 2 alone would not suffice for this step. Independent bitsets confirm the certificate for a=1,...,6; no literature novelty claim is made.

## Softer bound and an existing prime block

The general folding criterion can be weakened to p<=b+1 and m<=(p+1)b+1. In the extremal case m=(p+1)b+1, the proper-row width before inserting the largest optional coin m p^(a-1) has the required surplus because b>=p-1 and b sum_{j=0}^{a-2} p^j+1>=p^(a-1), including the empty-sum case a=1.

The proof is a polynomial row argument. If q already occurs in M to exact exponent e0, take Q=q^(e0+1) and M'=M Q^n. The copies Q^j times the divisor set of M occupy disjoint q-exponent blocks, producing exact exponents 0 through (n+1)(e0+1)-1. Proper rows plus their optional full-M coins, except the top coin, give all proper divisors. Thus the same criterion applies with p replaced by Q; G continues to divide both M' and sigma(M') because the full row sums multiply by sum Q^j.

For M=5*3^a, G=3 and a>=3, b=4*3^(a-1)-1 and m=5*3^(a-1). With q=5,e0=1,Q=25, 25<=b+1 and the softer m bound hold. Hence every 3^a5^b with a>=3 and odd b>=1 is lattice complete modulo 3. This does not assert preservation of the old low holes, and no a=2 case is claimed.

## Two remaining bases after a failed soft fold

Let M be odd deficient, lattice complete modulo G|M,sigma(M), with least prime 3 and sigma(M) even. Put m=M/G, d=D(M)/G>0 and b=m-d=s(M)/G, and assume m>=9. Since 3|M, b>=m/3; since G is odd and sigma(M) even, d is a positive even integer. The softer fold size m<=(p+1)b+1 automatically holds for every odd p>=3. If the first of two fresh prime bases p<q fails that fold, p>=b+2=m-d+2.

Abundance and q>=p+2 give the strict saturation inequality d(p+1)<4m. For d>=6, d(p+1)>=d(m-d+3), whereas d(m-d+3)-4m=(d-4)m-d(d-3)>=d(d-6)/2>=0 using m>=3d/2. For d=4, p>=m-2 and q>=m+2: m is odd and cannot itself be fresh because m divides M. The saturated index is <2 since (m-2)^2(m+2)-m(m-3)(m+1)=8-m<0. Thus d=2 is the only possibility, and then p>=m+2 by freshness. This is a necessary condition at a first failure, not an exclusion of the d=2 branch.

## Two singleton bases: exact two-row seams

In the d=2 first-failure branch, let m=M/G be odd >=9, S=2m-2, and p<q fresh odd primes >m, with both exponents 1 and normalized excess e>0. Saturation rules out p>=2m+1: even replacing both factors by p/(p-1) gives index below 2, since (m-1)(2m+1)^2-m(2m)^2=-3m-1<0. Thus p<=2m-1.

The normalized full M-divisor subset sums contain Y0=[0,S]\{m-1}. Set L=p(m-2)+S. Two independent full rows give B=Y0+pY0, exactly the union [0,L] and [mp,mp+L], with the isolated points congruent to m-1 mod p removed. Its middle seam J=[L+1,mp-1] has cardinality 2(p-m)+1<=p<q. The independent Q-row coin gives q+B. The exact singleton excess is e=2[(m-1)(p+1)-(p-m+1)q]. Positivity gives q<L+1, and e<S(p+1)=mp+L.

If e>=q, both e and e-q lie in B's overall hull. If neither is in J, simultaneous absence would force both congruent to m-1 mod p, impossible for distinct primes p,q. Since q exceeds the seam width, they cannot both lie in J. Therefore absence can only occur when e lies in J and e-q is congruent to m-1 mod p, or e lies in q+J and e is congruent to m-1 mod p. For fixed m,p, the slopes of e and e-q in q have magnitudes 2(p-m+1) and 2(p-m+1)+1, greater than the seam width, so each seam contains at most one integer q candidate.

If e<q, then e<L+1 and hence lies below the seam. Its absence forces e=m-1 mod p, equivalent to 2q+1=0 mod p because 0<m-1<p. These are necessary conditions only: the actual full old subset sums may contain the omitted value m-1, and additional non-lattice sums or other q-row divisors may fill the remaining targets.

## Deleting the two high seams with a small divisor

Use the preceding d=2 notation and let r=p-m+1, odd >=3. Then L=mp-2r and e=2[(m-1)(p+1)-rq]. In the second seam write e-q=mp-t, 1<=t<=2r-1. If e=m-1 mod p, write q=kp+t-r. Substitution gives [(2r+1)k-m]p=r(2r-1-2t). Here t is even because e is even and q,mp are odd; thus 2<=t<=2r-2 and the last factor is nonzero with absolute value <=2r-3<p. Also r<p, so primality makes the divisibility impossible.

For the first seam, e>=mp-2r+1 implies q<=(mp-1)/(2r); q>p therefore forces 2r<m. Suppose m has a divisor u with 1<u<=2r-1. The coin G u q is available independently of the two full rows. From 2r<m and p=m+r-1, (mp-1)/(2r)>2r-2, giving e-uq>=0. Also uq exceeds the seam width, so e-uq<=L. If e-q has the isolated-hole residue m-1 mod p, then e-uq does not, because 0<u-1<p and p does not divide q. Hence e-uq belongs to the first full-row hull B and the excess is represented. In particular the needed divisor exists whenever 3|m or 5|m, since r>=3.

This removes the e>=q possibilities under that small-divisor hypothesis. The separate low case e<q, including its congruence 2q+1=0 mod p, remains open; these arguments do not exclude a weird completion unconditionally.

## Low singleton branch with G=3 and a radius-7 center

Assume G=3, d=2, m>=9 odd, proper-M sums contain [7,s(M)-7], and p<q are fresh singleton primes above m. In the remaining low case e=E/3<q, the previous seam argument forces e=kp+m-1 with k a nonnegative integer. Since e and m-1 are even and p is odd, k is even. Positivity and e<q<(m-1)(p+1)/r, r=p-m+1>=3, give 3k<(m-1)(p+1)/p<m. Thus 3k+1<=m; for k>0 it is at least 7 and at most s(M)-7=3m-13, while k=0 uses the proper divisor 1.

The second coefficient B=3(m-1)-p belongs to [m-2,2m-5] subset [7,3m-13], using m+2<=p<=2m-1. Hence both coefficients are proper-M subset sums, and
E=3(kp+m-1)=(3k+1)p+B
is represented by the disjoint p-scaled and unscaled proper-M rows. Combining with the high-seam repair proves semiperfection of every abundant fresh singleton-pair completion under these hypotheses when m has a divisor 1<u<=2r-1, in particular when 3|m or 5|m. The proof needs only these two coefficient representations in the low case, and makes no claim for repeated terminal exponents.

## Isolated-hole repair and its preservation

In the preceding low G=3,d=2 singleton branch, the radius-7 center may be replaced by two conditions: proper-M subset sums have no two missing values at distance 1 or 2, and p-3 is represented. The complement s(M)-(p-3)=3(m-1)-p is then represented as well. For e=kp+m-1, k is nonnegative and even, and the earlier bounds give 3k+1<=m. If k>=2, both 3k-1 and 3k+1 lie in the old hull and at least one is represented. In the plus case use E=p(3k+1)+[3(m-1)-p]; in the minus case use E=p(3k-1)+M+(p-3). The full M coin is unused by the proper row. For k=0 use the plus expression and the proper divisor 1. The condition p-3 in X(M) remains explicit.

The isolated-hole property is stable under A+B when A has hull [0,s], no two holes at distance <=2, and B has maximum gap <=s-1. For each x with x,x+2 in the new hull, the intervals [b,b+s-2], b in B, cover x, so both shifted points lie in one old hull and cannot both be absent. The analogous length-1 argument handles adjacent holes.

For a complete G=3 lattice core with least prime 3, write s=3b, b>=3. If a fresh p>=5 satisfies p<=b+1, each added proper row p^j X(M) has gap <=2p^j, no greater than the previous row span minus 1: at j=1 this follows from 2p<=2b+2<=3b-1, and later rows only improve the margin. Optional full-M coins m p^j likewise have gap below the current span because s>=M/3 and p>=5. The same argument works for an existing-prime grouped block Q=25. Thus the isolated-hole property of the 5*3^a bases persists through these certified folds; lattice completeness or gap 2 alone does not prove the independent target p-3 is represented.

## Preserving the initial radius in a certified subclass

Start with M0=5t, t=3^a, F=(3t-3)/2 and s0=4t-3. Then s0-2F+1=t+1 and F<=M0/3. If the first nontrivial multiplier Q is a fresh-prime row base or an existing-prime grouped base Q=25 and 2Q<=t+1, the proper rows fold without changing F. The optional full-row coins join because Q>=5, s0>=M0/3 and Qs0-2F+1>=M0. After that block, b_new=s_new/3>=(Q+1)b0+m0>2F+1. Therefore every subsequent certified lattice fold with Q<=b+1 also satisfies 2Q<=s-2F+1, and the same center and optional-coin argument preserves F. The previously proved isolated-hole invariant persists as well.

At any later d=2 two-singleton first failure, F<=m-2 and m+2<=p<=2m-1 put p-3 in [m-1,2m-4] subset [F,s-F]. The isolated-hole low repair therefore needs no separate p-3 certificate, and 5|m supplies the high-seam repair. If the first terminal prime folds, the one-block lattice result handles the second; if it fails, the two-base reduction and these repairs handle the singleton pair. Thus all abundant singleton-pair completions in this certified subclass are semiperfect. This does not cover arbitrary first multipliers, noncertified lattice folds, or repeated final prime powers.

## Universal high-seam repair

The small-divisor hypothesis above is unnecessary. Lattice completeness represents 2G as a proper-M subset sum because 2<=m-2. Scale that subset by q to obtain the independent q-row sum 2Gq; it is disjoint from the two rows used for B. In the first high seam, use u=2 in the preceding bounds: e-2q lies in [0,L], and its residue differs from the isolated-hole residue e-q by q, nonzero mod p. The second high seam was already impossible without a small divisor. Therefore both high seams close for any G in the stated d=2 two-singleton lattice branch. Consequently the radius-7 and isolated-hole G=3 low repairs above do not require 3|m or 5|m. In the certified initial-radius subclass, the singleton-pair conclusion remains valid with this stronger high repair; all earlier scope restrictions on folding and terminal exponents still apply.

## Necessary window for repeated singleton-tail bases

Within the certified subclass where every abundant fresh singleton pair is semiperfect, a hypothetical weird completion Mp^a q^b must fail the first soft fold: otherwise the first block preserves the complete lattice and the one-block terminal theorem applies. The two-base first-failure result forces d=2, p>m, and k=p-m>=2 even. The singleton subproduct Mpq must be strictly deficient: if abundant it is semiperfect by the preceding singleton theorem, and if perfect it is semiperfect as well; either would make the full completion semiperfect.

The normalized deficiency of Mpq is 2[(k+1)q-(m-1)(p+1)], so strict deficiency yields q>Q0=(m-1)+m(m-1)/(k+1). Saturation of both remaining prime-power index factors gives m(p-1)(q-1)<(m-1)pq, equivalent to q<Qinf=m+m(m-1)/k. The interval width is Qinf-Q0=1+m(m-1)/[k(k+1)]. The endpoints are strict. This is a necessary arithmetic window for repeated exponents under the inherited certified-subclass assumptions, not an exclusion.

## Repeated larger base: a sum-of-squares exclusion

Let the normalized precursor have d=2 and lattice-complete proper sums, with odd m>=9 and fresh m<p<q. Suppose Mpq is deficient but Mpq^b is abundant for b>=2. Put r=p-m+1 (odd >=3). For X=Mp, the normalized total is m'=mp and deficiency d'=2r. Exact singleton deficiency and saturation for the repeated q block give
(m-1)(p+1)/r < q < mp/r,
an interval of width 1. Hence tau=mp-rq lies in {1,...,r-1}. The inequality q>p implies r<m, so q>=2r.

Set u=2(r-tau). The normalized full X sumset contains the previously constructed B=Y0+pY0, whose hull is [0,L] union [mp,mp+L], L=mp-2r, with only isolated holes m-1 mod p. Its total is S'=2mp-2r. We have 0<qu<=S' because S'-qu=2tau(q+1)-2r>0. Moreover qu-mp=q(r-2tau)-tau; the multiplier r-2tau is odd and nonzero, so q>=2r puts qu outside the central seam. If qu were an isolated hole, multiplying qu=m-1 mod p by r and using rq=mp-tau gives p | (r-tau)^2+tau^2. This integer lies strictly between 0 and r², so it is not divisible by p when p>=r²; and p=3 mod4 would force both positive summands' bases to be divisible by p, impossible as each is <r<p.

Thus in either case qu is represented by full X divisors. Their complement represents S'-qu=2tau(q+1)-2r=E(Mpq²)/G using proper divisors of Mpq², so that number and all higher q-power extensions are semiperfect. This does not cover p repeated, nor the remaining residue/size cases of the square-sum obstruction.

### Removal of the sum-of-squares condition

The preceding repeated-q result holds without any restriction on p mod4 or p/r². Keep its hypotheses and e2=E(Mpq²)/G=2tau(q+1)-2r. Choose j=2 if tau>=2, otherwise j=1. Both e2 and e2-jq lie in [0,S']: when tau=1, e2-q=q+2-2r>=2; when tau>=2, e2-2q=2(tau-1)q+2tau-2r>0; the upper bound follows from e2<S'. Their offsets from mp are (2tau-j-r)q+tau-2r. For j=0,2 the coefficient is odd and nonzero, so q>=2r puts the query strictly above mp or below mp-2r. For tau=1,j=1 the coefficient is 1-r<=-2, again below the seam. Both queries therefore lie in the two hulls. They cannot both be isolated holes because their residues differ by jq, nonzero mod the odd prime p. If the shifted query is the represented one, supplement it with a proper-M lattice representation of jG scaled by q; that q-row packet is disjoint from the old unscaled and p rows. Thus Mpq² is semiperfect, as are all higher q-power extensions, whenever Mpq is deficient and some q-power is abundant. The orientation remains p singleton, q larger and repeated.

## Repeated smaller base: a high-excess interval

In the d=2 lattice setting let m<p<q be fresh odd primes, put k=p-m>=4, and suppose Mpq is deficient while Mp^a q is abundant for some a>=2. Write S=2m-2, L=p(m-2)+S, and use the exact two-hull set B=Y0+pY0 from above. Saturation gives q<m(p-1)/k<=m(p-1)/4. With p<=2m-1 and m>=9, this implies L>3q-1.

Add the independent full q row qY0, whose index set [0,S]\{m-1} has consecutive gaps 1 or 2 and no two successive gaps 2. For every consecutive pair of indices, the lower-hull intervals overlap; their isolated-hole residues mod p differ by q or 2q and cannot coincide. Their pair overlaps collectively cover [q,(S-1)q+L], because L>3q-1. The analogous upper-hull overlaps cover its translate by mp. The two intervals join since (S-2)q+L+1>=mp. Thus every lattice target in [q,(S-1)q+mp+L] is represented using the unscaled, p and q full rows, all proper in Mp²q.

Put r=q-m+1 and tau=mq-rp. Strict deficiency of Mpq and possible abundance of a p-power give 1<=tau<=r-1=q-m. The correct bound is e2=E(Mp²q)/G=2tau(p+1)-2r<=2p(q-m)-2. (An earlier version of this audit incorrectly wrote 2(p-m)q-2.) The covered upper endpoint minus this corrected bound is (4m-2)p+2m-(2k+3)q. Since q<m(p-1)/k and k>=4, this is greater than (5m/4-2)p+19m/4>0. Therefore e2>=q implies Mp²q is semiperfect, as are its higher p-power extensions. This does not address e2<q or k=2.

## Smaller repeated base, including k=2

In the previous p-repeated, q-singleton setup let k=p-m>=2 be even, r=q-m+1, and tau=mq-rp in [1,r-1]. For k=2, put delta=mp-2q. Saturation gives q<p(m-1)/2, so delta>p, and L=mp-6=2q+delta-6>2q. Also tau=(m-1)p-2q implies delta=p+tau<=q+2. Pair overlaps among lower hulls qY0+B cover [q,(S-1)q+L] except possibly
J1=[(m-1)q+delta-5,mq-1], J2=[mq+delta-5,(m+1)q-1].
The analogous upper hull is shifted by mp=2q+delta. The original two gaps lie in the upper covered hull, their translates lie in the lower hull, and the two gap families are disjoint. Hence their union fills [q,(S-1)q+mp+L]. The prior argument gives the same interval for k>=4.

If e2=2tau(p+1)-2r<=0, then tau(p+1)<=r and e3=2tau(p²+p+1)-2r satisfies q<=e3<2rp. The lower bound follows from q<m(p-1)/k<=m(p-1)/2<p²/2. The covered upper endpoint minus 2rp is (4m-4)p+2m-2-(2k+3)q, which exceeds (m/2-4)p+11m/2-2>0 because k>=2 and m>=9. Thus Mp³q is semiperfect. If e2>=q, the covered interval makes Mp²q semiperfect as before.

If 0<e2<q remains missing, the first full-row hull forces e2=jp+m-1 with j nonnegative even and j<q/p<m/2. In the certified G=3 subclass, the existing no-two-holes-at-distance-1-or-2 certificate and represented target p-3 give the same plus/minus coefficient repair as in the singleton low case; the two coefficients 3j±1 lie in the proper-M hull. Thus the smaller-p repeated, larger-q singleton orientation is closed in that subclass. The arbitrary-core low case remains unresolved.

## Three remaining bases: first-failure saturation

Under the same odd, least-prime-3, even-sigma, lattice-complete hypotheses, with three fresh bases remaining and first soft-fold failure, p>=m-d+2. Ordered-prime saturation gives d(p+2)<6m, so d(m-d+4)<6m. Since d is even and m>=3d/2, every d>=10 is impossible: d(m-d+4)-6m >= d(d-10)/2.

For d=8, m>=13 and the componentwise smallest odd triple is (m-6,m-4,m-2). Its saturated-index numerator difference is -2m^3+42m²-238m+384, negative at 13 and decreasing thereafter. Thus d belongs to {2,4,6}.

For d=6 and m>=33, m cannot itself be a fresh base. Every triple other than (m-4,m-2,m+2) is componentwise at least one of (m-2,m+2,m+4), (m-4,m+2,m+4), (m-4,m-2,m+4). Their saturated-index numerator differences are respectively -14m²+10m+96, -10m²+62m+192, and -2(m-3)(m-32), all negative. Therefore any remaining d=6 completion must have exactly the exceptional triple. Primality of its members, all >3 and >7, further forces 3|m, m=0 or 1 mod5, and m=0,1,3 or 6 mod7. These are necessary conditions, not a construction or exclusion of all d=6 cases.

## Eliminating the d=6 three-prime triple

For the only possible d=6 triple at m>=33, p=m-4, q=m-2, r=m+2. Saturation with two exponents fixed at one is largest when q,r are singletons and p is saturated. Its cleared numerator has sign
(m+16)qr-p(q²+r²-1)=-(m+1)(m²-25m+36)<0.
Thus any abundant completion has at least two exponents at least 2 and contains one of the three corners below. Independent symbolic expansion verifies the normalized excess identities

e122=20m³-8m²-232m+378 = 2+3r²+qr²+3q²+17q²r+pr+25pq+2pqr;
e212=28m³-36m²-376m+546 = r+r²+3qr²+p+pr+8pr²+16pqr+26p²+p²r;
e221=44m³-332m²+824m-702 = 2+4q²r+4pr+3pqr+27pq²+10p²q.

Every displayed monomial is a distinct proper divisor-row weight of its corner, and every coefficient is <=27<=m-6=s(M)/G. The old lattice certificate therefore represents each coefficient times G by proper M divisors; scaling the disjoint packets by their row weights represents the positive excess. Each corner is abundant and semiperfect, as is every multiple. Hence d=6 is excluded for m>=33 under the three-base first-failure and lattice hypotheses. The remaining smaller m and d=2,4 branches require separate analysis.

## Independent completion for d=6 and 9<=m<33

An independent exact computation in `check-lattice-d6-three-independent.py` enumerates every odd m=9,...,31 and every fresh prime triple with p>=m-4 whose saturated index can exceed 2. It obtains exactly ten supports: seven with m=9 and (p,q)=(5,7), r=11,13,17,19,23,29,31; two with m=15 and (p,q,r)=(11,13,17),(11,13,19); and one with m=21 and (17,19,23). The recursion prunes a candidate prime p only when the current index times (p/(p-1))^remaining cannot exceed 2, so larger candidates cannot work either.

For each support the script finds the 19 componentwise-minimal abundant exponent corners and independently tests their normalized excess with proper-row digit set [0,m-6] and lower full-row digit set [0,m-6] union [m,2m-6]. All 19 bitset tests pass. To certify that the exponent enumeration is exhaustive, it partitions every exponent coordinate into 1,...,8 or >=9; in each box, >=9 is replaced by the exact saturation bound. Every box either has index <=2 even at that bound or contains one of the listed abundant semiperfect corners. Hence no arbitrary-exponent vector is missed. The reproducible output is `check-lattice-d6-three-independent.out`.

Combined with the separate explicit polynomial proof for m>=33, this closes the d=6 three-fresh-base first-failure branch under the stated lattice, parity and least-prime assumptions. No external primality assumption beyond the script's exact SymPy prime iteration is needed; d=2 and d=4 remain separate.
