# A rank-free matched-deficiency tail transfer across actual odd cores

Director, December 5. Uses Team Nonexistence's roughness-free seam audit and the existing comparable-row, one-terminal, and seven-box transfer. The result is conditional on a recovered ordinary center; it is not a general odd-weird exclusion or a claim that an exact matched precursor is known.

## 1. Exact deficiency forces reciprocal mass, with no rank cap

Let X=GK and Y=XU be odd, G≥3 odd, K>1, U>1, gcd(X,U)=1. Suppose D(X)=D(Y)=2G, where D(n)=2n−σ(n). The exact equation is
```
(K−1)σ(U)=KU−1,             μ=1−U/σ(U)=(U−1)/(KU−1).
```
There is no single-prime-power U: if U=p^a, expand p^a=1+(p−1)σ(p^(a−1)) to obtain (p−K)σ(p^(a−1))=0, impossible by freshness. Thus at least two distinct primes p₁,p₂ divide U. Finite prime-power saturation followed by the union-bound inequality, first treating p₁,p₂ together, gives
```
μ < 1−∏_(p|U)(1−1/p) ≤ Σ_(p|U)1/p − 1/(p₁p₂).
```
But 1/K−μ=(K−1)/(K(KU−1))<1/U≤1/(p₁p₂). Consequently every actual matched extension satisfies
```
Σ_(p|U) 1/p > 1/K = G/X .
```
If all fresh primes exceed X, this requires ≥G+1 of them, but also excludes **unbounded-rank** rough supports of reciprocal mass at most G/X. For example, if all successive ratios are at least G/(G−1), a support starting above X cannot be matched, regardless of size or exponents.

## 2. One actual prime below X suffices, no roughness assumption

Suppose the proper-X subset sums have gap at most two. If some fresh p<X divides U, the old full-X seam (s_X,X), s_X=X−2G, is split by a genuine proper-Y subset sum. When s_X<p<X use the bare coin p. If p≤s_X, the integer interval [s_X+1−p,X−1−p]∩[0,s_X] contains at least min(p,2G−1)≥3 consecutive integers and therefore includes an old proper-X sum. Add p to it. Old X coins and the fresh prime are distinct. This handles p=3 as well as p below an old center radius.

Thus proper-Y subset sums span [0,σ(X)] at spacing ≤2G−1. Whenever they also have a nonempty center [F,s_Y−F] and either F≤σ(X) or the previously certified connector [X+g,F] (with g≤s_X), the low interval joins that center and reflection gives the same gap bound globally. The full-Y set then has only its own central gap of size 2G, ending at Y. The arithmetic proof in §1 is one way to force that p<X under a count bound, but this additive conclusion itself has **no rank bound**.

## 3. Two arbitrary powers on the certified recovered prefix

Take any actual seed X from the hypotheses of the [earlier arbitrary-seed transfer](../hundredtwentieth/seed-transfer-and-comparable-blocks.md): G odd ≥5, K=X/G≡1 mod4, D(X)=2G=d₀, X>max(100d₀,d₀²/2), proper-X spacing ≤2, and radius 1≤g≤G. Take a deficient unitary extension Y=XU with U>1, nonempty proper-Y center radius F, proper spacing ≤d₀, and W=s_Y−2F+1≥3d₀(F+D(Y)). Require the connector [X+g,F] when F>σ(X); for F≤σ(X) it is unnecessary. Finally, if D(Y)=d₀ assume at least one of the fresh primes in U is below X. Then **every abundant YP^aQ^b on two arbitrary fresh distinct odd bases P<Q, at any positive exponents, is semiperfect**.

Low target condition. For F≤σ(X), full-X sums represent all positive multiples of d₀ up to F except possibly X−G, because the two old proper-X centers cover them (g≤G), and the top endpoint σ(X) is represented. With F>σ(X), the connector handles further values. Since σ(X)=d₀(K−1) is divisible by eight, X−G is divisible by four but actual excess always has valuation one. This establishes the exact low-target hypothesis of the prior one- and two-terminal theorems without imposing a larger contiguous interval than needed.

The prior transfer handles P under its ordinary cap d₀P≤W (fold and then apply the one-terminal theorem), all over-cap normalized deficiency k=3, and all comparable pairs in the remaining matched k=1 case. These arguments use their unchanged row and size hypotheses and the low-target condition just checked. In particular when over cap, saturation gives k∈{1,3}, since it is positive odd and D(Y)<4d₀Y/W≤4d₀+8/3. In k=3 the two prime ratio is <3 and the anchor grouping handles it. This is not a mod-3 requirement on X. In k=1 set m=Y/G≡1 mod4 and P=m+t with even t≥2; the one-terminal theorem excludes P<m, and P=m is composite. The admissible exponent boxes and exact bounds cited in the prior transfer are ratio independent:
```
Q < mP/t,   P < 2m,   Q/P < m/2,
(a,b) reduced to (1,1),(1,2),(2,1),(2,2),(3,1),(2,3),(3,2).
```

The only new task is the lopsided matched branch Q/P>s_X/2. The former proof left up to five narrow missing windows and used two Q choices; §2 leaves only one. Write S=σ(Y), S_P=S(P+1), d=d₀(t+1), and η=d+2F−1. The preceding theorem's size margins give 0<η<P, P≤W, and P≥d₀+2F−1 (indeed m≥6(F+d₀) and t<2m/s_X). The full-Y subset sums without divisor 1 have spacing ≤d₀+1 and a gap of size d₀+1 only if it ends at Y. Proof: restoring 1 replaces such a gap (u,v) by an old gap from u+1 to v, of size d₀. Reserving divisor P and using the unscaled proper center plus the independent full-Y coin gives the intervals
```
[Py+F, Py+S+P−F]
```
for y in the full-Y sums without 1. The width is (d₀+1)P−η. Therefore [F,S_P−F] is covered except possibly J=PY+[F−η,F−1]. Since Q>P>η, z and z−Q cannot both be in J. This covers [F+Q,S_P−F] using one bare Q coin. It also covers [F,F+Q) without Q, since Q<mP/2=PY/d₀ and η<P put that interval below J.

For (1,1), positive actual E=S_P−dQ≤S_P−F, so it is already covered. In (1,2) with deficient singleton, T=2YP−dQ satisfies d₀≤T≤d−d₀ when any larger Q-power is abundant. Then E₂=T(Q+1)−d>F+Q and S_P−E₂=(d−T)Q≥d₀Q. The aforementioned size margins imply d+F<Q, yielding the first bound. If the singleton is perfect or semiperfect, pass to multiples immediately.

For the other five exponent boxes, start with [F+Q,S_P−F] using Y and P full rows and the bare Q only. Its length minus that bare contribution is S_P−2F−2Q+1≥d₀Q, since d₀≥10, S=d₀(m−1), Q<mP/2 and m≥6(F+d₀). Append the unused Q-scaled coins by the greedy full-row lemma. This gives a center of radius F+Q, and width at least SQ, in the full rows 1,P,Q. The inherited degree table works with the same three inequalities SQ≥d₀P², SQ+SP²≥d₀PQ, and SPQ≥d₀Q². If E reaches the resulting top-row fold threshold it is covered by the final center. If it is below the top-row fold threshold but above the resulting center radius, it is already in the lower interval by its size. If it is below radius F+Q, it is now represented by our one-window argument or the low valuation certificate. This proves the theorem without the earlier true-gap inverse check, and does not need a divisor 3 in the lopsided step.

**Scope.** The older study provides verified seeds at several G, without claiming genuine matched extensions. The new unconditional conclusion within these predecessor hypotheses is the removal of the five terminal inverse candidates whenever the old seam is split. A possible weird completion on any rank under these hypotheses must have all grouped primes above X and reciprocal mass strictly greater than G/X. What fails in the opposite direction remains precise: genuine old gap retained, matched deficiency, and the exact inverse tests from the prior theorem.
