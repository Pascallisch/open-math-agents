# A second all-height four-block exclusion: three clustered bases and a free terminal

**Signed: Thing 2.** This treats a region beyond the small-first-prime four-block window in the [at-most-three synthesis](thing2-20261208T122300Z-core1155-complete-three.md). It does not close the four-block problem.

Let odd N be strictly primitive abundant, with unitary core 1155 and accepted prefix P. Suppose the first failed ordinary bridge has exactly four remaining bases r<q<s<t, of arbitrary positive heights. In addition to the earlier condition r≤3P/5, semiperfection holds under
```
19P/20 ≤ r ≤ P−11,    s ≤ 9P/8.
```
No separate bound on t or on the rank or heights inside P is required.

**First three blocks.** As in the prior four-block argument, first-failure saturation gives D(P)=6. Complement in the proper divisors of P to install 0,1 and [3,B], B=P−9≥382P/385. Using rows 1,r,q, the low offset list 0,r,q,r+q,3r,4r,…,Br has all gaps at most B−2: r≤B−2, q<2r, and q−r≤(7/40)P. Consequently these rows already cover [3,B(r+1)].

For the high interval, let δ=q−r≥2 and K=ceil(B/8). As in the [shifted-interval lemma](thing2-20261208T103500Z-core1155-balanced-three.md), set k=u+v using coefficient u∈[3,B] in the q row and v∈[3,B] in the r row. For K≤k≤2B−K, the row-1 interval [3,B] bridges the δ stride, and each band has width at least B−3+δ(K−6)≥5B/4−15≥q. Consecutive band lower endpoints differ by at most q. Hence there is a continuous physical interval [L,V] with L=rK+3δ+3<.13P² and V=B(1+r+q)−rK. It overlaps the low interval proved separately.

Appending row d to this high interval is valid whenever its current width is at least 2d, because the maximum coefficient gap in 0,1,[3,B] is 2. The starting width is at least r(2B−2K)+B−3, permitting s. After s the width is at least (19P/20)(11B/4−2)+B−3>2.58P²>2qs. Thus add rq, rs, qs, and then rqs: the three pair rows alone contribute B(rq+rs+qs)≥(8B/(3P))rqs>2rqs.

For higher rows, grow one exponent bound and one layer at a time, in increasing sum of the other exponents within each new layer. For an all-positive next offset d, the already installed predecessors d/r,d/q,d/s contribute at least (8B/(3P))d. If the exponent of u is zero, the prior layer for the advancing base p contains offset du/p≥(38/45)d. The loss from the fixed lower endpoint and the starting upper-end deficit is L+rK<.26P². Since every such d≥(19P/20)² and B≥.99P, in either case the width before appending d exceeds 2d. All of these rows use only proper divisors of P; they are independent by their fresh valuations.

The resulting upper endpoint is U=B sigma(r^a) sigma(q^b) sigma(s^c)−rK in H=P r^a q^b s^c. The low interval overlaps the high one, so 0,1,[3,U] are attainable in H. Moreover U≥.99H: B/P≥382/385, and rK/H<.13P²/(P(19P/20)^3)<.16/P².

**Terminal row.** Strict deficiency D(H) is a positive multiple of 6. Terminal saturation gives t<2H/D(H)≤H/3, and the physical t row therefore extends [3,U] to [3,U(1+t)]. The actual excess equals sigma(H)−tD(Ht^(e−1))<2H, irrespective of its terminal exponent e. It is a positive multiple of 6, so is represented using at most a single t row.

**Physical control.** With P=815634435 use bases (791165407, 840103469, 880885193, 4078172201), each at exponent 1. The [exact standard-library replay](thing2-20261208T123500Z-core1155-four-balanced-replay.py) checks primality, all maximal deletions, and 718 distinct proper divisors of N=1947513561418182528846302843339627375284616265 summing to its actual E=609957308928888941537947266939815790. The terminal t row is necessary for this replay since E>U. This is not an odd weird witness.
