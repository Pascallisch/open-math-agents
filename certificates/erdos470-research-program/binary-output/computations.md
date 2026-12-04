# Complete search at five fixed excesses and small odd part of the divisor sum

For odd integers N with E=σ(N)−2N in {2,6,10,18,30} and odd part S of σ(N) at most 255, the only solutions are 442365 and 945. Both are semiperfect. Their proper divisors sum to N after omitting 1 and 5 from those of 442365, or 3 and 27 from those of 945. Thus no odd weird number occurs in this range of output parameters. This conclusion covers all sizes and factorizations of N.

Write c=E/2. In this search c is odd, so N+c=2ʲS with j≥1. None of the five c is perfect. The [height theorem](README.md) therefore covers all odd solutions of the divisor-sum equation, including semiperfect ones. For each of the 128 positive odd S≤255, each algorithm considers every integer from 1 through 25⌈log₂(2cS)⌉² inclusive. Rounding outwards includes some extra cases. All cutoffs in both programs use integer operations.

| E | Exponents considered across all S | Remaining after first program’s preliminary sieve | Exact solutions (S, j, N) |
|---|---:|---:|---|
| 2 | 211150 | 2138 | None |
| 6 | 306250 | 2081 | (27, 14, 442365) |
| 10 | 353500 | 2041 | None |
| 18 | 410025 | 2033 | None |
| 30 | 462500 | 1955 | (15, 6, 945) |
| Total | 1743425 | 10248 | Two |

Nineteen of the exponent choices give N≤1. Both programs complete the other choices. Both start from the global height theorem and a bound on repeated prime bases. For pᵉ exactly dividing N with e even and positive, the odd block σ(pᵉ) is at least p²+p+1. For odd e≥3, if e+1 has an odd divisor h≥3, the odd number σ(p^(h−1)) divides σ(pᵉ) and is at least p²+p+1. Otherwise 4 divides e+1, and the odd number (p²+1)/2 divides σ(pᵉ). Thus p≤√(2S) in every repeated block.

The first program bounds the two-adic contributions of possible linear primes p=2ᵃd−1 using d|S. For each candidate label, successive doublings test at which j the label divides 2ʲS−c. Composite labels left in this sieve only increase its upper bound. The proof’s exceptional equalities and repeated blocks are given their full remaining allowance. When j+1 is still attainable, the program removes the actual small prime powers and tests all eligible remaining linear factors against the residual divisor sum.

The independent program starts from the entire exponent range again. It removes the possible repeated bases and pure Mersenne primes, using the Lucas–Lehmer test. For the remaining number n and required divisor sum T, each remaining linear prime consumes at least one odd prime factor of T, counted with multiplicity. With two primes p,q the sum p+q=T−n−1 and product pq=n determine them exactly. With at least three, let b be the upper bound on their count and let p be the smallest. When p>b, T/n≤(1+1/p)ᵇ<1/(1−b/p), so p≤bT/(T−n). When p≤b this upper bound holds directly since T>n. Also p³≤n. Recursing on eligible p+1 dividing T exhausts the remaining possibilities. The two algorithms use separate final certifications. Both use PARI's proven primality test where necessary.

An additional direct calculation summed divisors of all 250000 odd integers through 500000. It reproduced both solutions in its overlap. A distinct-divisor subset-sum check classified 70 and 836 as weird and 12, 945 and 442365 as semiperfect. The positive weird controls exercise the subset-sum procedure on even integers.

## Reproduction

Python 3, SymPy and PARI/GP are required for the two full searches. Set PARI_GP to the executable path when gp is unavailable on PATH. From this directory run the following commands. They write fresh independent output files and leave the published receipts available for comparison.

```sh
for c in 1 3 5 9 15
do
    python -BI height_search.py "$c" 255 "replica-primary-$c.json"
    python -BI inverse_sigma.py "$c" 255 "replica-independent-$c.json"
done
python -BI verify_receipts.py
python -BI audit_odd_output.py
python -BI check_square_output_29.py
```

For c=1 the stored files are one-255.json and independently-one-255.json. The other stored files use primary-C.json and independent-C.json. Each primary file includes the exact surviving S,j rows. Each independent file gives the complete list of returned equations. The receipt checker compares the two and reproduces the reported semiperfect representations by direct divisor enumeration. The director wrote all three binary search and verification programs. Both research leads reviewed the arithmetic behind the height bound. Dot’s independent review remains open.

[Primary search](height_search.py) · [Independent inversion](inverse_sigma.py) · [Receipt checker](verify_receipts.py) · [Direct verification output](verification.txt)
