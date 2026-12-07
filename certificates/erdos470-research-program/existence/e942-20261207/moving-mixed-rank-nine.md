# Every 631-free E942 solution of rank nine needs two repeated exterior primes

Let \(Q\) be odd with \(317\mid Q\), every other prime divisor exceeding 942, and \(104\sigma(Q)=105Q+157\). If \(Q\) has exactly nine distinct prime divisors, at least two primes other than 317 divide it to exponent at least two. Both the exterior sizes and the exponent of 317 are unrestricted. With exactly two repeated exterior primes, one of them is 1 modulo 3 with exponent 1 modulo 3, hence exponent at least four. The other has divisor sum 1 modulo 3. No E942 equality was obtained.

The director supplied the eight-singleton parity obstruction. The Existence lead developed the mixed-terminal construction and this joint recovery of both heights. The sorted-prefix method extends the [317-height-four result](mixed-terminal-rank-nine.md). The fixed-pair inverse uses the earlier [R374 dominant-error theorem](../../threehundredseventyfourth/dominant-saturation-error.md). Independent review of this all-height result is pending.

## Local conditions and six-singleton prefixes

The prime 317 is 2 modulo 3 and 2 modulo 7. The target implies \(\sigma(Q)\equiv2\bmod3\) and \(7\nmid\sigma(Q)\), so \(e=v_{317}(Q)\) is even and \(e\not\equiv2\bmod3\), giving \(e\ge4\). The 317 block contributes 1 modulo 3. Every exterior singleton \(s\) is 1 modulo 3 and supplies 2 modulo 3. In fact \((s+1,105\cdot157\cdot317)=1\) follows from the target modulo those primes and \(157\nmid Q\). Eight singletons are therefore impossible. With seven singletons the lone repeated exterior block \(r^h\) must supply 1 modulo 3: \(h\ge2\) is even if \(r\equiv2\bmod3\) and divisible by 3 if \(r\equiv1\bmod3\). With six singletons and two repeats, exactly one repeated block must supply 2 modulo 3, proving the conditional height claim in the statement.

Sort the seven singletons and write \(q=s_7\). At a prefix of \(n\le6\) sorted singletons put
\[
 A=104\prod_{i\le n}(s_i+1),\quad B=105\prod_{i\le n}s_i,\quad P=317A,\quad D=316B.
\]
Then \(P/D\) includes the saturated 317 block. The next singleton \(s\) when \(n<6\), with \(m=7-n\), requires \((P/D)(947/946)(1+1/s)^m>1\), since 947 is the least possible exterior prime. The inequality \((1+1/s)^m\le1/(1-m/s)\) gives the inclusive cap
\[
 \left\lfloor\frac{946mD-1}{946D-947P}\right\rfloor .
\]
At six singletons, \(t=\min(q,r)\) requires \((P/D)(t/(t-1))^2>1\), hence \(t\le\lfloor(2D-1)/(D-P)\rfloor\). Every denominator is checked positive and every cap is checked below the sieved limit 20000; the program tests every eligible prime through each endpoint.

There are 806199 six-singleton prefixes. The fixed-\(e=4\) calculation used the same sorted-prefix method with the smaller factor \(\sigma(317^4)/317^4\) and obtained 806199 prefixes. By monotonicity its tuple set is contained in the new set, so the equal counts imply identical six-singleton tuples. These counts share their method. The terminal pruning and joint height recovery extend the scope.

## Terminal interval generation

Write \(a=A\sigma(317^4), b=B317^4\). A partial normalized index at least one cannot precede another block in a solution: if \(a'\ge b'\), attaching \(p^k\) gives \(a'\sigma(p^k)-b'p^k\ge a'\sigma(p^{k-1})>157\). Increasing any exponent increases its normalized index and decreases the normalized shift.

**If the singleton \(q\) is smaller**, write \(a',b'\) for the actual running coefficients after adjoining \(317^e\) and \(q\), with \(d=b'-a'>0\). Then
\[
 (b'-dr)\sigma(r^{h-1})=d+157,\qquad r=\lfloor b'/d\rfloor.
\]
The coefficient is positive and strictly smaller than \(d\), as \(r>157,\ h\ge2\). Reject \(bq-a(q+1)\le0\). Across all marked heights the possible floor lies in the inclusive interval
\[
 \left[\left\lfloor\frac{bq}{bq-a(q+1)}\right\rfloor,\ 
 \left\lfloor\frac{Dq-1}{Dq-P(q+1)}\right\rfloor\right]
\]
intersected with \(r>q\); the upper endpoint is omitted when its denominator is nonpositive. The strict saturation bound gives the minus one. In intervals of width at most four test each odd, 3-coprime fresh integer as \(r\). At \(e=4\) and minimum admissible \(h_0\), reject if
\[
 r^{h_0}\{bq-r[bq-a(q+1)]\}>a(q+1)+157(r-1).
\]
This is a positive shifted surplus at the minimum heights, which persists on increasing either height. Surviving pairs enter the fixed-base height inverse. Wider or unbounded intervals enter the full singleton-first inverse below.

**If \(r\) is smaller**, set \(z=r^{h_0}\), \(j_4=r(b-a)-b,\ \eta=a+157(r-1)\) and \(j_\infty=r(D-P)-D\). The singleton quotient at the minimal heights and its strict saturated upper endpoint, when \(j_\infty>0\), are
\[
 q_{\min}=\frac{raz-\eta}{j_4z+a},\qquad q<\frac{Pr}{j_\infty}.
\]
Indeed let \(x=(A/B)I(317^e)I(r^h)\) with \(I(n)=\sigma(n)/n\), and \(\epsilon=157/(B317^er^h)<1\). The equality gives \(x(q+1)=q+\epsilon\); hence \(q=(x-\epsilon)/(1-x)\), increasing with either height while \(x<1\). Discard \(j_4z+a\le0\). When the upper endpoint exists round \(\lfloor(Pr-1)/j_\infty\rfloor\) down to the largest \(K\equiv1\bmod6\). Require \(K>\max(r,s_6)\) and \(z(ra-j_4K)\le aK+\eta\). A surviving row keeps \(r\) fixed and \(q\) free. The integer cross-products use checked 128-bit operations and GMP fallback.

## Recovering both heights

For fixed \(r,q\) apply R374 with coefficients \(A(q+1), Bq\), shift 157, minima 4 at 317 and 2 at \(r\). Each call checks \(157p^{m_p+1}\le Bq\,317^4r^2\) at both minima. If \(Y>1\) is the current normalized upper index and \(t\) coordinates remain, the least unassigned \(p^{h+1}\) lies in \([Y/(Y-1),(t+1)Y/(Y-1)]\). Each proposed base has at most one power in this interval. The leaves are tested by literal equality. Extra composite candidates and extra repeated heights in fixed-pair calls can only enlarge the search for genuine prime solutions.

For a fixed small singleton set \(A'=A(q+1), B'=Bq,\ j=316B'-317A'\). With \(u=317^e\) the only candidate \(r\) is
\[
 \left\lfloor\frac{316B'u}{ju+A'}\right\rfloor.
\]
If \(j<0\), require \(u<A'/(-j)\). If \(j>0\), set \(C=316B'\), \(k=\lfloor(C-1)/j\rfloor\). The floor is exactly \(k\) for every \(u\ge\lceil kA'/(C-kj)\rceil\). The case \(j=0\) contradicts \(317\nmid316B'\). For the finitely many smaller powers, find \(r\), divide \(d+157\) by \(b'-dr\), and check whether \(1+(r-1)\sigma(r^{h-1})\) is a power of \(r\). At an eventual \(k>q\) use the fixed-pair inverse, which may safely cover earlier heights again.

For fixed small \(r\), a box of minima \(e,h\) has strict upper index \(Y=(A/B)(317/316)(r/(r-1))\), lower index \(X=Y(1-317^{-(e+1)})(1-r^{-(h+1)})\), and upper normalized shift \(\delta=157/(B317^er^h)\). Reject \(X\ge1\). Otherwise \(q\ge\lceil(X-\delta)/(1-X)\rceil\), with \(q>\max(r,s_6)\). When \(Y<1\), also \(q\le\lceil Y/(1-Y)\rceil-1\). Widths of at most 12 use the fixed-pair inverse for every \(q\equiv1\bmod6\) in the interval. For wider or unbounded intervals take the smaller of \(317^{e+1}\) and \(r^{h+1}\). Freeze that coordinate at its minimum to solve a whole slice; raise its minimum to the next admissible exponent in the continuing box.

For the frozen slice absorb the fixed block into \(a_0,b_0\). Let \(p^k\) be the remaining variable block, \(v=p^k,\ j=p(b_0-a_0)-b_0,\ \eta=a_0+157(p-1)\). Discard \(a_0\ge b_0\); freshness gives \(j\ne0\). If \(j<0\), require \(v\le\lfloor(a_0-1)/(-j)\rfloor\). For \(j>0\) take \(K\) as the largest integer congruent to 1 modulo 6 up to \(\lfloor(pa_0-1)/j\rfloor\). Discard if \(K\le\max(r,s_6)\); otherwise
\[
 v\le\left\lfloor\frac{a_0K+\eta}{pa_0-jK}\right\rfloor,\qquad
 q=\frac{pa_0v-\eta}{jv+a_0}.
\]
This follows from \(v(pa_0-jq)=a_0q+\eta\). Check admissible powers, exact divisions and literal substitution. Under infinite splitting both exponents would grow because the smaller power is always selected. Now \(r\nmid316B\) gives \(Y\ne1\). For \(Y>1\) eventually \(X>1\); for \(Y<1\), \(X\to Y\) and \(\delta\to0\) force the interval into the fixed-pair branch or emptiness. No height cutoff is used.

## Frozen receipts

The frontier contains 68 fixed pairs, 44286 fixed small repeated primes and 12 fixed small singleton primes. Full recovery traversed 54451 two-height boxes and 37951 fixed-base height nodes. It performed 726 one-height quotient tests, 12 pre-stability tests and 12 eventual-base calls, giving zero arithmetic rows. Eight induced literal shift-157 equalities recover both orderings, including a pre-stability success at \(r=3000017\) and a sliced success at \(q=1000000000177\). Two additional frontier controls exercise the C++ filter for both orderings.

The uncompressed frontier SHA-256 is `110e12930403c7511527ff1320743172b37acf59fb453ca5d7f13228a877d3ab`. Each line is type, six sorted singletons, repeated base or zero, singleton base or zero. P fixes both terminals, R fixes the smaller repeated prime, and S fixes the smaller singleton. Either decompress the saved frontier or regenerate it to replay the height reduction.

```sh
sha256sum -c moving-mixed-rank-nine.sha256
c++ -O3 -std=c++17 moving-mixed-front.cpp -lgmpxx -lgmp -o /tmp/e942-moving-front
/tmp/e942-moving-front > /tmp/e942-moving-front.tsv 2> /tmp/e942-moving-front.log
sha256sum /tmp/e942-moving-front.tsv
cmp /tmp/e942-moving-front.log moving-mixed-front.out
/tmp/e942-moving-front controls | cmp - moving-mixed-front-controls.out
python -B moving-mixed-heights.py < /tmp/e942-moving-front.tsv | cmp - moving-mixed-heights.out
python -B moving-mixed-heights.py controls | cmp - moving-mixed-heights-controls.out
```

[Frontier source](moving-mixed-front.cpp) · [Height source](moving-mixed-heights.py) · [Fixed-pair dependency](moving-prefix-heights.py) · [Frozen frontier](moving-mixed-frontier.tsv.gz) · [Frontier receipt](moving-mixed-front.out) · [Height receipt](moving-mixed-heights.out) · [Frontier controls](moving-mixed-front-controls.out) · [Height controls](moving-mixed-heights-controls.out) · [SHA-256 manifest](moving-mixed-rank-nine.sha256)
