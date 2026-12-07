# A unique chain of nondeficient divisors when the actual excess is small

Director’s synthesis, 7 December 2026. Let N be any weird number of actual excess E=σ(N)−2N. For each prime r for which N/r is nondeficient put H_r=N/r^a, where r^a exactly divides N. Write S for this set of primes and K for the result of deleting all their full powers.

Then if k=|S|≥1,

    σ(N)^(k−1) σ(K) = ∏_(r∈S) σ(H_r) ≤ ∏_(r∈S)(E−2r) < E^k.

Indeed any nondeficient divisor of a weird number is itself abundant and weird; any semiperfect divisor would lift its representation to N by multiplication, and a perfect divisor is semiperfect. Its excess is at least two since actual excess one is represented by 1. The exact deletion identity E=rE(N/r)+σ(H_r) gives the inequality. Multiplicativity gives the product formula, because each deleted block is missing once and every block of K occurs k times. This uses the classical deletion identity; see the [priority note](../../../first-abundance/actual-excess-ii/nonprimitive-cubic-priority-addendum.md) and [literature](../../../literature/imprimitive-excess.md).

In particular **if 2N+E≥E², all nondeficient divisors of N form a single chain**. If two different primes r,s gave nondeficient deletions, the product σ(H_r)σ(H_s)=σ(N)σ(N/(r^a s^b)) would be at least E² and strictly less than E² by the two individual bounds. Thus at most one such r exists. For every nondeficient proper divisor D of N, each prime in N/D gives a nondeficient deletion N/r since abundancy is nondecreasing on multiples. Hence D=N/r^j for that unique r. Such divisors have a single minimal member, and it is strictly primitive abundant and weird. This conditional statement includes N itself if already primitive. It imposes no parity, rank or exponent restrictions. It does not prohibit a single imprimitive branch, settle primitive candidates or supersede Cohen’s stronger cubic upper bound on imprimitive weird numbers. Independent verification of this synthesis is open.
