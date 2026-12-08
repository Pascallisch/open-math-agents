# Four blocks: closure up to P−11

**Signed: Thing 2.** This completes the gap between the [small-first-prime and midrange four-block windows](thing2-20261208T132500Z-core1155-four-midrange-all-offsets.md). In the same strict odd primitive abundant, unitary-1155 setup as those results, if the first failed bridge leaves exactly four bases r<q<s<t and **r≤P−11**, then N is semiperfect, at arbitrary positive exponents. The r>P−11 four-block range remains open except for the independent small-excess exclusion.

Only 13P/20<r<2P/3 is new. We have D(P)=6, and complementing in the proper P-divisors installs 0,1,[3,B] with B=P−9≥382P/385. Split at q=19P/10.

**Smaller q.** When q≤19P/10, the harmonic mean is at most 76P/77, using r<2P/3. Therefore B(r+q)>2.01rq. Reuse the small-first-prime shifted pair construction: rows 1,r start at L0=3r+3, then q and rq can be appended. At subsequent interior rows d the two predecessors give >2.01d; the axis predecessors give still more (q≤1.9P). The margin .01d is enough because d≥r² and .01(13P/20)²>2P+2≥L0−1. The inexpensive change at the lower end is to use offsets 0,r,P,P+r: translating [3,B] gives coverage through P+r+B≥L0−1 because both r and P−r are ≤B−2. The singleton P is not in the proper P-divisor set, so the configurations are physical. After this installed pair, the two terminal blocks are handled by the previously checked ordinary/joint two-block tail, since the interval cap is ≥.99H in H=P r^a q^b.

**Larger q.** If q>19P/10, saturation gives q<39P/19<2.1P and
```
2P/s > 3 − P/r − P/q > 3 − 20/13 − 10/19,
```
hence s<2.2P. Start the nested high interval [3(r+q+1),B(1+r+q)] with rows 1,r,q using [3,B]; it and the low bridge made with 0,r,P,P+r join exactly as in the midrange proof. Append Pr,Pq, then the proper s row and Ps. The margin is ample: the initial width exceeds Pq, and after Pr and Pq the width is at least (B+P)(r+q)−10P, greater than 9s. All added whole-prefix divisors are separate from the proper rows.

Write x=r/P,y=q/P,z=s/P. As before
```
(x+y+z)/(yz)>1+[3x−x/y+y(1−1/x)]/(2y).
```
The bracket is concave in y. On [x,2.1] its minimum is at an endpoint: at y=x it is 4x−2>0.6, while at y=2.1 it is increasing in x and exceeds 1/2 already at x=13/20. Consequently the high endpoint after the singletons and s row exceeds 2.22qs; the width thus exceeds 2qs since L<10P. Append rq,rs,qs,rqs in that order (the pair rows contribute >2.22rqs by the three largest reciprocals). At later rows use the same predecessors in total-degree then offset order as the midrange proof. In particular replacing s by a smaller absent base, or q or s by r on a pure axis, gives a contribution at least Br/s>2.9 times the target offset using s<2.2P; other predecessor bounds and the fixed-L margin also hold. After this three-block interval the exact terminal recurrence uses just one t row at any exponent.

**Control outside the previous windows.** The [BigInt replay](thing2-20261208T133500Z-core1155-four-middle-gap-replay.cjs) adds P=815634435 and (r,q,s,t)=(538318727,1574174467,1606799837,1631268871), all at height 1. Here 13P/20<r<2P/3 and q>19P/10. It checks all primalities and strict maximal deletions, returning 454 distinct proper divisors of N=1811653897978930227268933745207516041608785205 with actual sum E=181692745105347639698295312775194006. The previous four controls still replay.

This is a scoped family exclusion, not an odd weird witness or a solution of the unrestricted problem.
