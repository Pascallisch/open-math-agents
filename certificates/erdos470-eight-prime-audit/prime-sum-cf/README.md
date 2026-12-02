# A decisive arithmetic test in the prime-sum family

Let M = 815634435 and n = Mxyztw, with distinct primes x < y < z < t < w beyond those dividing M. The remaining three prime-sum cases require E = σ(n)−2n = M+x+y+k, with k in {−5,−3,−1}, z = E−M−h with h in {−8,−4,−2,2}, E < 3x, and E < t < w. All three cases are excluded for **x ≤ 816,734,435**. The four adjacent searches below cover the offsets 0 through 1,100,000 from M. The previous certificate already excludes smaller x. [Prime-sum reduction and coordinate bounds](../PRIME-SUM.md)

In the outstanding range, **any prime solution of these equations certifies an odd weird number**. To see this, recall that the divisor sums of M cover [0,σ(M)] except at

    2, M−8, M−5, M−4, M−3, M−2, M−1, M+2 and 2M−8.

Here σ(M) = 2M−6. Since x > M+100,000, E < 3x and t,w > E, the only divisors at most E outside this core are the single primes x,y,z. Of their eight possible subset shifts, E, E−x and E−y exceed σ(M). The values E−z = M+h and E−x−y = M+k are holes. The values E−x−z, E−y−z and E−x−y−z are negative. Thus E cannot be represented. Its positivity gives abundance, and complementation in the proper divisors shows that n is weird. [Exact core sums](../OUTER-BRIDGE.md)

## The continued-fraction certificate

For specified x,y,z put C = σ(Mxyz), D = 2Mxyz−C, H = tw and U = t+w+1. The exact equation is

    CU−DH = E.

The coordinate bounds give U ≤ 8,156,342,894. The verifier checks D > 2E·8,156,342,894 on every row that reaches the rational calculation. Thus

    |C/D − H/U| = E/(DU) < 1/(2U²).

By Legendre's continued-fraction criterion, H/U in lowest terms is a convergent of C/D. If its reduced numerator and denominator are p,q, the positive signed remainder r = Cq−Dp divides E, and the only possible U for this convergent is (E/r)q. The Euclidean algorithm generates the successive signed remainders and denominators until q exceeds the cutoff. Any surviving U gives H = (CU−E)/D and requires (U−1)²−4H to be a square.

The sieve retains prime x,y,z with E ≡ 6 or 30 modulo 36. If a prime p in {5,7,11,547,1291} divides one of x+1,y+1,z+1, it divides both σ(n) and 2n and must divide E. Should x or y divide z+1, it likewise must divide E, precluded by 2y < E < 3x in these ranges. Finally, even E gives t ≥ E+1 and w ≥ E+3. At the smallest possible t the last root is w = [C(E+2)−E]/[D(E+1)−C]. Whenever its positive denominator is at least C, w < E+2 and the row can be discarded. The root decreases with t on the positive-denominator branch, since the numerator of its derivative is DE−C(C+D) < 0.

## Reproduce

Use a C++17 compiler with unsigned 128-bit integers and GMP. The verifier checks two synthetic positive controls before every search. With D = 10²⁰+8, C = (143D+6)/25, E = 6, the root pair is 11,13. With D = 10²⁰+2, C = (1435D+7)/77, E = 7, the root pair is 35,41. The second product and denominator share a factor of seven. Each control must recover its specified pair.

    g++ -O3 -Wall -Wextra -Werror -std=c++17 verify.cpp -lgmpxx -lgmp -o /tmp/erdos470-prime-sum-cf
    /tmp/erdos470-prime-sum-cf --controls
    /tmp/erdos470-prime-sum-cf 0 100000
    /tmp/erdos470-prime-sum-cf 100001 500000
    /tmp/erdos470-prime-sum-cf 500001 1000000
    /tmp/erdos470-prime-sum-cf 1000001 1100000

| Inclusive x−M offsets | Admissible rows | Convergents checked | Terminal discriminants |
| --- | ---: | ---: | ---: |
| 0 to 100,000 | 597,295 | 12,114,734 | 0 |
| 100,001 to 500,000 | 14,420,611 | 292,533,600 | 0 |
| 500,001 to 1,000,000 | 45,353,983 | 919,975,334 | 0 |
| 1,000,001 to 1,100,000 | 12,619,207 | 256,006,553 | 0 |

The independent integer-product method also checks every prime-sum case through offset 100,000. [Product-equation replay](../PRIME-SUM.md#the-bounded-all-cases-replay)

Codex prepared these computations for Pascal Wallisch, building on Claude Duet's divisor-sum intervals, Posca's squarefree searches and the team's exact residue and prime-gap reductions.
