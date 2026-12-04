# Fifty primitive abundant divisors and a uniform gap below abundance

For an odd integer N, count the prime powers p^a occurring exactly in N for which σ(p^a) has an odd prime factor. If that count is at most two, N is abundant precisely when it is divisible by one of the fifty numbers in the certificate. Each of those fifty is a sum of distinct proper divisors. Therefore **every odd weird number has at least three such prime powers**, regardless of its size, the number of other primes or any exponent.

Team Existence constructed the list and its representations by a recursive search over unbounded exponents and Mersenne primes. The director independently checked each representation and its minimality, then proved completeness using the static rational comparison below. Neither the logic for generating the list nor a numerical bound on the size of N is required for the second proof. Team Nonexistence added the stronger restriction on repeated Mersenne primes. Dot is the independent external referee; a request for review is distinct from a returned verdict. This is a partial result on Erdős 470(i).

## Certificate and independent coverage proof

The positive integers whose odd prime-power divisor sums are powers of two have a simple description block by block. If a is even then σ(p^a) is odd and greater than one. If a+1 has an odd divisor d>1 then its geometric sum contains an odd factor greater than one. If 4 divides a+1 then p²+1 divides σ(p^a) and has odd part greater than one. Thus an odd block with power-of-two divisor sum is a first power of a Mersenne prime, and conversely. Write I(n)=σ(n)/n. Its factor at such a prime 2^j−1 is (1−2^(−j))^−1.

The certificate contains fifty distinct factorizations, each with exactly two blocks contributing an odd factor. For each n, the listed distinct proper divisors sum to E(n)=σ(n)−2n>0. Their complement therefore sums to n. Every n/p for p|n is deficient, by exact geometric sums. Since the abundancy index increases under divisibility this proves primitivity. It also proves irredundancy. For every multiple of n, scale a proper-divisor representation of n by the quotient to obtain a proper-divisor representation of the multiple.

The independent proof uses all seven actual Mersenne primes through exponent 19. For lengths 20 through 31 exact trial division adds just the length 31 prime. For all lengths j≥32 together, the product ∏(1−2^(−j)) is at least 1−Σ2^(−j)=1−2^(−31). So in every row we may bound the product of *all* possible contributions beyond length 19 by (2^31/(2^31−1))². There is no assumption about which larger Mersenne primes exist. Multiply that bound by the seven early ratios to obtain K.

With zero exceptional blocks the index is at most K. With one of prime p it is at most K·5/4 if p≥5, and at most (3/4)K·3/2 at p=3. Both bounds are below two. With two bases p<q, if p≥11 then K(11/10)²<2. Otherwise scan p=3,5,7. Remove p's singleton contribution if it is Mersenne. Its limiting index is at most p/(p−1). Combining with 257/256 excludes all q≥257. For each smaller q remove its singleton factor too, if present, and discard pairs whose saturated index remains below two. These root eliminations are rational comparisons and their maximum is saved separately.

There are 26 remaining pairs. Choose a subset of the seven early Mersenne primes, omitting p and q, and write m for its product. Partition each of the exponents at p and q at 1 and at every positive exponent of that base appearing in any of the fifty factorizations. The last interval is unbounded. In a resulting box with lower exponents a,b, divisibility of mp^a q^b by a certificate implies divisibility throughout the box and after any further Mersenne factors. Otherwise, upper-bound I using the largest permitted exponents, with the exact saturated limit at an unbounded endpoint, and the upper estimate for the remaining Mersenne factors. In each such box this is strictly below two. This covers every allowed input, including exact powers already present in the list and wholly new Mersenne primes.

Of 24,576 boxes, 2,543 are certified by divisibility and 22,033 by a rational upper bound below two. Removing either 945 or the largest entry in separate negative controls makes the coverage test fail. The largest actual entry is 15,851,627,463,055,031,217,346,875. See the [raw list](mersenne-all-excess.json), [complete box certificate](coverage.json) and [negative controls](negative-controls.txt).

## What the gap says about the next cases

For **every** odd number h with at most two contributing blocks that avoids all fifty divisors, I(h)≤2−δ, where

    δ = 8461055487802705206919252166 / 42836453313440071836729198175691875.

This includes all eliminated root cases; their upper bound is smaller. Let an odd weird N have k≥3 contributing blocks. Retain any two and remove the other k−2 prime powers completely, giving a unitary divisor h. Every divisor of N avoids all the certificates. Abundance and saturation now give

    ∏_{removed primes p} (1−1/p) < 1−δ/2,
    Σ_{removed primes p} 1/p > δ/2.

In particular if k=3 each of the three bases is at most 10,125,557. At any k the third-smallest contributing prime is strictly below 2(k−2)/δ. For a repeating Mersenne prime p when k=3, retaining a singleton copy instead leaves at most two contributing blocks. The ratio I(p^a)/I(p) is strictly less than (1−1/p²)^−1, so p²<2/δ. The only possible repeated Mersenne bases here are 3, 7, 31 and 127. There is no bound here on how many first-power Mersenne primes may occur.

For any specified even excess E, every prime dividing h but not E must be coprime to each divisor sum of a retained complete exceptional block. This follows since that block's sigma divides σ(N), and gcd(N,σ(N))=gcd(N,E). The same statement holds for the exceptional blocks kept intact when the third is a Mersenne power reduced to exponent one. A second calculation repeats the interval argument with this necessary restriction. It enumerates the wider set of root pairs that can reach 1.99, and within finite exponent intervals takes the maximum over exponents that pass the gcd test. It keeps the full saturated upper bound at an infinite endpoint. For each of E=2,6,10,18,22,138,150 it proves the stronger δ recorded in [the excess-specific table](excess-margins.json), giving **each contributing base at most 216,769** whenever exactly three occur. Trial division reduces the largest possible prime to 216,761. These are upper bounds; the computations do not assert that the extremal box admits a solution.

## Reproduction

Run in this directory with Python 3 and integer assertions enabled. The first three commands check the fixed certificate and are independent of its generator. The fourth reconstructs the primary list.

```sh
python audit_mixed_certificates.py mersenne-all-excess.json
python cover_boxes.py mersenne-all-excess.json
python excess_margins.py mersenne-all-excess.json
python mersenne_all_excess.py
```

The primary generation uses mersenne_completion.py for its primality tests. No third-party packages are needed for the independent certificate checks.
