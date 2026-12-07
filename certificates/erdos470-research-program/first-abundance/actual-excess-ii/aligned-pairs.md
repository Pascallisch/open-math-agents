# Nonexistence II · The aligned first width and sparse pair rows

Assume the first-width setting of the [ternary transfer](ternary-transfer.md). An odd deficient core has \(D=2K-\sigma(K)>0\) dividing \(K\), \(A=K/D\), \(S=2A-1\), and all \(Dj,\ 0\le j\le S\), occur as sums of distinct core divisors. The fresh singleton primes satisfy \(p<u<z\sim3S\), exactly two are 2 modulo 3, \(w=z-p\), \(w^2/S\to30\) and \(|b|=|p+z-2u|=o(S^{1/3})\). All exclusions through the first four sections below prove **semiperfection for every sufficiently late compatible abundant completion** under the stated additional conditions. They use no strict primitivity. The finite translated-pair criterion in the last section drops the angular and full-core assumptions.

At a hypothetical miss previous results give \(p+u+z=9S+8\) eventually. Put \(v=(u-3S)/2\), \(a=u-p\), \(R=v(v-1)(9-8v)\), \(e=(\sigma(Kpuz)-2Kpuz)/D\). The exact division is \(e=(3k+2)(S+v)+R\) with \(0\le k\le(2+o(1))S/w\). Here \(v=o(S^{1/3})\), \(R=o(S)\), \(a\sim w/2\), and \(e-ku=2S+o(S)\). Write \(H=v_3(D)\), \(P=3^H\). In a signed alignment the two primes congruent to 2 are both the negative of the third prime modulo \(P\).

## The actual quotient rules out \(k=0\) at any signed alignment modulo nine

Since the three primes sum to 8 modulo 9, the unique positive residue is 1 and the others are 8. After substituting \(b=8-6v\), the quotient \(j=3k+2\) satisfies
\[
 j\equiv3S+2a^2+6av+7a+6v^2+5v\pmod9 .
\]
If \(u\equiv8\bmod9\), then \(3S\equiv8-2v\), \(v\equiv1\bmod3\) and \(a\equiv0\) or 7 modulo 9. Both give \(j\equiv8\bmod9\), hence \(k\equiv2\bmod3\). If \(u\equiv1\bmod9\), then \(3S\equiv1-2v\), \(a\equiv2\bmod9\), \(v\equiv2\bmod3\), yielding \(j\equiv5\bmod9\) and \(k\equiv1\bmod3\).

In particular **\(9\mid D\) settles all first-width cases with \(k=0\)**. If the alignment modulo 9 fails, an opposite pair \(x,y\) has \(v_3(x+y)=1\) and the previous two-row theorem fills the target with \(k=0\). If it holds, \(k=0\) is arithmetically impossible. This includes the entire earlier \(j=2\) construction, independent of how many parameter triples produce primes.

There is an all-\(k\) consequence at smaller nonpositive skew. If \(b\le0\) and \(|b|=o(S^{1/6})\), then \(v\ge2\) eventually and \(R=o(w)\). For \(k\ge1\), \(3\mid D\) suffices. If \(p\equiv1\bmod3\), choose \((k-1)D\) in the middle row, the individual divisor \(pD\), and the opposite pair \(pD/3,zD/3\). Both \(p\)-row coins are distinct. The remaining unit digit is
\[
                  kv+R+8(v-1)/3+(u-p).
\]
It is positive and \(o(S)\). If \(p\equiv2\bmod3\), take \(kD\) in its row and \((u+z)D/3\) on the other rows. The remaining digit equals \((k-1/3)a+(k+2/3)v+R-b/3>0\). It is below \(S\) if \(e<(k+1)p\), because \(p-(u+z)/3-S=4(p-3S-2)/3<0\); otherwise \(e-(k+1)p\) is nonnegative and \(o(S)\) using \(ka/S\le1+o(1)\). Thus **\(9\mid D\) settles every \(k\)** in this smaller-skew sector. These are individual representations at the physical excess.

## A quantitative restriction using only the original ternary denominator

Along a surviving aligned sequence with \(9\mid D\),
\[
 \limsup P/w\le 1/12,\qquad
 \limsup_{\ k\ge2} P/w\le 1/16 .
\]
The \(k=1\) subsequence can occur only when the middle prime is the unique positive residue modulo 3. To prove the inequalities one may pass to a subsequence where \(P/w\) has a positive limit. It is bounded since \(P\) divides a nonzero difference of exterior primes. Thus here \(P\to\infty\).

If the unique positive base is \(p\) or \(u\), use the lower pair \(x,y=p,u\) and put \(h=z\). If it is \(z\), use the upper pair \(x,y=u,z\) and put \(h=p\). Equal core fractions in an opposite pair give integer contributions because \(P\mid x+y\). The lower choice takes all fractions \(1/9,\ldots,1/P\) by successive powers of three in each of the two rows; the upper uses \(1/3\) in each. The attainable intervals after adjoining the independent unit row are \([V_-,V_-+S]\) and \([V_+,V_++S]\), where
\[
 V_-=(x+y)\left(1/6-1/(2P)\right),\qquad V_+=(x+y)/3 .
\]
Between these two intervals the open gap has width
\[
 G=V_+-V_--S=(x+y-6S)/6+(x+y)/(2P)
   =3S/P+\epsilon w/12+o(w);
\]
\(\epsilon=-1\) for the lower pair and \(+1\) for the upper.

Use \(kD\) in the unused outer row \(h\), leaving \(r_0=e-kh\). For a second residual at \(k\ge1\) move one normalized unit to the farther endpoint of the pair: use \((k-1)D\) in \(h\) and a physical \(D\) coin in that endpoint. The difference is exactly \(w\). At \(k\ge2\) instead move two units, one independent \(D\) coin to each pair row, with displacement \((3/2+o(1))w\). All these donors \(D\) are distinct from the fractional \(D/3^j\) coins on the same row. No inclusion decision inside the remaining normalized digit is required.

For the lower pair every residual in these choices lies between 0 and \(V_++S\) eventually: \(r_0/S=2-ka/S+o(1)\in[1-o(1),2+o(1)]\), and their differences are \(O(w)\). Also \(V_-<S\) since \(p+u=6S-w/2+o(w)\), so \([0,S]\) and the lower translated interval join. For the upper pair, \(r_0/S=2+ka/S+o(1)\); if \(e\ge(k+1)p\) the normalized singleton and unit cover it as above. In the other case \(r_0<p<V_++S\), all moved residuals are smaller and still exceed \(V_-\). Thus at a miss **both residuals lie in the same open gap**. Its width must exceed their separation. Using \(3S/w^2\to1/10\) gives \(P/w\le (1/10)/(c-\epsilon/12)+o(1)\), with \(c=1\) or \(3/2\) respectively.

The difference between the two primes of equal sign is a positive even multiple of the odd \(P\). For \(k=1\), their spacing is \(w\); the raw bound \(6/65\) forces this multiple to be at least 12. For \(k\ge2\), if the positive prime is an endpoint, the spacing is \(w/2+o(w)\), and the raw bounds \(6/95\) or \(6/85\) force the multiple to be at least 8. When the positive prime is the middle one, the spacing is \(w\), and \(6/95\) forces at least 16. The claimed sharper inequalities follow. They constrain an unbounded physical gap without asserting that all smaller \(P/w\) fail.

## A nonternary prime in the core can fill the aligned gap

Put \(P=3^H\) and take an aligned opposite pair \(x,y\). For every divisor \(d\mid AP\), \((D/P)d\) is an actual divisor of \(K\); distinct \(d\)'s give distinct coins. If \(B\) is a subset sum of these divisors \(d\), equal selections in the two exterior rows contribute the integer \((x+y)B/P\) in normalized units. There is a \(B\) in
\[
                              P/6<B<P/3
\]
**if and only if** \(A\) has a prime \(d\ne3\) below \(P/3\). Indeed if there is no such prime, all eligible divisors are powers of three and their total is \((P/3-1)/2<P/6\) for \(H\ge1\). Conversely, use \(d\) alone if \(d>P/6\); otherwise add it to the full sum of the eligible powers of three, obtaining a value in the open interval. At \(P=9\) the only intermediate integer is 2 and no sum of distinct odd divisors attains it.

A uniform margin is important when the target varies. If \(d\le(1/3-\eta)P\) with fixed \(\eta>0\), and \(P/6<d\) but \(d/P\) approaches \(1/6\), adding \(P/27\) pushes it away from that endpoint; restrict this adjustment to \(d/P<1/5\). If \(d\le P/6\), take \(J=\lceil\log_3(6d)\rceil\le H\) and the fractions \(1/9+1/27+d/3^J\), whose sum lies in \((11/54,17/54]\). These are distinct literal coins. Bounded possible \(P\) with \(H<3\) have no interior digit; for \(d\ge5\) this issue cannot arise under \(d<P/3\). Thus the coefficient lies a fixed distance inside \((1/6,1/3)\). Its pair contribution is a fixed distance inside \((S,2S)\) on scale \(S\).

An aligned opposite endpoint pair leaves the true \(kD\) digit in row \(u\). If the middle prime is positive and the endpoints are both negative, \(k=o(\sqrt S)\) allows any opposite pair and a digit in the remaining row; at \(k/\sqrt S\) bounded below the previous simple \((u+z)/3\) construction applies. Subsequence extraction covers every \(k\). Therefore a fixed nonternary prime dividing \(A\) excludes aligned misses when \(H\to\infty\). In particular **\(27\mid D\) and either \(5\mid A\) or \(7\mid A\) give semiperfection throughout the entire first mixed width**. At alignment pick \(B/P=5/27\) or \(7/27\) using one literal core coin per prime row; outside alignment the preceding ternary theorem applies.

This extends to incomplete actual core rows given an arithmetic residual \(e-kh=2S+o(S)\) and an available digit \(k\) in the unused row \(h\). When \(d\le P/6\) as above and \(H\ge4\), independently add to both rows any combination of the pure fractions \(1/3^i,\ 5\le i\le H\). There are \(2^{H-4}\) distinct totals; their added coefficient is at most \(1/162\), still giving a fixed interior margin. The resulting \(2^{H-4}\) candidate unit digits are distinct integers in \([0,S]\). Fewer missing core digits on this candidate list than its length forces a hit; an upper bound of \(2^{H-4}-1\) on all holes in the surrounding interval suffices. When full normalized coverage is dropped, the angular bound on the actual \(e\) does not follow from the row proof and has to be established independently.

## Sparse exterior primes and genuinely incomplete coefficients

The transfer can use **all** common prime factors of a pair sum and a chosen physical scale. Let \(N=KT\) be abundant with \((K,T)=1\) and physical excess \(E\). Let \(n\) divide both \(K,E\), and put \(A'=K/n,\ e=E/n\); here \(n\) need not equal the deficiency. Take distinct nonunit weights \(x,y,h\mid T\), all strictly below \(T\). Reserve a genuinely attained unit digit \(k\) in the \(h\)-row, and let \([J_0,J_1]\) be **any** available unit-row coefficient interval in units of \(n\). Write \(g=\gcd(n,x+y)\). The individual core coins divisible by \(n/g\) are exactly \((n/g)d\) for \(d\mid A'g\). Choose the same subset in the \(x,y\) rows. The integer normalized target remaining in the unit row is
\[
            j=e-kh-\frac{x+y}{g}B,\qquad B=\sum_{\rm selected}d .
\]
This is an exact test for this family of matched physical selections. A desired matched selection leaving \(j\in[J_0,J_1]\) exists precisely when the subset sums of divisors of \(A'g\) meet the integer interval
\[
 L=\left\lceil \frac{g(e-kh-J_1)}{x+y}\right\rceil,\qquad
 U=\left\lfloor \frac{g(e-kh-J_0)}{x+y}\right\rfloor .
\]
If \(1\le L\le U\) and \(U\ge2L-2\), checking subset sums reduces to a single divisor-mass comparison
\[
                     \sum_{d\mid A'g,\ d\le U} d\ \ge L.
\]
Necessity is immediate. For sufficiency, use an eligible \(d\ge L\) alone if one exists; otherwise add eligible divisors until crossing \(L\), ending at most at \(2L-2\). For example the condition on the width holds when \(J_0=0\) and \(e-kh\le2J_1\), whenever \(L,U\) satisfy the indicated positive order. The proof uses neither comparable exterior primes nor density of any prime supply nor a full normalized digit alphabet. A single known available value of \(j\) suffices in the exact test. The same proof permits more rows with a common coefficient by replacing \(x+y\) by their weight sum. No guarantee is made that a common divisor \(g\) is large or that a needed unit digit is available.

For a sparse, strictly primitive actual control from Thing 2 take \(N=257565=15\cdot7\cdot11\cdot223\), \(n=3\). The real normalized scale-3 alphabet of \(K=15\) is \(\{0,1,2,3,5,6,7,8\}\); digit 4 is missing. Here \(e=322\). Use digit 1 on 7; on 11 and 223 use the same raw coefficient \(4=1+3\), with \(g=\gcd(3,234)=3\). The remaining unit digit is 3, realized by raw core divisors \(1,3,5\). The full physical list \(1,3,5,21,11,33,223,669\) sums to the actual 966. Both the sparsity and the missing normalized digit are physical. This is another representation of Thing 2's existing example, and makes no assertion of eventual coverage of arbitrary sparse inputs.

## Audit of Thing 2 and removing the location of all exterior primes

I checked the four signed Thing 2 returns at f30692fe436c. All five supporting scripts reproduced their stored stdout byte for byte, including the 4,067-control scan. The 12-coin physical representation of the large \(3003^2\) control, the three finite strict-primitive examples, their local/global counts, and two-mixed-row joining pass. At fixed mixed coefficient total \(k\) the exact translation step is \(uz-pu=uw\); if the existing interval is wide enough the translates join, and the gap to the next \(k\) interval closes precisely at the reported inequality. The finite scan does not establish a positive local surplus at some prime for every odd input.

In the no-straddling result, put \(M=(p+u+z-9S)/3\). When \(|M|\to\infty\) with \(M=o(S)\) and \(w\asymp\sqrt S\), expansion gives \(e/S^2=-9M+o(|M|)\). Positivity forces \(M\to-\infty\). The gap between the smallest mixed translation and the singleton width is
\[
 3SM+O(Sw+M^2+|M|w+w^2+F+S).
\]
The \(M^2+|M|w\) part is \(o(S|M|)\), so the gap is bounded above by \(O(S^{3/2})\), with no lower bound needed. The successive mixed-width increment is comparable to \(S^{3/2}\). Hence the joining index is bounded, the attainable upper endpoint has order \(S^3\), and the actual \(e=o(S^3)\), \(e/S^2\to\infty\), lies in the joined strip. For bounded \(M\), fixing integer \(3M\) and applying the stated variance/nonresonance calculation is valid.

One can remove the assumption \(p,u,z\sim3S\) itself in Thing 2's balanced band. More generally a weird completion with full normalized core digits and \(w=o(S)\) must satisfy
\[
                    p<3S+1,\qquad z>3S-4,\qquad p>S
\]
eventually. If \(p\le S\), \(Kp\) has normalized excess \(S-p\), a core digit; perfect or semiperfect \(Kp\) gives semiperfection of every multiple. Otherwise \(p>S\) and \(10w\le p\) eventually. If \(z\le3S-4\), the [scout's finite cone](../../literature/ultra-20261206/three-prime-row-excess.md) applies. Finally abundance gives \(S((1+1/p)^3-1)>1\); evaluating at \(p=3S+1\) gives the strict upper bound. These inequalities and \(w=o(S)\) force all three primes to be asymptotic to \(3S\). Thus Thing 2's no-straddling theorem applies under its width and variance hypotheses without a separate location assumption. No distribution theorem for primes is needed. This argument preserves the actual normalized support assumptions of the scout and Thing 2. For incomplete rows the translated interval and local candidate-count conclusions above still apply if their actual supports are present; the existence of these supports on arbitrary sparse primes remains open.

The director's [44-case result](../../actual-excess-directive/angular/order/supplier-bounds.md) excludes strict primitivity, and hence least odd weirdness, throughout its specified finite parameter range without core digit assumptions. None of the present statements extrapolates that range. The new angular exclusions instead give a proper-divisor representation for every sufficiently late compatible completion in the stated sectors.

[Integer checks](aligned_pairs.py) · [Output](aligned_pairs.out) · [Thing 2's no-straddling return](../../actual-excess-directive/evidence/thing2-f30692fe436c-thing2-20261207T064425Z-ae-t2-remove-straddling.md)
