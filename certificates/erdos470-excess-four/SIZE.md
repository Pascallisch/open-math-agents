# Size of a possible odd weird number of excess four

The finite search finds no odd n coprime to 3 with σ(n)=2n+4 and n≤10⁴⁶. It uses the separately verified exclusion for at most nine distinct prime factors. An odd weird number of excess four must be coprime to 3, since 1+3 would otherwise represent the excess. Thus the bound applies to every odd weird number of excess four. [Distinct-prime argument](README.md)

## Enumerating ordered blocks

Fix k≥10 distinct bases. Their positive exponents must all be even, with exactly one Euler exponent a≡1 modulo 4 on a prime P≡1 modulo 12. Enumerate the first k−1 whole prime-power blocks in increasing order of prime base. For each prefix m write S=σ(m). A nondeficient prefix with m>1 cannot extend to excess four: if t>1 is a coprime extension, σ(mt)−2mt≥2m(σ(t)−t)>4. A valid prefix is therefore deficient. Also gcd(n,σ(n))=1, so each new base is coprime to S and its divisor sum is coprime to m.

For r further blocks starting with p, abundance requires S(p/(p−1))ʳ>2m. Within a size bound X, we also require mp^(2r−1)≤X if the Euler prime is outstanding, and mp^(2r)≤X otherwise. Tighter lower bounds use the r smallest distinct primes available; for a lower bound we may assign the Euler exponent to the largest of these primes. Check all increasing primes in this finite window and every allowable exponent that leaves room for the other factors. When even the smallest possible k-base product exceeds X, larger k are excluded as well.

For the last block qᵇ put D=2m−S. If b=1, necessarily q=(S−4)/D. For b≥2, multiplication of the first factor q cannot already give nonnegative excess: extending an exponent by one transforms the excess to q times the old excess plus S>4. Also the final abundancy condition gives Sq/(q−1)>2m. Together these yield the open unit interval S/D<q<2m/D. Check the one or two integer bases from these formulas, and their allowed powers up to X, by computing the geometric divisor sum exactly. At the last block the program allows composite odd integer bases as an extra check. No integral candidate passes.

At X=10⁴² the Python verifier checked 649,904 terminal prefixes across k=10 through 15. The minimum size for k=16, even allowing the Euler prime to be any of the primes and ignoring its congruence condition, is 6,264,373,589,212,060,392,830,967,014,166,249,431,065,525. This exceeds X. Run the following command with Python 3.9 or later.

    python3 -IB bounded_replay.py 42

The C++ implementation of the ordered-block method then excluded X=10⁴⁶, with 9,451,652 terminal prefixes and k=10 through 16. This run uses the same algebraic tests with independently written GMP integer code. The first 17-block lower bound is 25,602,494,859,109,690,825,500,162,186,897,461,424,764,800,675. Build with C++17 and the GMP development libraries.

    g++ -O3 -std=c++17 bounded_blocks.cpp -lgmpxx -lgmp -o /tmp/erdos470-excess-four-blocks
    /tmp/erdos470-excess-four-blocks 46

## Independent traversal with the Euler prime last

A second search selects only the ordinary even-exponent blocks in order, then solves for the Euler prime, which can occur anywhere in the sorted factorization. For a deficient prefix m with divisor sum S, let P₀ be the smallest prime that is 1 modulo 12, coprime to mS, and has P₀+1 coprime to m. The actual Euler prime is at least P₀. This gives an upper bound P₀/(P₀−1) for its abundancy contribution and a lower bound P₀ for its size. For r further square blocks with first base p, the necessary abundance inequality is S·P₀/(P₀−1)·(p/(p−1))ʳ>2m. Enumerate every fresh remaining ordinary prime and even exponent satisfying this bound and the size test. The last-block identity now applies directly to the Euler prime.

This independent ordering has completed X=10³⁸, with 1,705,764 terminal square-prefix tests. The ordinary ordering checked 37,808 terminal prefixes over the same size range. The difference is expected, since the two algorithms hold back different prime powers.

    python3 -IB euler_last.py 38

Codex computed these restricted bounds for Pascal Wallisch. Existence of an odd weird number remains open.
