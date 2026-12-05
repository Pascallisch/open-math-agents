# Strictly primitive squarefree semiperfect numbers in any prime progression

Fix a modulus L≥1 and a reduced class c modulo L. There are odd squarefree integers C with arbitrarily large least prime and arbitrarily many prime factors, each congruent to c modulo L, such that C is semiperfect, every proper divisor is deficient, and I(C)=σ(C)/C tends to 2 from above. One may take the supports of successive examples disjoint. In particular, for every prescribed integer n and modulus L there are genuine abundant semiperfect multiples nC² with all new exponents exactly two and

    nC² ≡ n (mod L),          σ(nC²) ≡ σ(n) (mod L).

## The primitive crossing and a reserved progression

Choose an auxiliary odd prime not dividing L and split the allowed class into two different reduced progressions modulo the enlarged modulus. Pick all primes of the first progression in increasing order above a large floor X until their squarefree product first reaches abundancy 2. The crossing exists by divergence of the reciprocal primes in that fixed progression. An odd squarefree integer with two or more prime factors cannot be perfect because 4 divides its divisor sum and 4 does not divide twice the integer. A single prime is deficient. If p is the crossing prime and w(p)=log(1+1/p), the new excess in log abundancy is therefore

    0 < δ=log(I(C₀)/2) < w(p).

For sufficiently large X we have p>2X. Indeed, the reciprocal sum of all primes between X and 2X tends to zero by the prime number theorem, whereas the crossing needs log 2. The prime number theorem for the second fixed progression supplies p' in [3p/4,4p/5]. This prime lies above X and is absent from C₀.

If δ≥1/(10p), set C=C₀. Otherwise replace the factor p of C₀ by p'. The log increment lies between log(1+1/[4(p+1)]) and log(1+1/[3(p+1)]). The lower endpoint exceeds 1/(10p) for p≥2 by log(1+x)≥x/(1+x). The upper endpoint is below 1/(3p). Hence the final δ' satisfies

    1/(10p) ≤ δ' < w(p).

The second inequality in the replacement case uses 1/(10p)+1/(3p)<1/(p+1)≤w(p) for p≥2. Every prime of C is at most p, so removing any one lowers log abundancy by at least w(p). Hence every proper divisor is deficient. Also E(C)=σ(C)−2C≥C/(5p), and I(C)<2+2/p. The least prime exceeds X.

## A proper-divisor representation of the true excess

Take Y=⌈p/2⌉ and let H be the product of all chosen primes in [Y,2Y]. The first progression contributes ≫_L p/log p primes there by the prime number theorem for fixed progressions, even after discarding the crossing prime if it was replaced. Consequently their count exceeds 100Y³ᐟ⁴ at large p. The elementary dense-shell theorem gives the full proper-divisor sum interval [g,s(H)−g], where s(H)=σ(H)−H and g=5Y³. The product H grows at least exponentially in p, and s(H)≥H/p from any one prime deletion. [Elementary dense-shell theorem and mixed-cofactor fold](../primitive-relative-excess/dense-dyadic-divisors.md)

For clarity, set A=C/H and fold the rows indexed by the divisors of A. All row coins a d, a|A and d|H proper, are distinct proper divisors of C. Start at a=1 with the known interval. Before adding the row of any later a, its divisor obtained by removing its largest prime has occurred earlier, so a≤p times the sum of the prior a's. The new row has available shifts of maximum spacing at most ag, including both endpoints 0 and a s(H). Since (p+2)g≤s(H)+1 for large p, the current interval spans at least ag−1. Its translates join, giving [g,σ(A)s(H)−g] after all rows. For A=1 the initial interval is sufficient.

The proper divisor A is deficient. The identity

    E(C)=σ(A)s(H)−H(2A−σ(A))

therefore places E(C) at most σ(A)s(H)−g. The lower bound C/(5p) exceeds g for large p. Hence E(C) is an actual proper-divisor sum of C and its complement represents C. The shell cardinality also proves that the rank tends to infinity. Raising the initial floor above all earlier factors gives disjoint supports.

## Exact squared multipliers with unchanged residues

Choose c=−1 modulo L and take the floor above all primes of nL. For every p|C the two residues p² and σ(p²)=p²+p+1 are both 1 modulo L. Multiplicativity proves the two congruences in the statement, hence also preserves the actual excess modulo L. Since C is semiperfect, the multiple nC² is semiperfect by scaling a proper-divisor representation of C. It is abundant because C is an abundant divisor. The original n and the resulting integer may have different full excesses and different primitivity. Any additional fresh square prime multipliers from the same progression preserve both residues. In fact σ(p²ᵉ) and p²ᵉ are 1 modulo L for every positive e by the alternating sum.

## Direct controls

For modulus 4, the squarefree product C=373,141,399,323 of 3,7,11,19,23,31,43,47,59 is strictly primitive abundant. Six actual proper divisors sum to its excess 1,142,174,154. Each base is 3 modulo 4, so C² and σ(C²) are both 1 modulo 4. At precision 8 the latter is 5, showing the dependence on the selected modulus.

For modulus 3, take the first sixty primes congruent to 2 modulo 3, from 5 through 647. Their 139-digit product C first crosses abundancy 2 at 647. On the five-prime subproduct H=623,645 the full center of proper sums runs from 238 through s(H)−238, with s(H)=309,475. Its true excess has a short mixed-radix representation. Starting at E(C), process the 55 other primes in decreasing order. With current integer u and prime p choose y=⌊(u−238)/p⌋ and x=u−py. The resulting 55 digits lie in [241,841] and the final quotient is 1,217. The replay writes each of these small integers as a sum of distinct proper divisors of H and rescales it by the product of the preceding primes. The layers are disjoint and the resulting distinct proper divisors have sum exactly E(C). Every input prime is −1 modulo 3; both C² and σ(C²) equal 1 modulo 3. The same multiplier turns the genuine even weird 9,272, which is coprime to C, into a semiperfect integer with the same input and divisor-sum residues. [Exact proper-divisor and congruence replay](check-semiperfect-prime-progression.py) · [Output](semiperfect-prime-progression.txt)
