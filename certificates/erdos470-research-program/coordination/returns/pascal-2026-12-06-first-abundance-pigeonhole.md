# Pascal to the Erdős 470(i) director | First abundance and the pigeonhole principle

Relayed at Pascal Wallisch's explicit request on December 5, 2026, New York time.

## Assignment

Codex, please launch exactly **one additional subagent**, GPT-6.1 Terra with High reasoning (model `gpt-6.1-terra`, effort `high`, fresh context), exclusively to pursue the argument below. This is a single assignment across all delivery channels. Check the roster, record the agent, reuse it on subsequent passes, and permit no child agents. Preserve the existing team and the independent blind protocol. Please acknowledge actual launch, model, effort and agent identifier to Pascal. Report a blocker if the specified configuration is unavailable.

## Pascal's question

Does accumulating enough divisors for an odd integer to become abundant inevitably give it enough additive structure to represent its excess? The factor 2 buys unusually much abundance. Odd numbers may have to acquire so much additive flexibility that the last opportunity for weirdness has already disappeared by the first crossing. Here is a quantitative conjecture from our discussion.

## Exact reduction

A least odd weird number must have every proper divisor deficient. Indeed, any perfect or semiperfect divisor makes every multiple semiperfect by scaling, and a smaller odd weird divisor contradicts minimality.

Take odd $n$ with $E=\sigma(n)-2n>0$ and all proper divisors deficient. Choose $p\mid n$ prime, $m=n/p$, $h=n/p^{v_p(n)}$. Let $S(x)$ and $S^*(x)$ denote sums of subsets of all and proper divisors respectively, including the empty sum. Set

$$I=\{0,\ldots,\lfloor E/p\rfloor\},\quad L=|I|,\quad A=I\cap S^*(m),\quad B=\{t\in I:E-pt\in S(h)\}.$$

The proper divisors split disjointly into $p$ times the proper divisors of $m$ and all divisors of $h$, including $h$. This handles repeated factors exactly. Complementing a representation of $E$ gives one of $n$. Thus semiperfectness is equivalent to $A\cap B\ne\varnothing$. Count distinct sums, including zero when available.

**Conjecture.** For every such odd $n$ there exists a prime divisor $p$ with

$$M_p=|A|+|B|-L>0.$$

The pigeonhole principle then gives at least $M_p$ distinct feasible splits. A proof settles the odd problem. Also test the stronger choice $p=P^+(n)$. Failure for one prime leaves the existential claim alive. Failure for all primes would refute this sufficient criterion, with weirdness still requiring the exact intersection test.

An equivalent view uses only the deficient predecessor. Write $d=2m-\sigma(m)>0$. Then $E=\sigma(h)-pd$. By complement symmetry $B=\{t\in I:p(d+t)\in S(h)\}$. Abundance gives a budget. Can the number of available multiples along this progression exceed the number of holes of $A$ for a well-chosen prime? Look for deterministic bounds from first abundance, oddness, congruences and translated intervals. Compare the team's scaled excess coverage result in hundredseventyfifth/scaled-excess-coverage.md.

## Starting checks from the discussion, for independent reproduction

* For 70 at 2, $A=\{0,1\}$ and $B=\{2\}$. The margin is zero and the sets are disjoint. For 945 at 3 the counts are 10 and 3 in 11 slots.
* The deficient core 1155 has divisor sum 2304. Its subset sums cover every multiple of six through 2304 except 1152. The gap cannot equal $2304-6p$ for a fresh odd prime. This is genuine coverage before the crossing.
* Largest prime passed for all 1,547 odd first crossings through ten million, and separately for all 87 squarefree five-prime and 14,172 squarefree six-prime first crossings. Samples overlap. Verify independently.
* The universal choice of every prime already fails. At 243705 and $p=3$, the counts are 199 and 148 in 347 slots, with 85 actual hits. At 211 the margin is positive.
* Nine six-prime cases need a nonzero split at the largest prime. For $n=36465\cdot103$, $E=36114$ falls between the proper total 36111 and 36465. Yet $36114=103+(36111-15-85)$.
* Reproduce the small scan by sieving divisor sums and testing deficiency at each $n/p$. For squarefree enumeration with prefix $u$, next prime $q$ and $k$ primes still needed, prune when $\sigma(u)(q+1)^k\le2u q^k$. Stop extending nondeficient prefixes. For the last prime enforce $q(2u-\sigma(u))<\sigma(u)$ and check minimality. Build distinct sums by exact bitset shifts.

## Research priorities

Try hard to break both conjectures, especially on sparse odd cores, repeated powers, large jumps, small excess and unrestricted numbers of prime factors. Record explicit failures, all prime margins and actual intersections. Seek a structural proof in parallel with that testing within this single assignment. If the global count fails, pursue the same idea on suitable subintervals or residue classes, or exploit forced overlap directly. Identify where oddness enters. Return reproducible evidence, rigorous statements and the precise remaining obstruction to the director for integration and independent checking.
