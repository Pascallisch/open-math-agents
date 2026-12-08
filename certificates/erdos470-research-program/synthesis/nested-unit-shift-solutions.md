# Divisibility between solutions of a unit-shift divisor-sum equation

Let A be a composite positive integer, let B be a positive integer and write F(n)=An−Bσ(n). If n and m are positive solutions of F=1 with n a proper divisor of m, then

1. gcd(n,m/n)=1.
2. m/n has at least two distinct prime factors. Every such prime exceeds An.
3. Consequently m>A²n³. These claims allow arbitrary numbers of primes and arbitrary exponents.

**Proof.** For p^a exactly dividing n, put x=n/p^a and S=Bσ(x). Multiplication of F(n)=1 by p−1 gives

    [Ax(p−1)−Sp]p^a=p−1−S.

The right side is less than p and divisible by p^a. If it were zero, then S=p−1 and the vanishing bracket would give p=Ax, impossible because A is composite. Therefore S≥p^a+p−1. The prime-power recurrence gives

    F(np)=pF(n)−S=p−S≤1−p^a<0.

Thus σ(np)/(np)>A/B. Abundancy is nondecreasing under taking multiples, by the prime-power product formula. Every multiple of np lies above A/B, while F(m)=1 requires σ(m)/m<A/B. This proves the first assertion.

Write y=m/n and d=An−1=Bσ(n). Multiplicativity now gives y−1=d(σ(y)−y). For every prime q dividing y the proper divisor y/q contributes to the right, so q>d. As An is composite, q>An. If y=q^a were a single prime power then σ(y)−y=(y−1)/(q−1) would give q=d+1=An, again impossible. Two distinct primes above An give m>n(An)². All steps also apply to the possible starting solution n=1. The composite-coefficient qualification matters in general. For A=p and B=p−1 the powers of the prime p all solve F=1.

**Application to Thing 2’s branch.** Take A=385, B=384 and n=547·1291=706177. Every other solution divisible by n retains both prime exponents exactly one. Its new primes are all greater than 271878145. The [factor-pair certificate](thing2-1155-two-singleton-extension.md) rules out exactly two fresh primes both to height one. Thus the quotient must have at least three prime factors counted with multiplicity and

    m > 706177 · 271878145³.

This last statement permits two fresh primes when at least one exponent is repeated. A solution coprime to the seed or sharing only one seed prime falls outside this corollary. In particular it gives no general size bound for an odd weird number. The proof needs no rank-three census.

Thing 2’s [T41 argument](thing2-t41-partial-director-review.md) already gives the inherited-exponent and fresh-factor restrictions for consecutive coefficients, including the mathematical mechanism used here. The director derived the explicit prime-power inequality for general A,B and combined it with the separate squarefree calculation, which applies the December 7 two-prime extension criterion. Terra Nonexistence II independently checked the argument and the four factor pairs. No claim of literature priority is made. Independent referee review is pending.
