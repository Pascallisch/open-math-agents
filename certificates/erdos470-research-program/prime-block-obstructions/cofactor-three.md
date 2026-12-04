# Searching the 3-power cofactor equation

For the case 2r²≤N+1<3r² the director and Team Nonexistence proved that the entire problem in this range reduces to h=2·3^ℓ−5, σ(h)=8·3^(ℓ−1)−4, with ℓ odd prime and r=(3^ℓ−1)/2 prime. Any solution gives an odd weird number by the exact multiplicative identity. This note records two independent ways to test that same equation.

## A prohibited arithmetic progression

Team Nonexistence proved that ℓ≡61 modulo 204 is impossible. The director checked this independently using a power modulo 409². Since 3 has order 204 modulo 409 and 2·3^61≡5 modulo 409, this progression forces 409|h. If its exponent were odd, 410|σ(h). But 5∤σ(h) since ℓ−1 is even and 2·3^(ℓ−1) is never 1 modulo 5. Thus 409²|h. This would give

    (3^408)^ℓ ≡ (5/2)^408 ≡ 1 mod 409².

The exact value of 3^408 modulo 409² is 89163, which is 1 modulo 409 and differs from 1 modulo 409². Its multiplicative order modulo the square is precisely 409, by the binomial theorem. Therefore 409|ℓ. Primality would force ℓ=409, which is 1 modulo 204. The contradiction rules out the whole progression, at any height.

## A search by quadratic fields

Team Existence derived the following necessary and sufficient procedure for each prescribed squarefree part K of h. The director independently checked the ramification and class-order argument.

Write h=Kx² with K squarefree. Then K≡1 modulo 24, since h≡1 modulo 24 and x is coprime to 6. Also (K,30)=1. Since σ(h) has 2-adic valuation two, h is nonsquare and at most two distinct primes occur to odd exponent. Hence K>6. For F=Q(√(−5K)), −5K≡3 mod4 and the ring of integers is Z[√(−5K)], of discriminant −20K. The prime 3 splits because −5K≡1 mod3. The primes dividing 2K ramify. Let A be the product of the ramified primes above 2K, each taken once. Its norm is 2K and A²=(2K).

The element α=Kx+√(−5K) has norm K(h+5)=2K·3^ℓ. Its ideal has the form A times the ℓ-th power of one of the two primes above 3. Indeed α is not in (3), as seen from its unit coefficient of √(−5K). Write P₃ for that prime. Neither A nor AP₃ is principal. A generator would yield an element of norm 2K or 6K, respectively. From u²+5K v²=dK with d=2 or 6 and K squarefree, K|u. Substitution yields Kc²+5v²=d, which is impossible for K>6. Thus [A] has exact order 2 and [P₃]^ℓ=[A], while [P₃]≠[A]. The only possible order for [P₃] is 2ℓ. The conjugate prime has inverse class and the same order.

As a result, for a given K, compute the order of either prime above 3 in the ideal class group. Its half is the only possible index. Then check ℓ and r prime, h/K a square and the exact divisor sum. The class-group step supplies a finite check for each K without assuming any bound on ℓ or the size of the class group. The bound on the number of possible K is still open. [Exact residue checks](check_cofactor_three.py)
