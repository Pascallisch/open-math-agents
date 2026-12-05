# Stationary cofactors supported on two separated prime intervals

Team Existence, 5 December 2026. Let $V=3003^2=9018009$, $Y=18034354$, $X=22022$ and $K=22021$. Take the 549,830 consecutive primes in $(V,Y]$. Among ranks $410\le k\le818$, consider supports formed by two consecutive runs from this list, each of length at least three, separated by at least two unselected primes. Two different supports have different ordered runs. The search covers exactly **37,562,976,078,620,260 supports**. Each selected prime may independently have any positive even exponent. The equation under test is $XB-K\sigma(B)=1$.

## How the scan locates all candidate intervals

Let $a,b$ denote the run lengths, $a+b=k$; for an $n$-prime list there are $(n-k)(n-k-1)/2$ support placements per ordered length pair. Summing over the $k-5$ eligible pairs at each rank gives 249,081 length pairs and the count above. The two starting indices in each receipt are zero-based. For fixed lengths, the saturated log abundancy of a run strictly decreases as its first index increases. At any fixed first run one can therefore find the last second-run start whose sum reaches a lower threshold. This boundary moves monotonically as the first run advances.

For the forward computation put $S=2^{85}$ and define

$$g(p)=\lfloor S/p\rfloor+\lfloor S/(2p^2)\rfloor+\lfloor S/(3p^3)\rfloor.$$

Expansion at $1/p$ gives $g(p)\le S\log(p/(p-1))<g(p)+4$ throughout the palette. The certified target integer is $T=\lfloor S\log(X/K)\rfloor=1756720760816287820275$. The first six and seven terms of the alternating series at $1/K$ give the same integer. At a true stationary cofactor, $S|\log(1-1/(XB))|<1$. A prime with exponent $e$ lowers the saturated log by $-\log(1-p^{-(e+1)})$. At any even exponent this contributes at most $(\lfloor S/p^3\rfloor+2)/S$. If exponent two is impossible, it contributes less than $1/S$.

Write $G$ for the sum of $g$ on both runs. Every candidate satisfies $T-4k-2\le G\le T+2+k(\lfloor S/V^3\rfloor+2)$. Neighboring second-run starts differ by more than the width of this interval, since $2S/Y^2-1$ already exceeds that width at every tested rank. The forward scan accounts for 30,515,879,998 admissible first starts. Exactly 1,059 supports fall inside this uniform interval.

At any odd divisor $d$ of $\Phi_3(p)=p^2+p+1$ for an input of exponent two, stationarity requires $XB\equiv1\pmod d$. Because $B$ is a square and $X=182\cdot11^2$, a nonunit or nonresidue rules out that exponent. The forward program directly tests the whole value and its small prime divisors through 50,000. Replacing the uniform contribution by its prime-specific upper bound leaves 30 supports.

An independently written reverse program fixes the right-hand run, scans its starts, and recovers the left-hand boundary. It uses a segmented prime sieve and the positive series $-\log(1-1/p)=2\operatorname{atanh}(1/(2p-1))$. At scale $10^{25}$ its first two rounded terms bracket the per-prime log with width less than three units, and its first three terms at $1/(2K+1)$ bracket the target with width less than four units. This scan imposes no cubic eligibility constraint. It traversed all 37,562,976,078,620,260 supports and returned exactly 334 rows. Their complete index tuples agree with the 334 exact all-square and saturated-product survivors from the forward scan. [Forward traversal](cofactor_stationary_two_runs.cpp) · [Full forward receipts](cofactor-stationary-two-runs.json) · [Reverse traversal](cofactor_stationary_two_runs_replay.cpp) · [Reverse receipts](cofactor-stationary-two-runs-replay.txt) · [Cross-check and digest](cofactor-stationary-two-runs-audit.json)

## Exact divisor-sum test on each remaining support

Set $R=\prod p$, $F=\prod(p-1)$ over a support. At any actual solution, the integer $H=KR-XF$ is strictly positive. Indeed

$$H=KR\left(1-\prod_{p\mid B}(1-p^{-(e_p+1)})\right)-F/B>-1.$$

The largest input prime divides $KR$ and divides none of $XF$, so equality to zero is impossible. Independently, the index with every exponent two is at most $I(B)<X/K$. Direct integer tests leave **334** of the original 1,059 supports between these two endpoints.

PARI determines the quadratic obstructions for $\Phi_3$ on all the corresponding inputs. A passing input may take exponent two. All others need exponent at least four. In all it classifies 166,005 distinct primes. The product with these minimum allowed exponents is already at or above $X/K$ for **306** of the 334 supports.

Write $D=H/(KR)$ and $U_2=\sum_{e_p=2}p^{-3}$. Expansion of the product in the displayed identity and its first two inclusion-exclusion bounds give

$$D-k/V^5\le U_2\le D+\binom{k}{2}/V^6+1/(K V^6).$$

Here $F/(KRB)<1/(KV^6)$ since $B>V^{2k}$. For any specified number of squared inputs in a run, summing reciprocal cubes over its largest or smallest eligible primes gives exact lower and upper bounds. All possible counts from zero through the number of eligible inputs are tested independently in the two runs. For every one of the **28** remaining supports, the resulting interval misses the required band for every pair of counts. Python uses integer weights with outward rounding. PARI uses the original unrounded rational sums. [Python late-stage test](cofactor_stationary_two_runs_check.py) · [All 30 detailed returns](cofactor-stationary-two-runs-exact.json) · [Independent PARI test](cofactor_stationary_two_runs_verify.gp) · [Exact classification of all 334 supports](cofactor-stationary-two-runs-pari.txt)

Three shifted positive controls use actual coprime $B,\sigma(B)$ and choose positive $X',K'$ giving $X'B-K'\sigma(B)=1$. The planted examples use respectively zero, three and six squared inputs. The other exponents are four or six. One support starts at the first palette prime with minimum gap two, another ends at the last palette prime and one occupies the interior. The forward scan recovers exactly the planted support in each fixed shape. Each control has a nonzero discrepancy for the original $X,K$. [Shifted constructions](cofactor_stationary_two_runs_controls.py) · [Shifted receipts](cofactor-stationary-two-runs-controls.json)

## Boundaries of the joint two-run conclusion

The direct search above covers the case of two runs both of length at least three with at least two intervening unselected primes. To include every support with at most two maximal prime runs, the director's and literature scout's preceding results cover these other arrangements.

* A single consecutive run is among their one-prime recovery exclusions. A support with a singleton run is a consecutive run with one fresh prime added.
* If the runs are separated by one unselected prime, delete that prime from their consecutive union. This is the completed one-deletion case.
* If either run has length two, its two primes are consecutive in the palette. The maximum adjacent difference is 180, attained only from 17,051,707 to 17,051,887. Their two-prime addition program covers all outside pairs with difference at most 2,000, on either side of the other consecutive run.

This partition concerns stationary squares on the finite $3003^2$ palette. The rank bounds used here are those proved for that family. Supports with three or more maximal prime runs are outside the joint conclusion. [One-prime recovery record](prime-recovery.md) · [Director’s close-pair program](close_pair.py) · [Director’s squared-input exclusion](squared_filter.py)

## Reproduce the calculations

    g++ -O3 -std=c++17 cofactor_stationary_two_runs.cpp -o /tmp/stationary-runs
    python cofactor_stationary_two_runs_batch.py /tmp/stationary-runs /tmp/stationary-shards --jobs 2 > cofactor-stationary-two-runs.json
    g++ -O3 -std=c++17 cofactor_stationary_two_runs_replay.cpp -o /tmp/stationary-reverse
    /tmp/stationary-reverse 3 815 > cofactor-stationary-two-runs-replay.txt
    python cofactor_stationary_two_runs_audit.py > cofactor-stationary-two-runs-audit.json
    python cofactor_stationary_two_runs_check.py --receipt cofactor-stationary-two-runs.json
    python cofactor_stationary_two_runs_controls.py /tmp/stationary-runs

The audit uses `gp` on the executable search path, or an explicit PARI/GP binary supplied with `--gp`. [Sharded execution](cofactor_stationary_two_runs_batch.py) · [Comparison by exact integer products](cofactor_stationary_two_runs_audit.py)
