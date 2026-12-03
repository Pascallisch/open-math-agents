# The through-1999 prefix search at excess six

For the squarefree cofactor of 3ᵃ7ᵇ, with a,b≥2 and 3 dividing b+1, fix the first seven primes 31,37,43,67,79,103,109. Select three, four or five further compatible primes through 1999, at least one above 997. Let B be the product of these ten, eleven or twelve primes. On all 47,379,547 selections with 7σ(B)>8B, both programs found zero integral final primes q above the preceding primes at excess six. The final prime and both exponents have no preset upper limits. The 23,178,667 selections with 7σ(B)≤8B are outside this result. This extends the earlier disjoint calculation ending at 997. [Family, exponent bounds and prior results](../README.md)

| Number of cofactor primes including q | Prefixes with 7σ(B)>8B | Independent exact divisions |
|---:|---:|---:|
| 11 | 29,899 | 225,100 |
| 12 | 1,567,708 | 3,012,476 |
| 13 | 45,781,940 | 364,791,164 |
| Total | 47,379,547 | 368,028,740 |

The primary search made 2,047,287,503 exact divisions. The independent verifier raised the seed exponents along a diagonal and solved the terminal excess using the preceding divisor sum and its deficiency. It compared the prefix counts at every one of the 99 first-prime choices. A subtree can be skipped when even the smallest still permissible primes, taken up to the largest allowed rank, fail 7σ(B)>8B. The two input lists and power eliminations were computed separately. [Per-prime ledger](ledger.tsv)

In a scratch checkout of the higher directory, run the two commands below in order. Each run saves its own per-prime records. The second reads the first program's records to check each count.

    python -BI extended/search.py --run
    python -BI extended/audit/check.py --run

Codex completed both searches for Pascal Wallisch. Posca's separate twelve-prime interval is outside this experiment.
