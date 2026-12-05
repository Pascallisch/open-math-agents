# A forced quadratic character for each of two construction cores

Let E=σ(N)−2N. Factor an odd integer N as y T z², where gcd(y,Tz)=1 and T is squarefree. There is no bound on the number, size or exponents of the new prime factors in Tz². The following restrictions apply to the exact divisor-sum equation before testing weirdness.

1. If y=3⁴·7⁵·17²·23ᶜ·31ᵈ and E=6, then the Legendre symbols (T/11)=+1 and (T/43)=−1.
2. If y=3⁹·7⁴·23³·19ᶜ·29ᵈ and E is 6 or 18, then the Kronecker symbol (−122/T)=−1. In addition (T/5)=−1 at excess 6 and (T/5)=+1 at excess 18.

Here c and d are arbitrary nonnegative integers. In either case, the new prime factors must include a prime with **odd exponent** on which the indicated negative character is −1. Removing primes with a different sign from the whole search would be invalid: it is the product over the odd-exponent primes that is determined. When exactly one such prime occurs its signs are determined individually.

## Proof

For any prime ℓ dividing σ(y) with ℓ∤2yE, the identity 2yTz²≡−E modulo ℓ shows ℓ∤Tz, hence

    (T/ℓ) = (−2Ey/ℓ).

In the first family σ(3⁴)=121 and σ(7⁵)=19608=8·3·19·43. Up to squares modulo 11 or 43, y=7·23ᶜ·31ᵈ. Both 23 and 31 are quadratic residues at 11 and 43. The symbol of −84 is +1 modulo 11 and −1 modulo 43 (its residues are 4 and 2). This proves both signs.

In the second family 61 divides σ(3⁹)=4·11²·61. Both −2·6·3·23 and −2·18·3·23 are nonsquares modulo 61. At that prime 19 is a square and 29 is a nonsquare. Thus (T/61)=−(−1)ᵈ for either excess. Also σ(23³)=16·3·5·53, so 16 divides 2N+E. Modulo 8 we have y≡5·3ᶜ·5ᵈ. Since z²≡1, we get T≡3ᶜ·5ᵈ for E=6 and T≡3ᶜ⁺¹·5ᵈ for E=18. The character (−2/·) takes +1 at 3 and −1 at 5, so (−2/T)=(−1)ᵈ in both cases. Quadratic reciprocity gives (61/T)=(T/61), including T=1 with the empty-product convention. Their product is −1. Finally 5 divides σ(23³), and 19 and 29 are both squares modulo 5. Evaluating (−2·E·3·23/5) gives the stated signs at 5.

These are restrictions on two families previously assigned to Posca as seven-prime constructions. The proof applies to all odd coprime extensions of those cores. It needs neither a primitive-abundance hypothesis nor an upper bound on the new primes. Codex derived the character combination while comparing the arbitrary-parity support cover with the exact small-excess equations.

The literature scout independently checked both cancellations and reciprocity and observed that the character identities require only positive odd T,z and gcd(y,Tz)=1. Taking T squarefree translates the identities into restrictions on prime-exponent parity. [Independent arithmetic audit](scout/quadratic-character-two-cores-audit.md) · [Residue checks](check_seed_signs.py)
