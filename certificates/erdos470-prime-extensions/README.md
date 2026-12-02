# Odd prime extensions of nearly abundant cores

This calculation rules out an odd weird number in a specified family of products $mp \ge 10^{28}$. For each of 22,848 distinct deficient cores $m$, it certifies semiperfection for every abundant $mp$ in that range when $p$ is a prime greater than all prime factors of $m$. The cores come from a finite search tree. Erdős problem 470(i) remains open.

## Search domain

Write $S=\sigma(m)$, $D=2m-S$, and $P^+(m)$ for the largest prime factor of $m$.

1. Start with every odd integer $3\le m\le 2{,}000{,}000$ satisfying $0<D\le 5000$, $S\ge125D$, and $D P^+(m)<S$. There are 217 seeds.
2. Include each seed as a core. At most five times, extend a path by appending one of the first three primes strictly greater than $\max(P^+(m),\lfloor S/D\rfloor)$. Retain prefix primes smaller than $2^{64}$. Each new core remains deficient.
3. For each distinct core, take every odd $p$ in the closed integer interval from $\max(P^+(m)+1,\lceil 10^{28}/m\rceil)$ through $\lfloor(S-1)/D\rfloor$. This includes all larger final primes giving abundance and the product threshold. The prefix prime size limit applies only during step 2.

The 22,848 nonempty integer intervals contain 4,319,279,344,143,458,968,129,119,996,133,054,797,627 pairs of a core and an odd final factor, including composite factors. Zero pairs remain uncovered. The conclusion about semiperfect products applies to the prime final factors. The largest product endpoint before a primality test exceeds $10^{85}$. These intervals give no contiguous lower bound on odd weird numbers.

## Certificate

For prime $p>P^+(m)$, the excess is $E=\sigma(mp)-2mp=S-Dp$. A subset of proper divisors adding to $E$ certifies semiperfection because the complementary proper divisors then add to $mp$.

Let $A$ be the set of sums of distinct divisors of $m$, including the empty sum. If $c,b\in A$ and $E=b+pc$, the two representations give disjoint divisor subsets of $mp$. The first uses divisors of $m$, and the second uses their multiples by $p$. Every divisor used is proper since $E<S<2m<mp$.

For each core, the verifier computes $A$ up to the maximum possible $E$. It tests $c=0,1,3,4,\ldots,15$ whenever $c\in A$. For every such $c$, the final factors satisfying $S-(D+c)p\in A$ receive a certificate. Writing $p=2j+1$ lets one interval of subset sums certify a whole interval of odd final factors by integer division. The verifier counts all uncovered odd factors before any primality test on the final factor.

## Reproduce

Use Python 3 and SymPy. The recorded run used Python 3.12.14 and SymPy 1.14.0. SymPy uses deterministic primality tests in the prefix prime range. [SymPy primality documentation](https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.primetest.isprime)

```sh
python verify_prime_extensions.py --method reachable
python verify_prime_extensions.py --method forbidden
```

The verifier checks three small controls before each run. The pair $m=10$, $p=7$ recovers the failure of divisor representation for the weird number 70. The pair $m=52$, $p=15$ verifies that a composite final factor with an uncovered value is counted. The pair $m=315$, $p=67$ verifies a successful representation.

The first method updates the reachable subset sums after each divisor. The second independently tracks the unreachable sums by intersecting the possibilities for omitting and including the divisor. Both use exact integer arithmetic and the same final interval projection. See `transcript.txt` for the counts and domain checksum.

## An 86-digit candidate

One of the certified products is

    15096571397688663233035627928553566556997920501464900657937171519213362385251591897625.

Its core is 541125 · 347 · 4441 · 941429 · 21189621923 · 18291644732441947019. Its final prime factor is 49614308256474550491200611975192272059. The excess 518154828750 is the sum of the following ten distinct proper divisors.

    509430767625 + 8166896575 + 550735965 + 6408363 + 15615 + 4511 + 75 + 15 + 5 + 1

The complementary proper divisors sum to the candidate, so it is semiperfect.
