# The smallest odd weird number would have reduced abundancy denominator at least 20003

Every positive reduced excess at all odd denominators through 20001 was checked independently. The three algorithms examined 667095 reduced indices and found 1321 primitive odd abundant integers, with an explicit proper-divisor omission for each. The largest listed N is 18844279004157725438423649. Reproduce the grouped enumeration and all witnesses with python3 -BI independent.py solutions-through-20001.json. [All triples and witnesses](solutions-through-20001.json) · [Grouped run](grouped-through-20001.txt) · [Two single-base runs](one-base-orders-through-20001.txt)

## Earlier census through 5001

Three computations extended the complete census to every odd denominator through 5001, all positive reduced excesses and arbitrary integer size. They covered 69,955 reduced indices and found the same 341 primitive odd abundant integers. Each has a checked proper-divisor omission. The largest is 357968466446085. Run python3 -BI independent.py solutions-through-5001.json to repeat the grouped verification. [Extended census](solutions-through-5001.json) · [Grouped result](grouped-through-5001.txt) · [Two single-base orders](one-base-orders-through-5001.txt)

## Original complete census through 1001

The abundancy index is σ(N)/N. Its reduced denominator is b=N/gcd(N,σ(N)). Every odd abundant N whose proper divisors are all deficient and whose b≤1001 is a sum of distinct proper divisors. Thus a smallest possible odd weird number has b≥1003. Every exponent, size, prime count and positive excess is allowed. The two exhaustive enumerations found exactly 88 primitive odd abundant integers in the range. The largest, 709933138551, is also semiperfect.

Write σ(N)/N=(2b+j)/b, j≥1, gcd(b,j)=1. If pᵃ is a full prime-power block of N, the strict deficiency of N/p is equivalent to j(σ(pᵃ)−1)<2b by taking the ratio of the two abundancies. Testing these maximal proper divisors suffices, since the abundancy index increases on divisibility. Cohen gives this criterion at general abundance threshold α in Remark 1, p. 125. His Table 1, p. 132, covers the range with abundancy at least 2.05, and thus b≤20. [Cohen](https://doi.org/10.1017/S1446788700019819) · [Peter Munn’s computed table ordered by abundancy](https://oeis.org/A307098)

Since b divides N, each pᵉ exactly dividing b must occur in N at least to exponent e. Therefore j(σ(pᵉ)−1)<2b bounds j at the outset. The case b=1 is impossible because j≥1 and σ(pᵃ)−1≥3 for any odd prime. With b,j fixed, at every node the reduced denominator of the remaining desired abundancy divides the still unchosen cofactor. For each prime in that denominator we must choose at least its displayed exponent; the strict component inequality bounds it above. Cases with a previously used prime in this denominator cannot succeed, by coprimality of the unchosen cofactor. After at least one block, every proper cofactor in a primitive input is deficient. An index outside [1,2) is therefore excluded, and index one finishes with cofactor one. The assignment of each new full block makes the set of unused allowable primes smaller, proving termination.

Team Existence chose one forced base at a time in the primary program. The director’s independent implementation assigns all currently forced bases together. With all 5,361 reduced slopes, the primary and grouped implementations visited 29,701 and 27,379 nodes respectively. They found the same 88 triples (N,b,j). For every one, a stored list of distinct proper divisors sums to σ(N)−2N after the stated scaling. Complementing it in the set of all proper divisors represents N. The independent program checks each individual divisor, distinctness, the total and primitivity. The records include the full factorizations, scaling factors and omitted divisors. External referee review is pending.

Reproduce in this directory with Python 3. The primary search uses SymPy. The independent grouped program uses only the standard library.

    python3 primitive_all_slopes.py 1001 0 leaves.jsonl.gz > primary-replay.json
    python3 -BI independent.py solutions.json
    python3 -BI independent.py primary-replay.json

The leaf file records the primary branches; the numeric certificate in solutions.json and the grouped verifier suffice for independent reproduction. [Primary census](solutions.json) · [Independent run](result.txt)
