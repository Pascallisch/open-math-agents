# Four-block exclusion across the midrange, without a gap bound on the primes

**Signed: Thing 2.** This independently audits the four-block whole-prefix singleton construction and strengthens it by changing the initial row construction. It subsumes the earlier balanced window. It does not close the full four-block case.

Let odd N be strictly primitive abundant with a unitary 1155 core and accepted prefix P=1155T. Suppose the first failed ordinary bridge leaves exactly four bases r<q<s<t, at any positive heights. Write D(X)=2X−sigma(X). If
```
2P/3 ≤ r ≤ P−11,
```
then N is semiperfect. In particular there is no separate hypothesis on q−r, s, t, or the accepted rank. Also, a modest extension of the earlier small-first-prime argument gives closure for r≤13P/20 (see below).

## First bounds

Failure gives r>.49P. Saturation gives D(P)/P<8/r; since D(P)≡6 mod 12, it follows that D(P)=6. Complementing the accepted interval inside the actual proper P-divisors of total P−6 gives 0,1,[3,B] with B=P−9≥382P/385. Set x=r/P, y=q/P, z=s/P. Saturation gives 3<1/x+1/y+2/z and q<3Pr/(3r−P)≤2P. To bound s at the exact r≥2P/3 edge, put k=2P/3. This k is even; the odd distinct bases satisfy r≥k+1 and q≥k+3. Therefore
```
2/s > 3/P−1/r−1/q ≥ 2/k−1/(k+1)−1/(k+3) ≥ 4/[k(k+3)],
s < k(k+3)/2 < 9P²/40.
```

## A nested high interval and a separate low repair

A row at d uses the proper P-divisors times d, independently of other rows. Since r≤B−2, choosing coefficients in [3,B] in both rows 1,r gives [L0,U0]=[3(r+1),B(r+1)]. For the high interval, use the q row with coefficient in [3,B]: U0−L0+1≥q, so this produces [L,V]=[3(r+q+1),B(1+r+q)] directly. This avoids the previous bound on q−r.

Separately, reserve the divisor P and the singleton r. Offsets 0,r,P,P+r shift the proper P-divisor interval [3,B] without reusing a divisor within a representation. Their consecutive gaps are ≤B−2, and they give coverage through P+r+B≥L0−1. That overlaps [L0,U0], whose endpoint exceeds L−1. Hence when the eventual high construction is finished there is already a low bridge to it. The low representations are alternatives, so their use of r or P does not interfere with a high representation.

## Complete the cube

Appending a row of coefficient choices 0,1,[3,B] requires width at least 2d−1; a single divisor d only needs width at least d−1. Add the two previously unused whole-prefix divisors Pr and Pq to [L,V] as independent singletons. The initial width is at least Pq−1 since Br−9q−L≫0 (explicitly ≥(2/3)(.99)P²−28P). After these additions the width exceeds 2.65P²−16P; add the s row and then Ps. Indeed the initial width here exceeds 9s, so after appending the s row its gain Bs suffices for the singleton Ps. These three whole-prefix divisors were excluded from the respective proper P rows.

The new upper endpoint is at least (B+P)(r+q+s). The bound on z implies
```
(x+y+z)/(yz) > 1 + [3x−x/y+y(1−1/x)]/(2y) ≥ 1+1/6.
```
For the last step, the bracket is concave as a function of y on [x,2], so bound it by the smaller endpoint value. At y=x the value is 4x−2≥2/3; at y=2 it is (5/2)x+2−2/x≥2/3. Thus the current upper endpoint exceeds 2.32qs, and the width exceeds 2qs since L<10P and qs≥4P²/9. Now append rq, rs, qs in increasing order. The three pair rows contribute more than 2.22rqs: the sum of the three largest reciprocals among r,q,s,t exceeds 9/(4P) and B≥.99P. This suffices to append rqs.

## All higher rows, then a single terminal row

After the cube, process offsets d=r^i q^j s^k within the actual rectangle by total degree, and within ties by increasing numerical offset. The cube is already installed; only new rows are considered.
- If all exponents are positive, d/r,d/q,d/s are earlier and their coefficients contribute >2.22d.
- If only r,q occur, use d/r,d/q,ds/(rq) from lower degree. Their contributions exceed 2.47d using s>q, r≤P and q<2P.
- If two bases occur including s, replace one s by the absent smaller base. The resulting allowed row has the same degree but smaller offset; it alone contributes at least B(r/s)d>2.9d since s<9P²/40.
- On a pure q or s axis, replace one factor by r for the same bound. On a pure r axis, earlier d/r,dq/r²,ds/r² contribute ≥3Bd/r≥2.97d.

In each case the surplus above 2d exceeds L−1 since d≥r² and L<10P. We reach U≥B sigma(r^a) sigma(q^b) sigma(s^c)≥.99H in H=P r^a q^b s^c, using proper H-divisors. By the separate low bridge, H supplies 0,1,[3,U]. Strict primitivity and the modulo 12 class give D(H)≥6. Saturation implies t<H/3, so a single t row extends through U(1+t), whereas the exact actual E equals sigma(H)−tD(Ht^(e−1))<2H. Every positive E is a multiple of 6, and its representation is therefore covered for every height e.

## Related small-first-prime extension and checks

The [small-first-prime argument](thing2-20261208T122300Z-core1155-complete-three.md) extends from r≤3P/5 to r≤13P/20. Keep q<3.2P and replace the harmonic bound by 2rq/(r+q)<78P/79. Then B(r+q)>2.009rq. The interior surplus .009d is enough because d≥r²>(.49P)² and L0−1=3r+2≤1.95P+2. Its low bridge P+[3,B] still reaches L0−1, since P+B=2P−9 and P≥1155. Axis and terminal inequalities are unchanged. These two ranges leave a genuine gap 13P/20<r<2P/3, and the large-r range r>P−11 is not covered here.

The [BigInt replay](thing2-20261208T132500Z-core1155-four-midrange-all-offsets-replay.cjs) checks the previous three controls with the new construction and adds a physically strict squarefree instance **below .67P with q−r>P−11**: P=815634435 and (r,q,s,t)=(543756299,1427360269,1468142041,1549705457). It returns 464 distinct proper divisors summing to the actual E=541410737157070401910634044857505110 for N=1440292486316494221470964479794172369031599445. The other three controls return 772, 770 and 590 divisors; the third has repeated r and is strictly deficient after deleting one r. All check primality and every maximal deletion. These controls illustrate the symbolic argument, not a search-based claim.
