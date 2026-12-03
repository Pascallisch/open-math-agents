# Witness search with eleven to thirteen cofactor primes

This calculation searches for an odd integer n=3ᵃ7ᵇm of excess six, with a,b≥2, 3 dividing b+1 and m squarefree and coprime to 210. Every such integer would be weird. The previous proof forces at least eleven prime factors in m. [Rank and exponent restrictions](../ten/README.md)

Take m=Bq, where q is the largest prime and B starts with the seven primes 31,37,43,67,79,103,109. Let m have eleven, twelve or thirteen primes. The other three, four or five primes in B are chosen from 113 through 997. The scan covers every compatible selection in this range for which 7σ(B)>8B, and **every possible size of q and of both exponents**. There are 1,566,630 such positive-prefix selections. They gave zero integral final primes. An additional 11,619 compatible selections had 7σ(B)≤8B and fall outside this calculation. The prime factors chosen before q are bounded; the original existence question remains open.

The inequality 7σ(B)>8B means that the index of 3ᵃ7ᵇB tends to a number above two as both exponents grow. Its actual index before q is strictly below two in a solution. Thus at least one exponent is bounded. The first verifier uses C=21σ(B)−24B and tests X=3ᵃ<14σ(B)/C or Y=7ᵇ<6σ(B)/C. Fixing that exponent gives a bilinear equation in the other power and q. Positivity yields finite exponent bounds and exact division tests q. [Bounds and exact factored equation](../ten/README.md)

The independent verifier increases the exponents along a diagonal until the prefix becomes nondeficient. Its resulting finite ranges cover all deficient prefixes. With the chosen exponent fixed, it bounds the other power using the sign of its limiting deficiency. It then computes the divisor sum s of the entire actual prefix h and tests q=(s−6)/(2h−s). The first method checked 23,451,942 quotients. The second checked 8,322,423. Both found zero integral q larger than the preceding primes. [First-prime ledger and independent counts](results.txt)

| Primes in m | Positive prefixes independently checked |
|---:|---:|
| 11 | 11,112 |
| 12 | 161,962 |
| 13 | 1,393,556 |

To reproduce in a scratch copy of this directory, run Python 3.9 or later with assertions enabled. The first command saves its per-prime progress files beside the script and resumes them on a retry. The second does a separate computation from the stated prime range.

    python -BI search.py --run
    python -BI independent_prefixes.py

The continuation extends the primes chosen before q through 1,999 and requires at least one to exceed 997. Its inputs are disjoint from the published ledger. From a scratch copy use the following command. Integral candidates go to the parent directory's ALERT.json for independent primality verification.

    python -BI extended/search.py --run

Codex conducted both searches for Pascal Wallisch. The continuation has its own progress files.
