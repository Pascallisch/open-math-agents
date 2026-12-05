# Fermat-prime suppliers in the k=14632 precursor

Let A=8633, B=8064 and suppose an exact precursor AV−B sigma(V)=1 has V=r^a Z², where r is prime, a is odd, and gcd(r,Z)=1. With k defined by the existing exact inverse, suppose k=14632. Then

    B sigma(Z²) = r−1+k r^a.                             (1)

The following results apply at a=5, and also at every a=5 (mod 65536). The latter progression makes r^a=r^5 modulo 5,17,257,65537 for all r, including zero residues. Each modulus is coprime to B.

For a Fermat prime ℓ (so ℓ−1 is a power of 2), if ℓ|sigma(Z²), some prime-power block p^(2e)||Z² satisfies ℓ|sigma(p^(2e)). Necessarily p=1 (mod ℓ) and ℓ|(2e+1): otherwise the order of p modulo ℓ would be an odd divisor >1 of the power of 2, impossible. Thus the block exponent is at least ℓ−1. Also the precursor equality gives gcd(V,sigma(V))=1, and reducing modulo any odd ℓ|sigma(Z²) forces (Ar/ℓ)=1.

The exact finite root and character checks are:

| ℓ | roots of r−1+14632r⁵ mod ℓ | character (Ar/ℓ) |
|---:|:---|:---|
| 5 | 2 | +1 |
| 17 | 4 | −1 |
| 257 | 16, 48 | −1, +1 |
| 65537 | none | — |

Thus r=4 (mod 17) and r=16 (mod 257) are impossible. If r=48 (mod 257), (1) forces 257|sigma(Z²), and therefore a prime p=1 (mod 257) occurs in Z² to exponent at least 256. The first such odd prime is 1543. By AZ²=r+kR_a and R_5<2r^5,

    A·1543^256 <= AZ² = r+kR_5 < (2k+1)r^5.

The exact integer comparison A·1543^256>(2k+1)·10^815 gives r>10^163. This bound uses a=5; it is not asserted for general a in the larger congruence progression. The occurrence of 257 is conditional on r=48 (mod 257), not automatic.

The 5 row similarly forces a p=1 (mod 5) block of exponent at least 4 whenever r=2 (mod 5). The 65537 row is different: it shows unconditionally, for k=14632 and a=5 (mod 65536), that 65537 does not divide sigma(Z²). Hence no p=1 (mod 65537) can occur with its exponent in Z² congruent to −1 (mod 65537). This is a global support/exponent restriction at arbitrary rank, not a proof that k=14632 is impossible.

Replay `python3 m6-fermat-supplier.py`. It uses only exact integers and trial-division primality, exhausts all residues at each modulus, computes Euler characters, proves 1543 is the first odd prime 1 mod 257, and checks the large inequality. No precursor or weird-number equality is claimed.
