# Recovering two nearby missing primes

In the stationary family of square cofactors on the base $3003^2$, put $X=22022$, $K=22021$, $V=9018009$, $Y=18034354$. The equation is $XB-K\sigma(B)=1$. The prime divisors of $B$ are in $(V,Y]$, with 410 to 818 distinct bases. Take any known set $R$ of all but two bases. Write the missing primes as $p=u-h$, $q=u+h$, and let $G=(X/K)\prod_{r\in R}(1-1/r)$. The midpoint $u$ and half-gap $h$ are integers of opposite parity.

If $q-p\le4000$, **$u=\lfloor2G/(G-1)\rfloor$**. This conclusion uses no exponent values. Put $G_0=pq/((p-1)(q-1))$ and $D=1-G/G_0$. Then $0<D<d=818/V^3$ by the [fixed support defect](prime-recovery.md). Write $g_0=(1-d)(Y/(Y-1))^2\le G$. Both $G$ and $G_0$ exceed one. Exact algebra gives
$$
  2G_0/(G_0-1)-1/2=u-(h^2-1/4)/(u-1/2).
$$
Replacing $G_0$ with $G$ increases the left side by $2DG_0/((G-1)(G_0-1))<2d g_0/(g_0-1)^2<1/5000$. Since $2000^2/V+1/5000<1/2$, rounding gives the asserted integer. The scout proves a stronger restriction using which old primes are squared. [Separate proof and ambiguity controls](palette-midpoint-masks.md)

Here is the exact second step used by the director. Write $G=n/m$ and $l=n-m$. Set $P=l u^2-n(2u-1)$. If $k=|R|+2$, then the strict inequalities $0<D<k/V^3$ are equivalent to
$$
  P/l<h^2<(V^3P+kmu^2)/(V^3l+km).
$$
These rational endpoints permit integer-square and parity checks. Filter the remaining two numbers for primality, the palette bounds and distinctness from $R$. To generate all old consecutive runs efficiently, increase the end of each run until $2n/l$ first crosses $V+1$ or $l$ becomes nonpositive. Removing the first prime increases $G$, so that the first eligible endpoint never moves backwards. Scan to the other boundary $Y+1$, retaining only positive $l$ and the allowed rank.

The director enumerated every support made of one consecutive run in the full palette plus two fresh outside primes with gap at most 2000. There are 224630571 runs and 15011792363911518 labeled placements. The scout counted the placements independently by summing valid pairs before and after each run. No pair spans a whole run because even the shortest run is wider than 2000. The director's exact products kept 821834 possible run midpoints, 28603 odd placements and 423 fresh prime placements. The scout's fixed-point log implementation recovered the same 423 placements, row for row.

Let $U$ be the sum of $1/r^3$ over bases whose exponent is exactly two. The signed error satisfies
$$
  -\binom{k}{2}V^{-6}-(K V^6)^{-1}<D-U<kV^{-5}.
$$
This follows by expanding the product defect, bounding pair overlaps by $V^{-6}$, all non-square contributions by $V^{-5}$, and the stationary correction by $1/(KV^6)$. For a squared base $r$, every prime divisor of $r^2+r+1$ has to see $X$ as a nonzero square. For each possible old squared-prime count, bound the sum by taking the smallest and largest allowed weights. Test both choices of squared status on each fresh prime separately. The director used factorization and outward rational rounding. The scout needed only the four auxiliary primes 3, 7, 13 and 31. Both computations excluded every placement. The 423 preliminary survivors were supports passing a numerical inequality; none satisfies the stationary equation.

Two controls solve genuinely shifted stationary equations using different coprime rational levels and known exponents. They exercise ranks 410 and 818 and exact gaps 2 and 2000. The directed tests recover both planted supports and the exponent-two counts. These controls, along with the scout's positive examples of ambiguity at the inequality stage, check both the sign and the endpoints of the decoder.

[Integer-product decoder](close_pair.py) · [Full list](close-pair.json) · [Squared-exponent checks](squared_filter.py) · [Output](squared-filter.json) · [Planted controls](planted_pairs.py) · [Control output](planted-pairs.txt) · [Scout's independent implementation and receipts](palette-run-two-near.md)
