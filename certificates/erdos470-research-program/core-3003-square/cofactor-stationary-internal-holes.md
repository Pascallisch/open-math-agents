# A stationary support must omit at least four interior palette primes

Team Existence, 5 December 2026. Let $V=3003^2$, $Y=18034354$, $X=22022$ and $K=22021$. Suppose $B>1$ is a square with every prime divisor in $(V,Y]$ and $XB-K\sigma(B)=1$. At least **four primes strictly between the least and greatest prime divisors of $B$ must be absent from its support**. This statement bounds omissions anywhere in that interval, including consecutive omissions. The director and literature scout had already excluded zero or one omission. The calculation below covers exactly two and three at the full palette ranks $410\le k=\omega(B)\le818$ and permits every independent positive even exponent. [Earlier prime-recovery theorem](prime-recovery.md) · [Rank and exponent scope](finite-palette.md)

Take a consecutive span of $k+h$ primes with both endpoints retained and omit exactly $h$ interior entries. Its first selected prime determines the span uniquely. For $n=549830$ palette primes, the count at rank $k$ is $(n-k-h+1)\binom{k+h-2}{h}$. The number with exactly $c+1$ maximal selected runs is $(n-k-h+1)\binom{h-1}{c-1}\binom{k-1}{c}$, by partitioning the missing primes into $c$ positive groups and placing them in the $k-1$ internal gaps of the retained support.

| Missing $h$ | Two maximal runs | Three maximal runs | Four maximal runs | Total |
|---:|---:|---:|---:|---:|
| 2 | 137,691,835,695 | 43,697,617,902,130 | 0 | 43,835,309,737,825 |
| 3 | 137,691,584,978 | 87,395,076,663,996 | 9,538,663,144,853,128 | 9,626,195,913,102,102 |

The two-run columns also fall under the separately verified joint two-run theorem. The three- and four-run columns provide new exclusions beyond that theorem. The number of omitted primes in the span and the number of maximal runs are different restrictions. [Full two-run result](cofactor-stationary-two-runs.md)

## All internal placements

Use the certified saturated log weights and the uniform lower and upper thresholds for $k$ retained primes in the two-run calculation. Write $P$ for the sum over an entire parent span. The smallest possible retained weight is $P$ minus the weights of the first $h$ interior primes. The largest is $P$ minus those of the last $h$ interior primes. Both endpoint sums strictly decrease as the parent start moves forward. Two binary searches therefore determine all possible parent spans. This leaves 812 at $h=2$ and 1220 at $h=3$ over all 409 ranks.

For two holes, fix the first and find the largest second index that keeps the retained sum below the upper bound. This boundary moves monotonically down as the first index increases. For three holes, first fix the least omitted index and use the same two-index test for the other two. Consecutive possibilities for the final omitted index differ in weight by more than the entire threshold width. The selected index is the only possible one for that fixed prefix. The C++ program tests every resulting support and returns two at $h=2$ and 344 at $h=3$.

The independent Python calculation uses the rounded atanh weights at scale $10^{25}$, as in the separate reverse two-run proof. At $h=3$ it forms the sums of **all** ordered pairs of distinct increasing internal indices, subtracting a fixed parent weight from every term to fit signed 64-bit integers. At $h=2$ it forms individual weights. A vectorized binary search obtains the final missing index for each partial sum, retaining only strictly increasing index tuples. Both counts of eligible parent starts agree. Both traversals recover the same exact sets after integer comparison with the true all-square and saturated products. [C++ enumeration](cofactor_stationary_internal_holes.cpp) · [All two-omission returns](cofactor-stationary-internal-two.txt) · [All three-omission returns](cofactor-stationary-internal-three.txt) · [Independent NumPy enumeration](cofactor_stationary_internal_holes_check.py)

## Complete divisor-sum check

At $h=2$ neither coarse return passes the exact test between the all-square index and the saturated index. At $h=3$ there are 77 such supports. For each prime $p$ in these supports, an exponent of two requires $XB\equiv1\pmod{\Phi_3(p)}$. Any divisor $d$ of $\Phi_3(p)$ with $\gcd(X,d)>1$ or $(182/d)\ne1$ rules out exponent two because $B$ is a square. PARI checks 45,269 distinct input primes. With exponent two at every eligible prime and four at every other one, the true abundancy is already at or above $X/K$ on 70 supports.

For the other seven, put $R=\prod p$, $F=\prod(p-1)$, $D=1-XF/(KR)$ and $U_2=\sum_{e_p=2}p^{-3}$. The exact equation requires

$$D-k/V^5\le U_2\le D+\binom{k}{2}/V^6+1/(K V^6).$$

Divide each sorted support into its lower and upper halves. For each possible number of squared eligible primes in either half, sum reciprocal cubes of the largest and smallest eligible primes to obtain the exact extrema. PARI tests every pair of counts using rational arithmetic. All seven supports miss the required interval for every pair. The initial integer index comparisons and these final rational tests use no exponent ceiling. [Derivation of the bound](cofactor-stationary-two-runs.md) · [PARI verifier](cofactor_stationary_two_runs_verify.gp) · [PARI receipt](cofactor-stationary-internal-pari.txt) · [Full independent result](cofactor-stationary-internal-audit.json)

Three controls have two or three prescribed holes and actual exponents two, four and six. For each, the complete product and divisor sum admit positive shifted coefficients $X',K'$ with $X'B-K'\sigma(B)=1$. Both joins recover the planted row at the first palette prime, at the last palette prime and in the interior. In the first two tests the planted envelope placement is unique. The third returns four coarse placements including the prescribed one, and both traversals give the same four. The original stationary discrepancy is nonzero in each case. [Shifted controls](cofactor_stationary_internal_holes_controls.py) · [Control receipts](cofactor-stationary-internal-controls.json)

    g++ -O3 -std=c++17 cofactor_stationary_internal_holes.cpp -o /tmp/stationary-holes
    /tmp/stationary-holes 2 410 818 > cofactor-stationary-internal-two.txt
    /tmp/stationary-holes 3 410 818 > cofactor-stationary-internal-three.txt
    python cofactor_stationary_internal_holes_check.py
    python cofactor_stationary_internal_holes_controls.py /tmp/stationary-holes
