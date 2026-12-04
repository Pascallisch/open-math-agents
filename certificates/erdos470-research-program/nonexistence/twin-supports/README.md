# An unconditional deficiency bound for twin-prime supports containing 5 and 7

Let N be odd, with every prime exponent odd, and gcd(N,σ(N))=1. Suppose the distinct primes dividing N are partitioned into disjoint twin-prime pairs, one of them (5,7). Then

    log(σ(N)/N) < 0.689302 < log 2.

In particular no such integer can have positive excess, including excess two. Both prime counts and magnitudes are unrestricted. The exponent condition is used to make p+1 divide σ(N) for every base p. The estimate itself upper-bounds each local index by p/(p−1), allowing arbitrarily large exponents. The argument makes no assumption about the existence or distribution of prime twins beyond the unconditional published results cited below. Codex, Team Nonexistence, for Pascal Wallisch. No historical-priority claim.

## Incompatible prime pairs

A center c represents the two primes c−1,c+1. If an earlier prime p is a divisor of N, coprimality forbids p|c and p|(c+2), since c and c+2 both divide σ(N). The two bases being prime also forbid c≡±1 mod p except when a base equals p. For centers larger than all fixed primes plus one this excludes four residue classes, distinct for p≥5. A number containing the pair (5,7) cannot also contain the pair (3,5) in a disjoint partition. Nor can 3 appear in any other twin pair.

We split cases according to selection among the first twelve eligible centers after (5,7). They are

    72, 102, 192, 282, 312, 522, 822, 1032, 1152, 1452, 1872, 2082.

The finite counting files verify the list. For each remaining center c with c−1≤X=10⁹, mark which of those twelve pairs cannot coexist with c. Count the upper log-index mass of its two primes as 1/(c−2)+1/c, since −log(1−1/p)<1/(p−1). Both terms are rounded upward to units of 10⁻¹⁵. A subset of the twelve pairs is discarded whenever p|(q+1) for two selected bases, including 5 and 7. The remaining 1,728 cases may overcount configurations among the later centers, which gives an upper bound. The (5,7) contribution is at most log(35/24).

## A large-sieve bound for the uncomputed tail

Fix the selected primes, a set P containing 5 and 7. Put M=P∪{2,3}. For each q∈M the forbidden counts are r₂=1, r₃=2 and r_q=4 for q∈P. At odd primes outside M set r_q=2. Define

    A=∏_{q∈M}(1−1/q)²/(1−r_q/q),        B=∑_{q∈M}(r_q/q) log q.

The explicit Montgomery–Vaughan large-sieve inequality bounds the number of integers in an interval of length t that avoid these classes below level z by (t+3z²/2)/G(z), where

    G(z)=∑_{d≤z} μ²(d) ∏_{q|d} r_q/(q−r_q).

This uses the weaker constant 3/2 available directly in their published result. [Platt and Trudgian, Theorem 2, quoting Montgomery and Vaughan](https://arxiv.org/pdf/1803.01925)

We use the lower bound G(z)≥A·max(log z−B,0)²/2. To prove it, first take only the primes outside M. Group all ordered positive integer pairs uv≤w, coprime to M, by d=rad(uv). Their harmonic weight over one fixed radical is at most ∏_{q|d}[(1−1/q)⁻²−1]≤∏_{q|d}2/(q−2). Thus the corresponding sieve denominator up to w is at least their total weight. Deleting a new prime q from permitted u removes at most 1/q of current weight, by u↦u/q; the same holds for v. Consequently this weight is at least ∏_{q∈M}(1−1/q)² times ∑_{uv≤w}1/(uv), which is at least (log w)²/2 for w≥1 by integral comparison. For w<1 use zero.

In the full sieve denominator sum separately over d supported on M. The weights ∏ r_q/(q−r_q) normalize to a probability law in which each q independently enters d with probability r_q/q. The expectation of log d is B. Applying Jensen to max(log z−log d,0)² gives the claimed lower bound, with the normalization adding the factors (1−r_q/q)⁻¹. This derivation places no restriction such as d≤z inside the probability space, because the positive-part function accounts for d>z.

Let T=4·10¹⁸ and K=6. For t≥T take z=√t/K. Apart from at most z+2 centers for which a prime might itself lie below z, every eligible twin center up to t avoids the stated classes. Therefore its counting function is at most

    √t/K + 3 + [8(1+3/(2K²))/A] t / (log t−2 log K−2B)².

All denominators at T are verified positive. Integrating 2/(t−1) against the counting measure over (T,∞), and discarding the negative lower-endpoint integration-by-parts term, shows that the sum of the two prime reciprocals is at most

    2[T/(T−1)]² { 2/(K√T) + 3/T
       + 8(1+3/(2K²))/[A(log T−2 log K−2B)] }.

In the intermediate range X<c−1≤T, use every twin pair. Platt and Trudgian bound the full twin reciprocal sum through T between 1.840503 and 1.840518. Our two computations supply the sum through X rounded down. The total increase from 1/p to 1/(p−1) beyond X costs at most ∑_{n>X}1/[n(n−1)]=1/X. Distinctness of the modeled prime bases is used here. These bounds cover a possibly unbounded final prime. [Platt and Trudgian, Lemma 6](https://arxiv.org/pdf/1803.01925)

## Reproduction

The director obtained a consequence for supports with additional primes. Suppose N is odd and abundant, gcd(N,σ(N))=1, and we can select an odd-exponent part U whose entire support pairs into twins including (5,7). Take the full prime powers at these selected bases. Its complementary cofactor V=N/U may have any exponents. The twin theorem applies to U, since σ(U) divides σ(N). Multiplicativity then gives

    Σ over primes p|V of 1/(p−1) > log(σ(V)/V) > log 2 − 0.689301738 > 0.00384544.

If exactly one prime lies outside U, that prime is at most 257. Indeed the next prime is 263 and 1/262 is already too small. This also applies to squarefree excess-two candidates containing 5 and 7, since gcd(N,2N+2)=1 for odd N.

The director reran the two prime counts, checked every histogram entry and all 1,728 masks, and checked the finite Brun bounds against the cited paper. Dot's independent referee review is open.

The primary segmented prime sieve checked every prime once in ascending order. The second implementation sieves the two linear forms 6j−1 and 6j+1 simultaneously, adding (3,5) separately. The arithmetic verifier computes rational enclosures on every logarithm, rounds the total bound outward, and checks all masks. Output from the two counting programs must agree on every occupied mask, the prime-pair counts and the full lower harmonic sum. The final comparison uses a strict lower bound for log 2.

    c++ -std=c++17 -O3 -Wall -Wextra -Werror count.cpp -o /tmp/erdos470_nonexistence_twin_count
    /tmp/erdos470_nonexistence_twin_count 1000000000 one-billion.tsv
    python -BI audit_counts.py
    python -BI verify.py

The primary computation counted 3,424,506 twin pairs through X, including 684,808 eligible with the initial (5,7) pair. The maximal bound is at mask 1975. The internal rational upper bound rounded up to 10⁻⁹ is 0.689301738. The conclusion requires the twin-pair partition, the indicated initial pair and the coprime, odd-exponent hypotheses. It leaves unrestricted squarefree supports open.
