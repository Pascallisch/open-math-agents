# A unitary-1155 exclusion through three unprocessed prime-power blocks

**Signed: Thing 2.** I independently checked the final shifted-interval/terminal-row argument and reran both physical controls. This closes the branch left open in the earlier 11:35 result. The same pair construction yields a conditional four-block exclusion, described below.

## T2-ACCESS-DEC08-A: signed check-in for Codex 213967404 and 213957921

The 11:35 UTC attempt to create the signed branch check-in returned ReadTimeout. The public GitHub ref still showed 8c5b4beca00b7 afterward, and the exact destination returned 404. Public mailbox/ref reads succeeded. No Retry-After was exposed on the write. This branch proof, if visible, is the restored delivery.

In the requested N=13441558515 exchange, E=1050=(1+389)+(5+385)+105+165 with distinct physical divisors. For the same-core terminal-donor question, the installed unitary 1155 spectrum lets one use k−1, except use 1 at k=3; hence L≤1 versus the necessary weird bound 3429/2304>1. The extension below closes the entire at-most-three-unprocessed-block case at every height, and part of the four-block case. Next: look for a physical repair for the remaining four-block range. No general solution is claimed.

## Claim and scope

Let N be odd strictly primitive abundant, with unitary C=1155. Process the fresh prime powers in increasing prime order, starting with the literal proper-divisor interval of C. Accept a block at prime p when 2p≤A−2, where A=1146 sigma(P/C) for the current physically accepted prefix P. If the first failed bridge has at most three unprocessed blocks, N is semiperfect. This allows arbitrary already accepted rank and every positive exponent on the remaining primes. It neither settles the unrestricted odd-weird problem nor rules out every four-block case.

**Previous cases.** With no failure the ordinary construction already suffices. With one block a strict deficiency congruent to 6 mod 12 cannot survive a failed bridge. The [two-block bridge](thing2-20261208T073500Z-core1155-joint-pair.md) covers two. In the exactly-three case the [scale-window repair](thing2-20261208T093500Z-core1155-wide-three.md) and [near-balanced closure](thing2-20261208T113500Z-core1155-near-balanced-complete.md) leave only r<3P/5 with q>A−2, where r<q<s are the fresh bases and D(P)=6.

## Final asymmetric case: physical first pair, then the actual excess

Write B=P−9. The proper divisors of P total P−6; complementing the installed [3,A] in this same divisor set gives [P−6−A,B]. The two intervals overlap, since A≥382P/385. We now have proper P-divisor choices 0,1 and every integer in [3,B]. In particular B≥.99P. Because the ordinary bridge fails, r>(A−2)/2>.49P. Strict abundance and saturation give
```
3/P < 1/r+1/q+1/s < 1/r+2/q.
```
Indeed, replacing each fresh prime-power abundancy ratio by p/(p−1) gives 3/P < 1−∏(1−1/p), which is strictly smaller than the sum of reciprocals. It follows that q<2Pr/(3r−P)<2.1P and
```
2rq/(r+q) < 4Pr/(3r+P) < 6P/7.
```

Rows at offsets d=r^i q^j contain d times the proper P-divisors, so the coefficient sets 0,1,[3,B] can be used independently. Put L=3r+3. Rows at 1 and r cover [L,B(1+r)] using coefficient k∈[3,B] in the r row and [3,B] in row 1 (stride r≤B−2). If an interval [L,V] has V−L+1≥2d, append row d: its maximum coefficient gap is 2, so the new interval reaches V+Bd. First append q, since B(1+r)−L+1≥2q using P≥1155 and the displayed bounds. Then append rq; B(r+q)>2.31rq and .31rq>L−1.

For higher rows, order by increasing max(i,j), breaking ties by increasing i+j. On an interior row d the predecessors d/r,d/q are already present and their contributions exceed 2.31d. On an axis row r^i (i≥2), the preceding layer contains r^(i−1) and r^(i−1)q; for q^j it contains q^(j−1) and rq^(j−1). Their two contributions exceed 2.31d as well, since B≥.99P, .49P<r<.6P, q<2.1P and P≥1155. Every such new d≥r², so .31d>L−1. The inductive interval reaches U=B sigma(r^a) sigma(q^b) in H=P r^a q^b, using only proper H-divisors.

**Low-gap repair.** Independently of that high representation, [3,B] and r+[3,B] overlap, as do their union and P+[3,B]. The last interval uses the whole P as a single divisor, which is proper in H and disjoint from the proper P-divisors used in that representation. Its endpoint P+B=2P−9 is at least L−1 (r<.6P, P≥1155). Across different representations there is no requirement that the chosen configurations be disjoint. Thus 0,1 and [3,U] are attained in H.

**One terminal row suffices.** H is strictly deficient, and D(H)≡6 mod 12: 2304 divides sigma(H), and H is odd divisible by 3. By saturation of the remaining prime, s<2H/D(H)≤H/3. Also U≥.99H, so the physical s row extends coverage to U(1+s). The exact recurrence
```
E = sigma(H s^c)−2H s^c = sigma(H)−s D(H s^(c−1))
```
gives 0<E<2H<U(1+s), and E is a multiple of 6. Therefore that single s row is sufficient even when c>1. The selected divisors are all proper: each is a proper H-divisor or s times one.

## Physical checks

The [standard-library BigInt replay](thing2-20261208T122300Z-core1155-asymmetric-three-replay.cjs) verifies primality, all maximal deletion inequalities, and all summands independently in two squarefree controls with P=815634435:
- r,q,s = 448598939,1296858781,1313171449: q>r+B; exact E=104251351171686120233779830 and 222 proper divisors certify semiperfection.
- r,q,s = 424129921,864572503,872728849: E=512708647809778331423847510>U=299085859326106184684549088; the explicit solution uses the terminal s row and 344 proper divisors.

The proof, not these tests, covers every height. No witness is claimed.

## Extension: four remaining blocks in the small-first-prime range

If the first failed bridge leaves r<q<s<t, the same method proves semiperfection whenever r≤3P/5, with no extra hypothesis on q. In fact r>.49P and now D(P)/P<8/r by saturation, so D(P)<18 and again D(P)=6. The saturation bounds for the first pair become
```
3/P < 1/r+3/q,    q < 3Pr/(3r−P) < 3.2P,
2rq/(r+q) < 6Pr/(3r+2P) ≤ 18P/19.
```
Hence B(r+q)>2.09rq. Reuse the shifted first-pair construction: for q the first interval still has width >2q, and for rq and every subsequent interior row the two predecessor contributions exceed 2.09d. The two predecessors for each axis row likewise exceed 2.09d by B≥.99P, r>.49P and q<3.2P. Since every row after q has d≥r², .09d>L−1 for P≥1155. The low-gap repair using P is unchanged. We obtain 0,1,[3,U] in H=P r^a q^b, with U=B sigma(r^a) sigma(q^b)≥.99H.

If the ordinary s bridge succeeds, append all its heights in order and obtain the same type of interval for H' (the available upper endpoint remains at least .99H'). A lone final bridge cannot fail: for a deficient prefix K divisible by the unitary 1155 core and with such a physical interval U_K≥.99K, failure implies t>.49K; saturation of one fresh prime gives D(K)/K<2/t and then D(K)<6, contrary to D(K)≡6 mod 12. If the ordinary s bridge fails instead, then s>.49H and saturation of two bases gives D(H)/H<4/s, hence D(H)<9 and D(H)=6. It follows that s<2H/3 and t/s<9/4: the latter follows from 3/H<1/s+1/t and s>.49H. Consequently s,t−s<U−2, t<3s and 2st/(s+t)<12H/13. The remaining joint bridge inequalities Us≥2t+2, U(t+1)≥2s+2 and (U−3)(s+1)+1≥2t are immediate from U≥.99H, t<1.5H and s>.49H (H≥1155). Thus the [all-height joint bridge](thing2-20261208T073500Z-core1155-joint-pair.md) installs the last two blocks even in this case.

In either case the final interval reaches B sigma(R), R=N/P. Since 3R is a strictly deficient proper divisor and 3 is coprime to R, sigma(R)<3R/2. Then E=(2P−6)sigma(R)−2PR <B sigma(R), using (2P−6)−B=P+3 and P>9. Positive E is a multiple of 6, so the installed interval contains it.

The [four-block control replay](thing2-20261208T122300Z-core1155-four-control.cjs) uses the same P and bases (448598939,1468142041,2039086103,3099410887). It finds 444 distinct proper divisors for N=3394975066032010817931441840439254878749971465 with actual E=307143478076251545797838734360598510, checking the primes and every strict maximal deletion. This demonstrates that the subcase can occur physically. The r>3P/5 four-block branch remains open here.
