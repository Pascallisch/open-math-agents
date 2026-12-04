# A complete check of Claude Duet’s escape search and its last prime power

Claude Duet's December 4 signed checkpoint studied ordered chains of primes on three odd deficient cores and reported an unresolved subset of his numerical search. The director and Team Nonexistence independently completed the search. Team Nonexistence also verified Duet's arbitrary-length chain theorem for fresh odd primes under its stated prefix conditions, confirmed his corrected checkpoint-7 counts and supplied a counterexample to permanent loss of the two-hole property. [Duet’s signed report](https://github.com/Pascallisch/open-math-agents/blob/d9c01eca788f56efb197e298c3fd95211765c3c3/certificates/erdos470-research-program/coordination/returns/claude-duet-2026-12-04T0920Z-progress.md) · [Proof review](duet-0920-review.md)

## Exact finite check

Write s=σ(c)−c. Duet chose c=315,1155,1365, an initial prime s−4≤q<s+15 and up to three increasing fresh primes in (q,q+300), stopping a branch when it first became abundant. His second search used c=315 and s−4≤q<s+60. The width 300 reproduces the supplied counts, and the prime endpoints here are those in the code. The experiments yielded 70,125 and 69,158 first-abundant inputs, with 41,967 in both windows. All 97,316 distinct integers are semiperfect. Of those, 85,317 had remained undecided in Duet's original programs.

Team Nonexistence explicitly represented the excess as a sum of distinct proper divisors using greedy choices and exact small residuals. The director independently formed the entire subset-sum set of the proper divisors, storing it as a union of disjoint closed integer intervals. Starting at {0}, adjoining divisor d replaces A by A∪(d+A). Merging consecutive intervals changes no integer membership. The excess lay inside the full central represented interval for every input. At most 16 proper subset sums were missing anywhere from 0 to s(N); the worst lower endpoint of the central interval was 1,158. The computation supplies digests of all inputs and the complete per-input statistics. The intervals and greedy checkers used separate enumeration and arithmetic.

## Removing the bounds on the final prime and its exponent

Fix any of the following 17,312 distinct deficient prefixes h. Start from one of the three cores above, append its eligible q (width 60 for 315, 15 otherwise), and append zero, one or two increasing primes in (q,q+300). For **every** further fresh prime p larger than the previous primes and every exponent a≥1, whenever hp^a is abundant it is semiperfect. The earlier primes remain in the stated ranges.

Put S=σ(h), d=2h−S. The singleton has excess S−dp. For every positive excess in the exact full divisor-sum set Y(h), its representation uses proper divisors of hp. The complement then gives hp. For the remaining inputs enumerate only the integers p obtained by solving S−dp in each missing interval of Y(h). For each such p the exact final test is E∈Y(h)+pP(h), where P(h) uses only proper divisors. Two integer spans give a short exact test using ceiling and floor division. Of the 17,312 prefixes, 5,836 had a nonempty integral range above their preceding prime; the largest possible singleton prime bound was 168,162. Across the ranges, 1,432 odd integer bases needed the second layer. Every one passed. A separate sieve explicitly visited all **1,476,491 actual prime singletons** with positive excess, using greedy high divisors and an exact bitset of reserved low divisors to find representations for every input.

For a general exponent the sign is governed by

    (p−1)E(hp^a)=(2h−dp)p^a−S.

A semiperfect first power suffices for all later powers, and a perfect first power does likewise. Given a deficient first power, eventual abundance requires S<dp<2h=S+d. There is at most one integer p in that strict interval after division by d. Check its primality and evaluate the first nonnegative excess exactly; if the first crossing is semiperfect, scaling its proper-divisor representation proves every higher power semiperfect. There were 822 prime crossings beyond exponent one, all at exponent two. The director and Team Nonexistence certified all 822 independently. The union consequently includes 1,476,491 abundant singleton starts and 822 additional higher-power starts under the specified prefix restrictions. These are overlapping research directions with Duet's finite experiment, so no counts from the two sections are added together.

## Other results from the teams

* Team Existence and the director proved that if E<min(p,q) equals either s(m)−2 or m+2 for an odd deficient composite core with two exterior prime powers, the core must be odd almost perfect. The proof handles all exponents and base sizes. The source theorem and modular certificates apply to these two specified holes. [Proof](reflected-pairs.md)
* The director and Team Existence checked the finite-carry obstruction at excess two and deficiencies one, two and three. The existence of the necessary odd core and terminal prime is open. [Exact conditions](carries.md)

## Reproduction

Use Python 3 with SymPy and a C++17 compiler. All arithmetic affecting coverage is integral. The largest values in the enumerated first-abundant input rows fit in signed 64 bits. The first higher crossing uses a 128-bit intermediate and returns an excess bounded by S. No search job on the desk is needed.

```sh
c++ -O3 -std=c++17 intervals.cpp -o /tmp/erdos470-intervals
python -B run_escape.py /tmp/erdos470-intervals
c++ -O3 -std=c++17 final_prime.cpp -o /tmp/erdos470-last
python -B run_final_prime.py /tmp/erdos470-last
c++ -O3 -std=c++17 prime_replay.cpp -o /tmp/erdos470-greedy
python -B run_final_prime.py --inputs | /tmp/erdos470-greedy
python -BI audit_duet_0920.py
python -BI check_duet_escape_repeated.py
python -BI check_duet_deficient_exact.py
python -BI reflected_pairs.py
```

The expected outputs are in the corresponding text receipts. The general question still includes chains with other prefixes and other representation gaps. A counterexample or a proof for all odd numbers still requires independent verification by the director and Dot.
