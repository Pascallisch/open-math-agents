# A quadratic-residue restriction on the Euler prime at excess four

Suppose n is odd, excludes the prime 3, and satisfies σ(n)=2n+4. The standard parity reduction gives n=P y² with P prime, P≡1 mod 12, and odd exponent a≡1 mod 4 at P. For every odd prime ℓ dividing the divisor sum of any complete prime-power factor of n,

    (−2 P / ℓ) = +1,

where the parentheses denote the Legendre symbol. Indeed ℓ divides σ(n)=2(n+2), whence n≡−2 mod ℓ. Also gcd(n,σ(n))=gcd(n,4)=1. Therefore (P y)²≡−2P mod ℓ, and this square is nonzero. In fact this same square identity holds modulo the entire odd part of the divisor sum, so one may take a Jacobi symbol with the odd part of each block divisor sum as a necessary computational test. A positive Jacobi symbol is only a necessary condition.

Since a is odd, P+1 divides σ(P^a). At every odd prime divisor ℓ of P+1 we have P≡−1 mod ℓ. The preceding identity forces 2 to be a quadratic residue modulo ℓ. The supplementary law of quadratic reciprocity gives ℓ≡1 or 7 mod 8. As P≡1 mod 4, (P+1)/2 is odd. All its prime factors are ±1 mod 8, so (P+1)/2 itself is ±1 mod 8. It follows that P≡1 or 13 mod 16. Combining this with P≡1 mod 12 gives

    P ≡ 1 or 13 (mod 48).

The full factor test is stronger than these two classes. For example P=109 is 13 mod 48 but its successor is divisible by 5, and 2 is a quadratic nonresidue mod 5.

A second independent arithmetic filter comes from σ(n)/2=n+2≡3 mod 4. Put P=4s+1 and a=4t+1. Each nonspecial q≡3 mod 4 contributes σ(q^{a_q})≡1 mod 4 because a_q is even. Each nonspecial q≡1 mod 4 contributes 1+a_q mod 4. The special term σ(P^a)/2 equals (P+1)/2 times a geometric sum of 2t+1 even powers of P, and so contributes (1+2s)(1+2t) mod 4. Multiplying shows

    s + t + Σ_{q≠P, q≡1(4)} a_q/2 ≡ 1 (mod 2).

Lastly v₃(n+2)=Σ_{q≡1(3)}v₃(a_q+1). This follows from lifting the exponent on each q≡1 mod 3. The remaining primes have even exponent and contribute 1 modulo 3 to σ(n). At least one q≡1 mod 3 consequently has a_q≡2 mod 3.

As a finite sizing check, there are 2,374 primes P≤100,000 in the original 1 mod 12 class. Of these 1,173 are 1 or 13 mod 48 and **566** pass the full factor test on P+1. These are possible Euler primes within that range. No upper bound of 100,000 on P is assumed. Run `python3 -B -I check_euler_filter.py 100000` to reproduce.

## Joint restrictions on the prime and its exponent

Write a=2b−1, where b is odd. The two odd factors

    F=(P^b−1)/(P−1),    G=(P^b+1)/2

have product σ(P^a)/2. For every prime ℓ dividing F the residue P is a square mod ℓ, since P^b≡1 mod ℓ and b is odd. The block test above therefore requires −2 to be a square mod ℓ, so ℓ≡1 or 3 mod 8. Every prime ℓ dividing G has −P a square mod ℓ, because (−P)^b≡1 mod ℓ; thus 2 is a square mod ℓ and ℓ≡1 or 7 mod 8. A residue x with x^b=1 and b odd is explicitly the square of x^((b+1)/2). The supplementary laws of quadratic reciprocity give both stated classes.

Both pairs of allowed residues are closed under multiplication mod 8. Consequently F≡1 or 3 mod 8 and G≡1 or 7 mod 8. Since P≡1 or 13 mod 16 already, direct reduction of F=1+P+⋯+P^(b−1) mod 8 and of P^b+1 mod 16 gives the following table. The eight cases exhaust the odd b modulo 8.

| P mod 16 | b mod 8 | F mod 8 | G mod 8 | Allowed |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | yes |
| 1 | 3 | 3 | 1 | yes |
| 1 | 5 | 5 | 1 | no |
| 1 | 7 | 7 | 1 | no |
| 13 | 1 | 1 | 7 | yes |
| 13 | 3 | 7 | 3 | no |
| 13 | 5 | 5 | 7 | no |
| 13 | 7 | 3 | 3 | no |

Periodicity follows from P⁴≡1 mod 16 and the sum of eight consecutive powers of P being 0 mod 8 in both cases. Together with P≡1 mod 3, this leaves only **(P mod 48, a mod 16) = (1,1), (1,5), or (13,1)**.

There is a stronger restriction on the individual factors of b. For any positive divisor h of b, both F_h=(P^h−1)/(P−1) and G_h=(P^h+1)/2 divide the corresponding F and G. For the second divisibility use that b/h is odd. Hence the table applies with h in place of b, whether h=b or a proper divisor. In particular,

* If P≡1 mod 48, **each prime factor of (a+1)/2 is 1 or 3 mod 8**.
* If P≡13 mod 48, **each prime factor of (a+1)/2 is 1 mod 8**.

The smallest prime equal to 1 mod 8 is 17. In the second case b=1 or b≥17. The special exponent is consequently **1 or at least 33**.
