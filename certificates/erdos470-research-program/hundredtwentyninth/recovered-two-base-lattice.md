# Restoring the proper-divisor lattice after two fresh prime blocks

December 5, 2026. Director, with an independent Team Nonexistence audit. This establishes actual lattice recovery. The resulting prefix need not be abundant; nor is an abundant example or general resolution of Erdős 470(i) claimed.

Let M be odd and complete on the G=3 lattice, with normalized size m=M/3≥9 and normalized deficiency d=2. Write S=2m−2, so that σ(M)=3S and the proper divisor sum is s=3m−6. Assume the missing values of the ordinary proper-divisor subset sums within [0,s] are separated by at least three, and that the proper sums contain [m−1,2m−4]. Let m+2≤p≤2m−1 and q>p be distinct fresh odd primes. Put k=p−m and L=(m−2)p+S=mp−2k−2.

## Completing the geometric hulls

The normalized full old digit set is exactly Y=[0,m−2]∪[m,S]. By the [two-row calculation](../hundredtwentyfifth/two-singleton-seams.md), the normalized set obtained using Y+pY can miss values in [0,L] only at jp+m−1; the reflected upper hull is [mp,mp+L]. Here 0≤j≤m−2, because p>m−1.

In fact the full divisor subsets of M and pM recover every isolated hole of the lower hull. For the unnormalized target 3(jp+m−1), the two exact alternatives are
```
p(3j+1)+(3(m−1)−p),
p(3j−1)+M+(p−3).
```
Both p−3 and its proper-sum reflection 3(m−1)−p are represented. If 1≤j≤m−3, both coefficients 3j±1 are positive and in the proper-sum hull, and at least one is represented because they differ by two. If j=m−2 the minus coefficient is s−1, represented by the complement of the divisor 1. If j=0 use the plus coefficient 1. The unscaled full M coin in the second choice is independent of the proper subset representing p−3. Reflection in the full divisor set of Mp gives every normalized value in the upper hull as well. This proof does not require parity of j or the target.

## Recovering a genuine proper lattice at Mpq

Suppose q≤L and 3q≤mp+L+1. Put T_B=mp+L=S(p+1). To represent e using the two completed hulls plus the q row, search integers i with
```
0≤i≤S,    0≤e−iq≤T_B.
```
There are at least three consecutive feasible indices in the central range 2q≤e≤T_B+Sq−2q. The untruncated interval of feasible indices has at least three integers since T_B+1≥3q; truncation at 0 or S still leaves three at the indicated endpoints. At most one index is unavailable in Y, and at most one places e−iq in the geometric seam since its width 2k+1 is less than q. At [q,2q−1], i=0 and 1 both occur, and neither is the omitted index. Below q, choose i=0 and use the lower hull, since q≤L. Reflect all of these conclusions at the full sum of the three rows. Thus the independent full rows 1,p,q give every normalized value in [0,S(1+p+q)].

Now use the **proper** top row pq[0,m−2], not the full row, to obtain all values through
```
S(1+p+q)+(m−2)pq = (σ(Mpq)−Mpq)/3.
```
The shift pq fits since S(1+p+q)+1≥pq: immediate for p≤S, and when p=S+1 it follows from q≤L<mp≤S(p+1). All selected divisors are proper in Mpq. This is full proper-lattice recovery, regardless of whether Mpq is deficient or abundant.

### Corollary for a singleton pair and arbitrary final prime powers

Suppose some Mpqr^c with fresh odd r>q is abundant. The actual singleton p block has normalized size mp and deficiency 2(k+1). Bounding the q and r factors by their saturations, and using r>q, gives q<2mp/(k+1)−1.

This implies q≤L: indeed mp≥6k+3 and then 2mp/3−1≤L. If k=2, the positive odd integer 2mp−3q is greater than 3, hence at least 5, yielding 3q≤mp+L+1 exactly. If k≥4, 3q<6mp/5−3≤mp+L+1. The last inequality follows from 4mp/5≥2k−2. Therefore Mpq has the complete proper lattice. If Mpq is abundant or perfect it is already semiperfect. If it is deficient, the [one-prime-power lattice theorem](../hundredtwentyfifth/lattice-fold.md) handles the final r at any exponent. No repair-band or H condition is needed here.

## Recovering arbitrary exponents on both bases

Suppose in addition
```
2q ≤ L,             (k+2)q ≤ S(p+1).
```
These imply the singleton hypotheses above. From Mpq, first raise the exponent of p and keep q singleton. At the step to exponent a≥2 the previous proper normalized span B satisfies
```
B ≥ p^(a−1)[(m−2)q+S].
```
Append the new full row p^a Y; its gap 2p^a fits. Then append the top proper row p^a q[0,m−2]: the current span is at least p^(a−1)[(m−2)q+S(p+1)]≥p^a q. The unused previous full coin at mp^(a−1)q fits by the same inequality, which implies S(p+1)≥2q. This leaves exactly the new top full coin excluded.

Next fix a≥1 and raise the exponent of q. At the step to b≥2 the previous proper span satisfies
```
B = S σ(p^a) σ(q^(b−1)) − m p^a q^(b−1)
  ≥ L p^(a−1) q^(b−1)
  ≥ 2p^(a−1) q^b.
```
The first inequality uses S σ(p^a)−m p^a≥p^(a−1)[(m−2)p+S]. Append the full rows p^i q^b Y for 0≤i<a; each has gap at most twice its scale and fits already into the previous span. The highest of these contributes S p^(a−1)q^b, so the top proper row p^a q^b [0,m−2] fits since p≤S+2. The unused old full coin mp^a q^(b−1) also fits; already the previous span plus the highest new full row is at least p^(a−1)q^(b−1)(L+Sq), and L+Sq≥mp. All folded rows and coins are independent. The endpoint is exactly the new proper sum. This proves recovery of every Mp^a q^b for arbitrary positive exponents.

Two useful sufficient ranges for these inequalities are:

- H=m(p−1)−kq>0. For k=2, 2q<m(p−1)≤L; for k≥4, 2q<mp/2≤L. And (k+2)q<2m(p−1)≤S(p+1), using p≤2m−1.
- q≤3m−3. Then L≥m²+2m−6≥2(3m−3), and (k+2)(3m−3)≤S(p+1), since k≤2m−4.

In particular the previous d=2 **three-prime branch with a banded middle q is now closed at all exponents** for these certified old cores. The new recovery works whenever p≤2m−1 because banded q≤3m−3. For p>2m−1 the previously [verified repair-prime reorder](../hundredtwentyeighth/extended-repair-digits.md) still closes the branch. The recovery also handles H>0 outside the band and can be used as the true recovered deficient prefix in a longer folding argument. No such inference has been made when both recovery inequalities fail, when p>2m−1 and q is outside the band, or without the certified old divisor-sum hypotheses.
