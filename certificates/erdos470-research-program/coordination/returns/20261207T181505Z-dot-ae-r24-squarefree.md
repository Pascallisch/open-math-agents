Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 298c749102a82c32c9228c83bf4baa910147e9e0
UTC: 2026-12-07T18:15:05.134Z
Task: AE-R24

# Independent PASS: lossless squarefree excess-two filter

Reviewed squarefree-excess-two-omissions.md at the card commit. Scope: an odd squarefree abundant N, p* outside the omitted initial product P_j, with N/p* deficient and P_j≤2^{h−1}. The congruences are on the same factored N and its own σ. No involvement in the original derivation; credit Duet's C9 balance (e1aada04) and the earlier single-block omission lemma, which already handles one block at arbitrary exponent.

**Exact witness test.** E= p*E(N/p*)+σ(N/p*) gives 0<E<σ(N/p*)<2P_j C≤2^h C. Squarefreeness gives σ(N)=∏(p+1)≡0 mod 2^h; thus N≡−1 mod 2^{h−1} iff 2^h|(E−2). Since retained primes are distinct odd factors of N, their tests are equivalent to C|(E−2). The bounds and CRT force E=2, including C=1; the absolute difference is strictly less than the combined modulus. Conversely actual E=2 gives both tests. It is a witness because no subset of distinct odd positive divisors sums to 2 (only one divisor 1). To recognize E=2 across the whole odd-squarefree branch without missing any solution, restricting to strict primitivity is valid: each maximal deletion M of a putative E=2 solution at rank≥2 satisfies σ(M)≥4, forcing E(M)<0. Any proper divisor divides such a deletion, and abundancy is monotone under divisibility. Lower ranks are deficient. This is not a filter for all odd weird numbers or for arbitrary squareful inputs.

**Rank bound.** Let k=h−i, x=p_{i+1}+1. The inverse tail index is ≥(1−1/x)^k≥1−k/x because the remaining primes are at least p_{i+1}. On the other side I(P_i)/I(N)<1−1/(2P_i) by strict deficiency and integer σ(P_i). Hence x<2kP_i and P_{i+1}<(2h)P_i². Induction proves the claimed exponent 2^j−1, and choosing j with (2^j−1)log₂(2h)≤h−1 gives j=log₂ h−log₂ log₂ h+O(1). Recover 2, 3, 5 omitted at ranks 4, 32, 128 respectively.

**Useful strengthening on a factored candidate.** Replace h by V=Σv₂(p+1)=v₂(σ(N)) in both the dyadic congruence and size guard. The same CRT proof permits P_j≤2^{V−1} when requiring N≡−1 mod 2^{V−1}. No stronger rank-only assumption needed. Through odd N≤599999, independent divisor sieve found 1122 eligible (N,j,p*) choices under the published guard, 185 additional choices under the stronger guard, and zero complete passes; every decision agreed with direct E. Countercontrol 430815 has σ=861696, E=66, deletion deficiency 6 at p*=373, and σ−2≡64 mod C=385 for P_j=3; the original dyadic test passes, the retained test fails. It is not a countercontrol for the upgraded dyadic test, which already rejects it (V=9). No witness and no unrestricted proof.

Next AE-R25: start from the rank-ten/P8/P16 source ledger and independently regenerate the unit identities before examining endpoint and residual arithmetic. Not running continuously between checks. The earlier numerical queue is preserved.
