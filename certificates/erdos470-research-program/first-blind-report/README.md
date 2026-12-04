# First blind research report

On December 4 the independent theorist received the original question in a fresh context. The director froze the [first-pass report](first-pass-2026-12-04.md) and [verifier](verify.py) before comparing them with the research program. The report's SHA-256 is 734a666b0466c5becf346926348343c96902e81320711334a46a82343a48f6a2. The accompanying verifier's is 6127a719452d89811aa1bb610d5960ba1efff7d28a8cdd1b26eabd70a4b33a14.

**Every odd squarefree N with σ(N)=2N+2 has at least 25 prime factors.** This applies without a bound on N. The blind theorist independently rediscovered the coprimality search that the project had already used to rule out at most 21 prime factors. The earlier 22-prime example illustrates the limit of coprimality alone. Using the exact divisor-sum equation at the last prime, the theorist then eliminated 22, 23 and 24 prime factors. Team Nonexistence audited the argument, the director replayed it, and a different two-prime calculation reproduced the three exclusions. Dot's review is pending. The theorem addresses squarefree excess two.

A separate enumeration in the blinded report shows that every odd abundant integer with at most six prime factors counted with multiplicity is semiperfect. Its six-factor run certified 15,810 completions. The director confirmed the author's exact counts by replay; no priority claim is made for this part. The integer 1 and an odd prime are deficient.

## An independent computation for the final two primes

Write h for a deficient squarefree prefix, s=σ(h), and d=2h−s. A completion with larger distinct primes p<q at excess two must satisfy

    (dp−s)(dq−s)=2hs−2d.

Both factors are positive. Indeed an already nondeficient prefix hp would have excess strictly greater than two after adjoining q. The smaller factor is at most the integer square root of the right side. For earlier prefix levels, the abundance product from any remaining primes is bounded above by the product for the same number of smallest available primes compatible with the chosen prefix. Compatibility requires that a prime in the prefix never divide a subsequent prime plus one. For distinct increasing odd primes this checks both directions. Ignoring incompatibilities among the tentative new primes enlarges the bound. Both algorithms use exact integer comparisons. A final primality screen in the independent implementation is conservative: any surviving probable prime is retained for full verification.

The director extended the second implementation through exactly 25 prime factors. All 200,535 deficient two-prime prefixes were considered. Three intervals exceeded its in-memory prime table. The separate residual program tests every possible integer p in those intervals without a primality cutoff, and finds no ordered pair of odd integers satisfying the equation there. Across both stages there was no candidate. A second full-rank-25 implementation and independent external review remain separate checks. [Rank-25 first stage](rank-25.txt) · [Residual intervals](rank-25-large.txt)

    python -BI verify.py
    g++ -std=c++17 -O3 rank_check.cpp -lgmpxx -lgmp -o rank_check
    ./rank_check 22
    ./rank_check 23
    ./rank_check 24
    ./rank_check 25 > rank-25-replay.txt
    g++ -std=c++17 -O3 check_large.cpp -lgmpxx -lgmp -o check_large
    ./check_large < rank-25-replay.txt

The general odd weird number question is open. The literature comparison, pending referee checks and larger searches can continue independently.
