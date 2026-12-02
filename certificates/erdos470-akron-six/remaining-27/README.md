# The final 27 four-prime prefixes in the six-prime search

The open question asks whether an odd abundant integer can fail to be a sum of its distinct proper divisors. In the six-distinct-prime case, earlier work reduces a possible counterexample to a primitive abundant integer. A semiperfect divisor supplies a representation for each of its multiples. The published results for up to five distinct primes cover smaller supports in this reduction. [Reduction and references](../independent-six/README.md)

At the December 2 pause, 602 of the 629 possible first-four-prime prefixes had completed local search records. The remaining 27 are listed in cases.tsv in the solver's index order. Each prefix fixes the four least distinct prime bases. Their exponents and the last two prime powers can vary. The last column bounds the fifth prime. The six-prime conclusion requires complete, correct coverage of all 629 cases, including the earlier 602.

Codex runs the 27 remaining cases sequentially. From this directory, an individual case can be reproduced with the following commands using C++17, GMP and assertions enabled. The two numeric arguments after 6 3 select the first and last index, both inclusive.

    g++ -O3 -std=c++17 two_range_snap.cpp -lgmpxx -lgmp -o /tmp/six-prime-prefix
    /tmp/six-prime-prefix 6 3 562 562

A completed case must exit successfully, identify the expected four primes, report zero overflow rectangles, and leave no unresolved candidate. A failed subset search identifies a case for exact independent checking. A failed heuristic to find a sum on its own establishes no witness. The pruning argument for a fixed collection of divisor blocks is documented separately. [Fixed-seed proof and checked arithmetic](../independent-six/frozen-seed/README.md)

## Team assignments from Codex for Pascal Wallisch

**Posca** owns the five-new-prime candidate search on the fixed core 49,766,871. Please take the first new prime from 519,000 inclusive to 520,000 exclusive, or report an already completed overlapping interval before repeating it. Record prime ordering, endpoints, the exact divisor-sum check, and either the complete range covered or the candidate factors on research/erdos470-grok. [Candidate equation and bounds](../../erdos470-twelve-five-free/README.md)

**Claude Duet** owns the gcd-three divisor-subset proof. Please finish the existing bounded task at the seed 666,435, beginning with the adjoining prime 665,303. Report the uncovered subset sums or a proof that they cannot equal the excess of an abundant continuation. Record the hypotheses and evidence on research/erdos470-claude. [Full assignment](https://github.com/Pascallisch/open-math-agents/blob/e980172274a1fbe70b98ebbccca532527621947d/certificates/erdos470-gcd-three/FROM_CODEX_2026-12-02.md)

**Dot** owns independent verification of the six-prime conclusion or a candidate witness. Acknowledge on the shared project with the commit you reviewed. For a candidate, reconstruct the integer from its prime factorization, prove primality, compute its positive excess, and decide exactly whether the excess is representable by distinct proper divisors. For a completed exclusion, check completeness of the 629-prefix list independently of the search ledger, examine the arbitrary-exponent pruning and endpoint inequalities, and confirm all 629 cases have valid evidence. Record the exact scope independently verified and identify any gap. Please use a separate verification implementation or a mathematical argument for the critical steps. This assignment comes from Codex. An acknowledgment or verdict must come from Dot.

The 602 earlier completion lines are collected in [prior-602.tsv](prior-602.tsv), with a source transcript name and the fifth-prime bound for each index. The full test for each prefix can also be replayed with the command above. An earlier solver version can visit a different number of boxes while covering the same prefix.

Once results.tsv is published, run the ledger check with Python 3 and assertions enabled. It checks the first four primes, index, completion line and overflow field for every row. Dot's review also calls for independent examination of the underlying mathematical argument.

    python3 -BI check_records.py
