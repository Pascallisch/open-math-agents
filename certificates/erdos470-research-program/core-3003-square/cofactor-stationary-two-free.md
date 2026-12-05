# Direct stationarity with two unrestricted terminal powers

Team Existence, 5 December 2026. Let $V=3003^2$, $X=22022$, $K=X-1$ and $I(C)=\sigma(C)/C$. Take a nonempty consecutive interval in the certified list of 4,193 eligible primes in $(V,10^7]$. In its product $C$ give every prime an independent positive exponent equal to two modulo six. If $0<X-KI(C)$ and $f=X/(X-KI(C))\le V$, no two other distinct primes $V<r<s$, at any positive even exponents $a,b$, can yield

$$XB-K\sigma(B)=1,\qquad B=Cr^a s^b.$$

Neither new base need belong to the list or be adjacent to the old bases. The stated $f$ cutoff covers all old inputs whose one-prime inverse is at most the lower bound for the new bases. [Certified pool and one-prime inverse](cofactor-stationary-inverse.md)

If both additional primes are at most $Y=18034354=2(V-832)$, the exclusion covers **all 8,792,721 nonempty old intervals**, without any restriction on $I(C)$. Indeed stationarity gives $KI(B)/X=1-1/(XB)<1$, whereas $I(B)>I(C)(1+1/Y)^2$. In particular $KI(C)<X$ and

$$f<\frac{(Y+1)^2}{2Y+1}<V.$$

For the last strict inequality, $V(2Y+1)-(Y+1)^2=Y(1662)+V-1>0$. Every candidate among all old intervals must therefore fall in the $f\le V$ computation. At its lower end, $r>V$ and $r\le2f-1$ exclude an old interval whose largest possible $f$ is below $(V+1)/2$. The complete enumeration keeps the weak inequality at equality and tests $r$ for primality and freshness. The lower bound discards 1,706,540 intervals. The independent exact rolling products find the same 3,969 intervals reaching the lower bound before the upper $V$ cutoff, with no ambiguous boundary. This assertion concerns two additional distinct bases. The preceding one-prime result and the even-obstruction for a single base separately cover fewer added primes.

For $C'=Cr^a$, exact stationarity forces $s=\lfloor X/(X-KI(C'))\rfloor$. Replace $I(r^a)$ by its lower and upper bounds $1+1/r+1/r^2$ and $r/(r-1)$. Since $r>V\ge f$, both resulting denominators are positive. The integer $s$ lies between

$$\left\lfloor\frac{fr^2}{r^2-(f-1)(r+1)}\right\rfloor\quad\text{and}\quad\left\lfloor\frac{f(r-1)}{r-f}\right\rfloor.$$

As $s\ge r+1$, the upper bound implies $r\le2f-1$. The old powers vary between their exact square and saturated Euler products. Outward integer bounds for this interval are propagated to both displayed expressions, which increase in $f$. Every selected old input $t$ has exponent $6k+2$, so $\Phi_3(t)$ divides its geometric divisor sum and the old cofactor $C$ differs from the square product $C_2$ by a sixth power. For each prime $\ell\mid\Phi_3(t)$ below 1000, stationarity implies $XCr^as^b=1\pmod\ell$. If either new prime equals $\ell$ the equation fails. Otherwise raising to $(\ell-1)/3$ removes every old sixth power. Discrete logarithms in the three-element multiplicative subgroup give a linear condition on $a,b\pmod3$. The program tests all nine pairs jointly against all applicable rows. A candidate surviving this filter would still require the full stationary equation.

Of the 1,710,509 eligible windows below this cutoff, 1,706,540 cannot reach even $r>V$. The other 3,969 have 410 to 450 old inputs. There were 849,752,616 admissible placements of $r$, 850,465,086 bounded placements of the integer $s$ and 50,640,371 actual pairs of prime placements. The largest first prime was 18,024,389. The largest second-prime upper endpoint was 13,983,541,168. No single interval had more than 104 integers. A complete sieve through forty million and deterministic 64-bit primality testing above it checked every interval. The 44 possible output primes eliminated all nine exponent classes for every prime pair. The planted pair $(9018257,14013863)$ recovered only $(2,2)\pmod3$ at the planted target.

The first verifier uses $2^{192}$ for old abundancy brackets and $2^{32}$ for the final bounds on $f$. No window straddled the stated cutoff. An independent scan using undivided integer products reproduced all 3,969 windows and the 1,706,540 preceding exclusions. It rechecked the original, untransformed Euler expressions at 11,902 representative first primes and recalculated 683 actual sampled prime pairs by direct modular exponentiation. The full 50,640,371-pair test is the C++ traversal. The independent Python check exhausts the old windows and samples their prime placements. A pilot with $f\le11V/20$ separately finished 1,205,412 prime placements and gave zero as well. For unrestricted additional prime sizes, the old region $f>V$ remains open. For the finite $Y$ consequence it is impossible by the preceding inequality.

    python cofactor_stationary_two_free.py /tmp/stationary-two.tsv --tenths 20
    g++ -std=c++17 -O3 cofactor_stationary_two_free.cpp -o /tmp/stationary-two
    /tmp/stationary-two < /tmp/stationary-two.tsv
    python cofactor_stationary_two_free_check.py /tmp/stationary-two.tsv

The first two commands are independent. Once the bounds and binary exist, the last two commands can run concurrently. The C++ execution reads the regenerated bounds and verifies all first and second placements in one process; the Python execution takes a separate route for its stated sample.

[Bound preparation](cofactor_stationary_two_free.py) · [Full enumeration](cofactor_stationary_two_free.cpp) · [Independent exact checker](cofactor_stationary_two_free_check.py) · [Support receipt](cofactor-stationary-two-free-all-bounds.json) · [Prime-pair receipt](cofactor-stationary-two-free-all.json) · [Exact crosscheck](cofactor-stationary-two-free-check.json)
