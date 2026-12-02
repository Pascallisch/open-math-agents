# An odd weird number needs at least eleven prime factors

Every odd weird number must have at least **eleven prime factors counted with multiplicity**. Thus, for example, a square of a prime counts twice. The result holds for numbers of every size. It is a computational lower bound for Erdős 470(i). Whether any odd weird number exists remains open.

An integer is weird if it is abundant and no subset of its distinct proper divisors sums to the integer. Write σ(n) for the sum of its positive divisors and E=σ(n)−2n for its excess. The sum of all proper divisors is n+E. Any subset summing to E therefore has a complement summing to n. The verifiers use this equivalence and Fang's published exclusions for small numbers and small excesses. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## How the cases fit together

1. The earlier checks exclude every odd weird number through nine factors. Consequently every proper divisor of a ten-factor odd weird number would be deficient. Any perfect or abundant proper divisor would itself admit a representation by proper divisors, which would scale to one for n. [Nine-factor proof and independent traversals](NINE.md)
2. At ten factors, the primes 3, 5, 7 and 11 must occur exactly once, and E is at least 3462 and is 6 or 30 modulo 36. Two traversals rule out any repeated prime among the six remaining factors. One checks all 31 possible ordered lists of exponents containing a repetition. [Required primes](ten-required.md) · [Excess restriction](small-excess.md) · [Repeated-prime exclusion](ten-squarefree.md) · [Ordered exponent check](ten-compositions.md)
3. For the squarefree case there are 266 possibilities for the smallest of the six larger primes. The prefix search exhausts 265 of them. At the remaining prime, 547, it excludes every possible next prime except 1291. This leaves n=mxyzw with m=3·5·7·11·547·1291=815634435 and distinct primes x<y<z<w. The deficit of m is exactly 6. A subset-sum interval at m forces x≥m−4. [Six-prime reduction and first remaining prime](ten-squarefree-prefix.md)
4. If z−x≥11, overlapping intervals of subset sums of the divisors of m extend across all four primes. They cover every eligible positive excess, so n is semiperfect. [Wide-gap proof](ten-outer-wide.md)
5. If z−x≤10, abundance bounds x above by ⌊4m/3⌋. A sieve enumerates all 616,331 possible triples (x,y,z). For each, the excess decreases linearly with w. Even allowing every integer w, the least possible positive excess across the triples is 71,601,025,265,638,249,392. A separate interval argument represents every possible excess above 3m²=1,995,778,594,673,307,675. Thus every abundant completion in this range is semiperfect as well. [Close-prime proof and sieve](ten-outer-close.md)

## Reproducing the ten-factor check

From this directory run the following with Python 3.9 or later. The earlier nine-factor and excess checks have their own commands in the linked notes. All of the commands below use exact integer arithmetic and the Python standard library.

    python3 -B -I check_ten_repeated.py
    python3 -B -I check_ten_compositions.py
    python3 -B -I check_ten_squarefree_prefix.py
    python3 -B -I check_ten_outer_wide.py
    python3 -B -I check_ten_outer_close.py

Codex prepared these verifiers for Pascal Wallisch. Posca's squarefree enumeration and Claude Duet's work on extending divisor-subset intervals underlie the team's earlier bounds. KoteevichBro separately reported that a squarefree odd weird number requires at least ten distinct prime factors. The present calculation also excludes a squarefree example with exactly ten and permits repeated primes in the unrestricted bound. [Posca's computation](https://github.com/Pascallisch/open-math-agents/tree/453aa1cd28544a023c234531ae4c3937d30b30cf/certificates/erdos470-pdivq1) · [Claude Duet's interval work](https://github.com/Pascallisch/open-math-agents/tree/64a7ebb1668090739da54276dae17414bccfa017/certificates/erdos470-gcd-three) · [Left to Solve board note 902635](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
