# The two surviving small-excess cancellation curves

Team Existence, 4 December 2026. The director, Team Nonexistence and the scout reduced the positive-excess cancellation patterns through 30 to two equations with $N=A\,u(u+d)$ and distinct odd primes $u,u+d$. At excess 18, $d=2$, $A=6u+15$ and $\sigma(A)=2A-24$. At excess 30, $d=4$, $A=2u+7$ and $\sigma(A)=2A-8$. This report treats $u>5$. Any admissible cofactor is coprime to $u(u+d)$. Its Euler form is $A=s^2q^j$, with $q\nmid s$ prime, $q\equiv j\equiv1\pmod4$, $s$ odd, $3\mid s$ and $5\nmid A$. A factor 5 on the first curve forces $u=5$. On the second, $1+5+9+15=30$ represents the excess as a sum of distinct proper divisors. [The director's and scout's finite-pattern classification](../finite-cancellation-patterns/patterns.md) · [Independent finite tables](../finite-cancellation-patterns/scout-cancellation.txt)

Neither curve has an eligible cofactor with $s\le10^9$, for any exponent $j$. At all heights an excess-18 weird candidate requires **at least six distinct primes in $A$**. An excess-30 weird candidate requires at least twelve, increasing to fifteen if $11\nmid A$. Its unconditional square-root bound is $s\ge13759830379436691$. These conclusions apply to the two stated cancellation curves.

## Simultaneous coverage of every Euler exponent

Put $M=s^2$, $\delta=2M-\sigma(M)$, and write $D=24$ or 8. Since $A$ is deficient and $q$ is fresh, $\delta>0$. At $j=1$, the only possible value is

$$q=\frac{\sigma(M)+D}{\delta}.$$

At $j\ge5$, $(\delta q-2M)q^j=D(q-1)-\sigma(M)$. The numerator $\delta q-2M$ cannot vanish, since an odd $q\mid2M$ would violate freshness. A positive value would force $q^{j-1}<D\le24$, impossible. Also $\delta q=\sigma(M)(1+q^{-1}+\cdots+q^{1-j})+Dq^{1-j}>\sigma(M)=2M-\delta$. Therefore there is at most one candidate for all higher exponents,

$$\frac{2M}{\delta}-1<q<\frac{2M}{\delta},\qquad q=\left\lfloor\frac{2M}{\delta}\right\rfloor.$$

If the endpoint is integral, there is no candidate. With $r=2M-\delta q>0$, its complete prime power must be

$$q^j=\frac{\sigma(M)-D(q-1)}{r}.$$

This is a specialization of the earlier terminal prime-power method. It requires at most two proposed integer bases per $s,D$. Independently, starting at $\delta_0=\delta$, the exact deficiencies obey $\delta_{e+1}=q\delta_e-\sigma(M)$, and decrease strictly while positive for the higher candidate. [Complete terminal-power implementation](cancellation_small_excess_core.cpp)

The primary segmented sieve multiplied exact $\sigma(p^{2e})$ as it removed prime powers from $s$. The independent program factored the odd part of $s/3$ with a smallest-prime-factor array, evaluated geometric sums directly, and used the deficiency recurrence for every higher exponent. Both counted 133333334 eligible $s\le10^9$, with 133063353 deficient squares. Neither deficit produced a single integral $j=1$ quotient or an admissible higher integer power. [Segmented source](cancellation_small_excess_core.cpp) · [First interval](cancellation-E18-E30-cores-1000000.txt) · [Middle interval](cancellation-E18-E30-cores-100000000.txt) · [Final interval](cancellation-E18-E30-cores-1000000000.txt) · [Independent full sieve and recurrence](verify_cancellation_small_excess_core.cpp) · [Matched complete counts](cancellation-E18-E30-cores-independent-billion.txt)

## When the excess is represented

For odd $N>30$ with $9\mid N$ and $5\nmid N$, representation of the excess $E$ by distinct proper divisors is equivalent to semiperfectness when $\sigma(N)=2N+E$, by taking complements in the set of proper divisors.

* At $E=18$, the excess is unrepresented precisely when $17\nmid N$ and $77\nmid N$. The two possible sums are $1+17$ and $7+11$. The least sum of four distinct allowed divisors is $1+3+7+9=20$.
* At $E=30$, the excess is unrepresented precisely when none of $27,7,17,29,209$ divides $N$. Each exclusion has a representation, respectively $3+27$, $9+21$, $1+3+9+17$, $1+29$ and $11+19$. After removing their divisors, the remaining possibilities through 30 are among $1,3,9,11,13,19,23$, with $11,19$ forbidden together. Directly listing sums of two or four gives no 30. The least sum of six is already larger.

An independent subset calculation checked all 512 cases formed by the small prime divisibility patterns and both possible statuses at 27. It also recovered the genuine excess-30 representation in $945$. Exact arithmetic controls outside the target deficits are $(s,q,j,D)=(3,13,1,52)$ and $(231,13,5,-16235856)$. An additional algebraic control with $D=8,j=5$ exercises the power decoder with free coefficients. Its two coefficients are specified algebraically. [Arithmetic controls and direct divisor enumerations](cancellation_small_excess_controls.py) · [Control values and rank fractions](cancellation-E18-E30-controls.txt)

## All-height exclusion of five-prime excess-18 cofactors

If $7\nmid A$, the largest possible abundancy at rank five is bounded by saturating $3,11,13,19,23$. Their product of $p/(p-1)$ is below $2-24/4000$. The small range $A\le4000$ was checked directly. If $7\mid A$, then $11\nmid A$. At rank four the only possible support is $\{3,7,13,19\}$, since the next saturated envelope is at most $(3/2)(7/6)(13/12)(23/22)=2093/1056$. The Euler prime would then be 13. Its odd exponent forces $7\mid13+1\mid\sigma(A)$, contradicting $\gcd(A,\sigma(A))=\gcd(A,24)=3$.

At rank five the first two primes therefore are 3 and 7. The sole four-prime prefix whose saturation could leave the fifth prime unrestricted is $\{3,7,13,19\}$. On that prefix the fifth prime must be the Euler prime, since Euler prime 13 again conflicts with 7. For all deficient even-exponent products $M$ on those four bases, 17 exact rational exponent boxes give

$$I(M)=\frac{\sigma(M)}{M}\le \frac{488061}{244036}=2-\frac{11}{244036}.$$

The two terminal estimates then give $q\le44370$. Every other four-prime prefix has saturated abundancy at most $2093/1056$. A final prime exceeding 200 would give an upper bound $(2093/1056)(200/199)$ smaller than $2-24/A$ for a five-prime cofactor.

For a fixed support and Euler assignment, a box uses an exact exponent or a lower admissible exponent with all higher admissible values. Its lower abundancy uses the specified lower endpoints. Its upper bound uses $p/(p-1)$ on each unfixed coordinate. The full equation requires $I(A)=2-24/A$, and partial divisor sums can share no more than a single 3 with $A$. After these checks an unfixed coordinate is divided between its current exponent and its next allowed value. Such fair splitting terminates. Any genuinely unbounded chain would approach a mixed saturation with abundancy 2. Its largest prime with a saturated exponent divides the numerator and no denominator in the limiting product, which is impossible for an odd prime. The positive $24/A$ tends to zero on that chain.

The rational search left 4637 supports and 6947 Euler assignments. The primary 24992 boxes and a separate 29764-box PARI replay gave no true cofactor on the curve. The replay instead listed all final primes through 200 and separately tested the exceptional prefix through 44370. [Complete support constructor and rational search](cancellation_E18_rank_five.py) · [Primary ledger](cancellation-E18-rank-five.json) · [Independent PARI prime and exponent traversal](verify_cancellation_E18_rank_five.gp) · [Independent counts](cancellation-E18-rank-five-pari.txt)

## Excess 30

The absence of 27 implies $3^2\parallel A$. Thus $13=\sigma(9)$ divides $2A-8$, forcing $A\equiv4\pmod{13}$. The primes $5,7,13,17,29$ are absent from $A$, and 11 and 19 cannot both occur. When $11\mid A$, the ten least allowed further primes are $11,23,31,37,41,43,47,53,59,61$. Multiplying their saturated factors by $13/9$ gives $18128893780549/9092321280000<2-8/4000$. At least eleven further primes are necessary, so at least ten of them divide $s$ and $s\ge13759830379436691$. When $11\nmid A$, the first thirteen allowed primes give the upper bound $119613697879417299491/59884501061468160000<2-8/4000$. At least fourteen further primes are then necessary and $s\ge8253345153679793664879$.

If $j=1$, reducing the full divisor sum modulo 3 forces $q\equiv1\pmod3$. The remaining divisor sum of $s^2$ must be $-1\pmod3$. Hence an odd number of its prime bases $p\equiv1\pmod3$ have $v_p(s)\equiv2\pmod3$. At least one such base repeats in $s$. Its smallest possible value is 31 when $11\mid A$, and 19 otherwise. The lower bounds rise respectively to $426554741762537421$ and $156813557919916079632701$. [Complete arithmetic and support envelopes](cancellation-E18-E30-controls.txt)

## Reproduction

    g++ -O3 -std=c++17 cancellation_small_excess_core.cpp -o /tmp/erdos470-cancel-small-excess-core
    /tmp/erdos470-cancel-small-excess-core 0 1000000000
    g++ -O3 -std=c++17 verify_cancellation_small_excess_core.cpp -o /tmp/erdos470-cancel-core-independent
    /tmp/erdos470-cancel-core-independent 1000000000
    python cancellation_small_excess_controls.py
    python cancellation_E18_rank_five.py
    gp -fq verify_cancellation_E18_rank_five.gp


The director replayed the complete billion-root recurrence, the five-prime computation and both first-rank excess-30 computations. In the latter two, Team Existence excluded 389 rank-twelve supports with 11 present, and 1,313 rank-fifteen supports when 11 is absent. The scout found a short independent proof of the general rank-thirteen minimum in the cofactor. [Paper argument](deficiency-eight.md) · [Two support replays](cancellation_E30_first_ranks.py) · [Rank twelve output](rank-twelve-director.json) · [Rank fifteen without eleven](rank-fifteen-director.json). Run the support replay without an argument for rank twelve, and with --without-eleven for the second branch.
