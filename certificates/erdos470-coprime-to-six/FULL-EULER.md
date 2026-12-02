# A size bound for all 3-free odd weird numbers of excess divisible by four

Suppose an odd weird number n is coprime to 3 and its excess E=σ(n)−2n is divisible by four. Then n>10³³. The bound allows arbitrary positive excess and arbitrary gcd(n,σ(n)). The full search includes every ordinary prime exponent of positive even parity, and every possible exponent 1 modulo 4 on the unique Euler prime, which is 1 modulo 4. The parity structure follows immediately from σ(n)≡2 modulo 4.

## Small positive excess

Set C=262,144. Enumerate increasing prime bases and their actual admissible exponents. At least seven bases are required by the easy six-prime abundance bound. For a last block qᵇ following a deficient prefix m, put S=σ(m) and D=2m−S. If b=1, every admissible positive excess through C gives ceil((S−C)/D)≤q≤floor((S−1)/D). For b≥2, S/D<q<2m/D because S>C. The smallest prefix at this point has six distinct primes at least 5, 7, 11, 13, 17, 19. A nondeficient prefix cannot extend to a positive excess through C, since multiplying by any further coprime factor t>1 gives excess at least 2m(σ(t)−t)>C. These arguments use no coprimality between n and σ(n). An independent Python implementation can discard gcd(m,σ(m))>C/4 since this odd gcd divides E and 4 divides E. The GMP implementation leaves that pruning out.

    python3 -IB bounded_small_general.py 33
    g++ -O3 -std=c++17 all_small_general.cpp -lgmpxx -lgmp -o /tmp/erdos470-small-all-gcd
    /tmp/erdos470-small-all-gcd 33

Neither implementation found a candidate, even allowing composite final bases. The unrestricted small-excess search is stronger than needed for this section since it excludes all abundant solutions in the specified range.

## Large excess and proper-divisor intervals

Enumerate the same sorted blocks, now allowing E>C. When a seed M consisting of the first three or more actual blocks is available, produce an ordered list of proper divisors. Let T be their total and g the largest difference between an entry d and the sum B of all preceding entries. Exact subset sums in an initial segment certify an interval [L,B−L] by finding its greatest uncovered value at most B/2 and using symmetry. Each later entry d with d≤B−2L+1 extends the interval through B+d−L. A successful seed supplies an interval [L,T−L]. Python uses integer bitsets. The C++ verifier constructs a subset table by descending updates and tries different seed segment lengths. [Previously established divisor-profile method](../erdos470-eight-prime-audit/NINE.md#subset-sums-of-proper-divisors)

Given a new prime q and exponent b, retain the existing list and append qʲ times the list for 1≤j≤b. These layers consist of distinct proper divisors because q is a fresh prime. If qg≤T−2L+1, every new entry extends the interval. In layer j the predecessor sum minus the next entry is at least qʲ⁻¹(T−qg)≥2L−1. The new total is Tσ(qᵇ), with the same margin and gap bound. If a layer fails this test at an internal prefix the verifiers attempt a fresh seed there.

A nondeficient prefix m whose excess is represented by this interval is semiperfect. Every multiple is then semiperfect by scaling the representing proper divisors of m. For a deficient prefix with one block left, every candidate base q satisfies q<2m/(2m−σ(m)) and the size bound. The program verifies the layer inequality up to the maximum possible q. The number of bases k at n≤10³³ is at most 13. For a seed M of length at least three, write n=Mt. The remaining bases are at least 13. Even the product of p/(p−1) over the smallest k−3 such primes is below two, so 2t−σ(t)≥1. The final interval therefore reaches E, since (σ(M)−M)σ(t)−E=M(2t−σ(t))≥M≥L. Every final margin was at most 8,999. Since E>C, it exceeds every margin.

    python3 -IB profile_all.py 33
    g++ -O3 -std=c++17 profile_all.cpp -lgmpxx -lgmp -o /tmp/erdos470-large-all-gcd
    /tmp/erdos470-large-all-gcd 33

The C++ program closed every terminal interval for k=7 through 13, and certified each nondeficient prefix by its proper-divisor interval. The first impossible support size is 14, whose least possible product already exceeds 10³³. Codex performed these computations for Pascal Wallisch, building on the team's divisor-profile arguments and Claude Duet's work on subset-sum interval extension. The unrestricted existence question remains open.
