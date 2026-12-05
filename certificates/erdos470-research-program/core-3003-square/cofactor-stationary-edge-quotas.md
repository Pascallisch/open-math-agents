# Exponent and size bounds at both ends of the stationary rank interval

Team Existence, 5 December 2026. Put $V=3003^2=9018009$, $Y=18034354$, $K=22021$ and $X=K+1$. Let $B$ be a square whose prime divisors exceed $V$, satisfying the exact equation $XB-K\sigma(B)=1$. Write $k=\omega(B)$ and $e_p=v_p(B)$. The two lower ranks in the table allow primes of any size above $V$. The four upper ranks require all primes to lie in $(V,Y]$. The director and literature scout previously proved the cubic entries 225 and 70 at ranks 410 and 411. Team Nonexistence obtained the upper rank ceiling 818 in the finite interval. [Earlier rank and exponent bounds](stationary-exponents.md) · [Finite support reduction](finite-palette.md)

| Rank $k$ | Minimum with $3\nmid e_p+1$ | Minimum with $\gcd(e_p+1,15)=1$ | Minimum $\sum e_p$ | Minimum digits of $B$ | Minimum digits of $VBp^a q^b$ at the exterior endpoint |
|---:|---:|---:|---:|---:|---:|
| 410 | 225 | 136 | 1768 | 12298 | 36907 |
| 411 | 70 | 0 | 978 | 6804 | 20426 |
| 815 | 49 | 0 | 1730 | 12520 | 37575 |
| 816 | 158 | 0 | 1986 | 14302 | 42921 |
| 817 | 287 | 27 | 2466 | 17642 | 52940 |
| 818 | 467 | 277 | 3596 | 25678 | 77048 |

An exponent counted in the second numerical column is at least four. An exponent counted in the third is at least six. The weighted lower bound on their sum uses additional cyclotomic factors, together with the location of each base prime. The last column assumes the actual endpoint relation $q>p>XB$ and $a,b\ge1$.

## Which exponents an input can carry

For an odd prime $m\mid e_p+1$, the cyclotomic value $\Phi_m(p)=(p^m-1)/(p-1)$ divides $\sigma(B)$. At every odd divisor $d$ of this value, stationarity implies $XB\equiv1\pmod d$. Consequently $\gcd(X,d)=1$ and $(182/d)=1$, since $B$ is a square and $X=182\cdot11^2$. A divisor violating either condition rules out this $m$ at that input. A composite divisor is sufficient.

For all 16,244 primes in $(V,V+260000]$ and all 15,625 primes in $[Y-260000,Y]$, the receipt gives an explicit obstruction or a zero. The PARI generator completely factors $\Phi_3,\Phi_5$ after immediate obstructions have been removed. For the higher prime orders $7,11,13,17,19,23,29,31,37,41,43,47$, it suffices to use the character of the whole value, its gcd with $X$, and prime divisors up to 50000. The verifier checks divisibility and the stated character directly for every nonzero entry. A zero adds no restriction to the proof. A negative one in the compressed data means that the whole cyclotomic value is the exhibited divisor.

At the lower edge 1146 primes pass the cubic checks and 2333 pass at least one of the cubic or quintic checks. At the upper edge the corresponding counts are 1072 and 2249. Let the budget $j$ limit the count failing one of these eligibility tests. Read from the lower edge upwards, taking passing primes and at most $j$ others. The first $k$ values minimize every ordered position of a permitted support. Read from the upper edge downwards to maximize every position. There are at least $k$ passing primes inside the computed interval in each use, so the ordering covers even supports with primes outside the computed edge.

At the lower edge use the strict saturated upper bound on $I(B)=\sigma(B)/B$ from these $k$ smallest primes, and the exact lower bound $I(B)\ge (XB_0-1)/(KB_0)$ with $B_0=(V+1)^{2k}$. At the upper edge the product of $1+1/p+1/p^2$ over the $k$ largest allowed primes bounds $I(B)$ below, and the equation gives $I(B)<X/K$. Integer comparisons at the last failing and first passing budgets give the first two columns. At $k=412$ and $814$ these two particular tests permit budget zero.

## Combined bound for the sum of all exponents

At each prime let $m_p$ be the least tested odd prime order with no obstruction, assigning $m_p=53$ when all through 47 fail. Since every prime divisor of $e_p+1$ must pass, $e_p\ge m_p-1$. Give that prime the nonnegative integer cost $c_p=(m_p-3)/2$. At primes outside the computed interval use zero. Then $\sum e_p\ge 2k+2\sum c_p$.

Write $S=10^{26}$ and $n_p=\lfloor S(2p+1)/(2p^2)\rfloor$. With $x=1/p$, the inequalities

$$x+x^2/2-2x^3 < \log(1+x+x^2)\le\log I(p^{e_p}) < -\log(1-x) < x+x^2/2+2x^3$$

follow from the power series for $-\log(1-x)$ and $\log(1-x^3)$ at $0<x<1/2$. Define the integers

$$T=\left\lfloor S\sum_{j=1}^6\frac{(-1)^{j-1}}{jK^j}\right\rfloor,\qquad M=\lceil 2kS/V^3\rceil+k+5.$$

The alternating-series remainder after six terms in $\log(X/K)$ is less than $1/(7K^7)<1/S$. The true stationary index contributes $\log(1-1/(XB))$, of magnitude less than $2/(XV^4)<1/S$ at these ranks. Thus $|\sum n_p-T|\le M$.

At the lower edge sum the $k$ largest values of $n_p-\lambda c_p$ for the integer $\lambda$ in the receipt. Call the result $H$. Then $\sum c_p\ge\lceil(T-M-H)/\lambda\rceil$. At the upper edge sum the $k$ largest values of $-n_p-\lambda c_p$ instead. Here $\sum c_p\ge\lceil(-T-M-H)/\lambda\rceil$. The monotonicity of $n_p$ and the $k$ zero-cost values already in the computed edge justify the bounds over every eligible support. The resulting lower bounds on $\sum c_p$ are respectively $474,78,50,177,416,980$ in table order. Each bound requires only one stated integer multiplier. The verification works without any numerical logarithms or an optimality assumption about its multiplier.

## Size at a surviving endpoint

Since $I(B)\ge\prod_{p\mid B}(1+1/p)$, one has $\sum 1/p<1/K$ and hence $\prod p>(kK)^k$ by the arithmetic-geometric mean inequality. Let $P_0=V+1$. At the high edge take $F$ to be the product of $1+1/p+1/p^2$ at the largest $k-1$ primes up to $Y$. For the least prime $p_0$ of $B$, stationarity gives $F(1+1/p_0)<X/K$, so one may replace $P_0$ by $\max(P_0,\lfloor KF/(X-KF)\rfloor+1)$. At rank 818 this gives $P_0=11077702$. If $h$ is the tabulated bound on $\sum c_p$, then $B>(kK)^{2k}P_0^{2h}$. Finally $VBp^a q^b>VX^2B^3$ at the stated exterior endpoint. Exact comparisons with consecutive powers of ten give the two digit columns.

    python cofactor_stationary_edge_quotas.py
    g++ -O2 -std=c++17 cofactor_stationary_edge_replay.cpp -lgmpxx -lgmp -o /tmp/stationary-edge
    gzip -dc cofactor-stationary-edge-cards.csv.gz | /tmp/stationary-edge

To regenerate the cards, direct `gp -fq cofactor_stationary_edge_quotas.gp` to a CSV file and supply it to Python with `--prepare`. The C++ program re-sieves both edges, verifies each divisor using independent Jacobi arithmetic, tests both sides of each budget transition and validates all weighted and digit bounds by exact integer operations. These are necessary conditions on stationary cofactors. No solution of the stationary equation was produced.

[PARI factorization](cofactor_stationary_edge_quotas.gp) · [Compressed divisor witnesses](cofactor-stationary-edge-cards.csv.gz) · [Python proof and integer multipliers](cofactor_stationary_edge_quotas.py) · [Full receipt](cofactor-stationary-edge-quotas.json) · [Independent C++ verifier](cofactor_stationary_edge_replay.cpp) · [Independent output](cofactor-stationary-edge-replay.txt)
