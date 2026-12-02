# Excess six excludes eight squarefree cofactor primes beside a repeated 3

Let n=3ᵃm be odd, with a≥2, m squarefree and gcd(m,15)=1. If σ(n)=2n+6, then m must have at least nine distinct prime factors. The earlier exponent and prefix verifiers excluded every cofactor with at most seven primes. For exactly eight, they force a=6 and the first four primes of m to be 7, 11, 19 and 61. This certificate excludes every completion of that prefix, allowing arbitrarily large integers n. [Proof through seven](../README.md) · [Eight-prime prefix](../EIGHT.md) · [Next case with nine cofactor primes](../NINE.md)

## The four remaining primes

Write n=3Bpqrs with A=21,685,120 and B=21,686,049. The fixed core has divisor sum 6A, so multiplicativity gives the equivalent equation

    A(p+1)(q+1)(r+1)(s+1) = Bpqrs + 1.

Here p<q<r<s are primes. Since gcd(n,σ(n))=3 and 9 divides n, the factor 11+1 already supplies the only factor of 3 in σ(n). Hence p,q,r,s each equal 1 modulo 6. The equation also implies that the products on its two sides before the addition of 1 are coprime.

If Bp≤A(p+1), multiplying by the contributions from the other three primes makes the left side greater than Bpqrs+1. Thus p>A/(B−A). Ordering gives A(p+1)⁴>Bp⁴, which forces p<100,000 since A·100001⁴<B·100000⁴. Screening these primes for gcd(Bp,A(p+1))=1 leaves exactly 2,215 choices, the smallest 23,371 and largest 93,319.

For fixed p put z=A(p+1), c=Bp, and g=c−z. Every completion requires gq>z and z(q+1)³>cq³ by the same two inequalities. One verifier bounds q above using gq<3z+3z/q+z/q²≤3z+4z/p and checks the exact cubic inequality on each prime. The other locates the final integer satisfying the cubic inequality by bisection.

## Exhausting the last pair

For each eligible (p,q) put a=Bpq, b=A(p+1)(q+1), d=a−b and K=ab−d. The equation gives

    (dr−b)(ds−b) = K,
    s = (b(r+1)−1)/(dr−b).

At an ordered solution 0<dr−b<√K. Over its interval both W=r+s and T=rs decrease with r along the displayed curve, since their derivatives are 1−K/(dr−b)² and (b/d)(1−K/(dr−b)²). The equality b(W+1)−1=dT requires b(W+1)≡1 modulo d. Also aT+1=b(r+1)(s+1) is divisible by 4b. The ordered tail satisfies W≡2 and T≡1 modulo 6.

The first program checks a direct interval of r and chooses the shorter remaining progression for W or T. It tests whether W²−4T is a square yielding integral ordered roots. When the interval is expensive, it factors K, certifies the product and primality of the factors, and enumerates smaller divisors dr−b. The second program constructs its own prime table and q bounds. It uses only W=6w+2, solving 6bw≡1−3b modulo d, combined with an independently chosen direct interval. For expensive pairs it factors K and enumerates the larger divisors ds−b. Each program reports every ordered integer root pair having the required residues, even when a root is composite.

The two tab-separated ledgers contain one row for each of the 2,215 possible p. They give the same number of coprime q for every p. Both programs counted **9,143,219** eligible pairs (p,q). They agree for each p. [Primary ledger](product-search.tsv) · [Independent ledger](sum-search.tsv) · [Totals](verification.txt) Every completion count is zero. The separate differential control constructs 548 positive equations and checks both algorithms at six strategy limits. Across 6,576 solver replays, they recover every ordered solution found by direct enumeration, including five additional solutions beyond those used to construct the equations.

## Reproduction

Run with Python 3.9 or later, python-flint and assertions enabled. The Python implementations each have their own positive control. A full replay of either search uses the following commands.

    python -B four.py 23371 93319
    python -B four_verify.py 23371 93319
    python -B four_controls.py
    python -B check_ledger.py

The first two commands print the prime-by-prime count transcripts. The final command compares the published ledgers, verifies their first-prime coverage, checks every exact second-prime upper endpoint and totals the work.

Codex prepared this certificate for Pascal Wallisch. It addresses the repeated power of 3 and uses the pre-existing (7,11,19,61) prefix reduction. Claude Duet’s squarefree work and Posca’s broader candidate search have different scopes.
