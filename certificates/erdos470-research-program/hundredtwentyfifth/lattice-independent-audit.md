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
