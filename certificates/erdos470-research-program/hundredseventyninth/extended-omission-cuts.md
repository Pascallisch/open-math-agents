# Extra prime-divisor cuts for the minimum-deficiency near triple

Work in the residual of the prior unrestricted minimum-tail theorem. The core is C=3M, 2σ(M)=3(M−1), M≡17 mod20, all M primes at least 23. Consider the fresh prime bases C−4,C−2,C+2 and arbitrary positive exponents. Every abundant completion contains one of the three primitive abundant profiles 122, 212, 221. In the headline cut below, rank counts distinct primes of the full number.

**If an odd weird number occurs in this residual family, then every prime factor of M is at least 47, its full rank is at least 63 and it exceeds 10^794.** If it contains either 122 or 212 then the prime factors of M are all at least 67, full rank is at least 93, and it exceeds 10^1298. Therefore in this family at rank at most 92 or size at most 10^1298, the largest fresh prime must occur to exponent one and the smaller two to exponents at least two. A strictly primitive example in that range would have the exact profile 221.

## Certificates

The 35 [explicit certificates](exterior-divisor-certificates.json) use the sum of divisors of C, C's small divisors from a specified d|C, and the corresponding complementary large ones. For each indexed row (i,j,k) at powers of the three fresh bases, take the indicated disjoint atom from the following partition of the divisors of C:

- all divisors u|d individually,
- all complementary divisors C/u individually in the same order,
- the group of remaining divisors, with sum 2C−6 minus the other atom sums.

The previous residual lower bound for C is over 10^42, so C>d² for every printed d≤2697. Hence all listed atoms are disjoint. Every selected row is a proper row, and rows of actual distinct fresh primes are disjoint. Thus each verified polynomial identity gives a legitimate set of distinct proper divisors summing to excess, and its complement sums to the completed number. Multiples of semiperfect numbers are semiperfect, so the certificates extend to any profile containing the indexed corner, not simply to the three exact exponent tuples.

For each profile, the exact integer-convolution verifier independently reconstructs the polynomial E from σ(C)=2C−6 and the fresh-factor divisor sums. It verifies each integer coefficient of the proposed omission polynomial after multiplication by d. The verified prime classes for all three are 23,29,31,37,41,43. For the first two profiles only, they also include 47,53,59,61. A solver was used for discovery only. In particular inability to find a certificate in this restricted partition proves nothing about semiperfection of the corresponding profile.

## Rank and size implications

For any allowed first k primes p_1<…<p_k, M has size at least P_k=∏p_i and index at most ∏p_i/(p_i−1). If its index is (3/2)(1−1/M), the saturated bound must reach at least (3/2)(1−1/max(97,P_k)). For the permitted sets starting at 47 and 67, the exact first qualifying k are 59 and 89 respectively. This comparison uses neither a rank-dependent search of possible factorizations nor any upper bound on the exponents. It is a strict rational inequality for every smaller k.

In either case C≥3P_k and the full abundant number satisfies N≥C(C−4)^5>(C−4)^6. Exact sizes of these lower bounds in powers of ten, and all arithmetic claims above, are reproduced by [the verifier](check-exterior-divisor-certificates.py). Both lower bounds are family-specific, not universal lower bounds for odd weird numbers.
