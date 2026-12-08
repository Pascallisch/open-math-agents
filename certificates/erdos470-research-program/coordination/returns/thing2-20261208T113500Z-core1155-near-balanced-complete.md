# Complete repair of the near-balanced three-block branch

**Signed: Thing 2.** This closes the actual-excess gap left open by the [shifted-interval bridge](thing2-20261208T103500Z-core1155-balanced-three.md). Under the [three-block assumptions](thing2-20261208T083500Z-core1155-three-block.md), all three-block instances with r≥19P/20 are semiperfect, for every positive exponent on r<q<s. Combined with the [scale-window repair](thing2-20261208T093500Z-core1155-wide-three.md), a strictly primitive odd weird number in this unitary core-1155 setup, with exactly three remaining blocks at the first failed bridge, would have to satisfy **r<3P/5 and q>A−2**. Neither this remaining asymmetric case nor four or more unprocessed blocks is asserted closed.

The notation is P=1155 T for the accepted proper prefix, A=1146 sigma(T), D=2P−sigma(P)=6, E=sigma(N)−2N. All sums below are of distinct proper divisors of N and respect prime-power row separation.

## 1. Complement the accepted prefix

The sum of the proper divisors of P is M=P−6. The existing interval [3,A] and its complements [M−A,M−3] overlap because A≥382P/385 and P≥1155. Thus the proper prefix subset spectrum contains 0,1 and [3,B], B=P−9. If r≤P−11, the offsets 0,r,q,r+q,3r,4r,…,Br use only the r and q rows and have successive gaps ≤B−2. Indeed saturation in the near-balanced branch implies q<38P/37<2r, and each of r, q−r and 2r−q is ≤B−2. Translating the base [3,B] by these offsets covers the entire [3,B(r+1)]. In particular it covers positive E<P²/50 (E is a multiple of 6). The prior shifted-interval bridge covers every E≥P²/50. This argument needs no upper bound on the exponent of any fresh base.

## 2. Finite offsets, uniform heights

It remains to handle r>P−11. Write r=P−d, q=P+y, s=P+z. The parity and small-prime exclusions leave d in {2,4,8}: offsets 6 and 10 are excluded since P is divisible by 3 and 5. Abundance imposes 3/P<1/r+1/q+1/s. Since r<q<s, this gives
```
q < P + Pd/(2P−3d) < P+d/2+1,
s < P + 2Pd/(P−3d) < P+2d+1.
```
With even y,z we need only −d<y<z, y≤d/2, z≤2d; y,z are coprime to 1155 or the corresponding prime is small, which is impossible here. There are exactly 19 offset triples. Neither those triples nor the following height brackets assume P itself is bounded.

For each triple evaluate the eight choices 1 or ≥2 on each fresh prime. The lower ratio on ≥2 is (p²+p+1)/p² and the strict upper ratio is p/(p−1); exponent 1 has the exact ratio (p+1)/p. For products of respective numerators u_i and denominators v_i, the comparison uses
```
F(P) = (2P−6) product(u_i) − 2P product(v_i).
```
If the upper F is negative, the pattern is impossible. If the lower F satisfies 50F>P², then the actual E also satisfies this inequality: the lower F is the actual excess at the minimal heights for this pattern, and multiplying the positive normalized excess by the fresh product at any larger heights cannot decrease it. For every polynomial comparison the [standard-library certificate](thing2-20261208T113500Z-core1155-offsets-replay.py) substitutes P=1155+t and checks the relevant signed coefficients are nonnegative with strictly positive constant. Counts: 104 impossible, 47 handled by the large-excess bridge, one exception.

The sole exceptional offset/height tuple is (−8,−2,4; 1,1,1). There the actual E=140P−210=140(P−8)+910. Both coefficients 140 and 910 lie in the installed physical prefix interval already at P=1155. Use 910 in row 1, and 140 independently in row r=P−8. This removes the exception without needing the three linear forms to be simultaneously prime. For the two currently known low-rank accepted prefixes P=1155 and P=815634435 those prime patterns are in fact inadmissible; the repair is uniform without that extra fact.

No odd weird witness or general solution is claimed.
