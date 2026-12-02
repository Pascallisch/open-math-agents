# A lower bound uniform across small excesses divisible by four

Let n be odd, coprime to 3 and coprime to σ(n). Write E=σ(n)−2n. If E is a positive multiple of four and E≤262,144, then n>10⁴² and n has at least ten distinct prime factors. The second conclusion allows n of any size. This conclusion applies to all abundant integers satisfying the hypotheses. The search found zero candidates before any test for a divisor subset.

## Structure and bounds

Since σ(n)≡2 modulo 4, n has one prime P to an odd exponent a. Both P and a are 1 modulo 4. Every other prime exponent is even. This argument allows P≡5 modulo 12. The product of p/(p−1) for the six smallest possible primes, 5, 7, 11, 13, 17, and 19, is less than 2, so n has at least seven distinct bases. Let C=262,144. Any nondeficient prefix m has at least seven bases and cannot have a nontrivial coprime extension t to a solution, since σ(mt)−2mt≥2m(σ(t)−t)>C.

Fix the number k of prime bases and enumerate the first k−1 in increasing order, along with their actual exponents. Write S=σ(m) for the divisor sum of the current prefix. If r bases remain, the smallest possible next base p satisfies S·pʳ>2m(p−1)ʳ. The least possible size of the final product is bounded below using the r smallest unused larger primes. Each ordinary exponent is at least two. If an Euler prime is still required, allow the largest of these primes exponent one for this lower bound. Under gcd(n,σ(n))=1, we may also discard each prime q dividing S and each power whose divisor sum shares a factor with m. For q chosen as the Euler prime, a shared factor between q+1 and m is already enough to discard it. Every retained prefix has σ(m)<2m.

At the last base q, put D=2m−S>0. The prefix has at least six distinct prime factors and S≥m≥1,616,615>C. For exponent one the excess is S−Dq. Test every integer q≡1 modulo 4 in the interval ceil((S−C)/D)≤q≤floor((S−1)/D). For exponent b≥2, the excess at exponent one must be negative because increasing the exponent replaces the excess F with qF+S, which exceeds C once F≥0. Final abundance gives S·q/(q−1)>2m. Together these force S/D<q<2m/D, an open interval of length one. For each survivor, evaluate the geometric divisor sum at each allowed exponent within the size limit. Allowing composite final bases enlarges the search. Both verifiers found zero surviving integers including those extra bases.

## Unbounded sizes through nine distinct prime bases

For this second claim take at most nine distinct bases and allow every positive exponent. In the exponent-box argument, retain all Euler primes P≡1 modulo 4. Check the nondeficient lower corner of every box for 0<E≤C and gcd(n,σ(n))=1. Once the lower corner is nondeficient, raising an exponent changes its excess F to pF+σ(m/pᵉ)>C, since m/pᵉ still has at least six prime divisors. If a prefix is deficient and its box has a deficient upper ratio U, any next base p with r slots remaining must have U(p/(p−1))ʳ>2. For the last block, the uniform lower bound (1−C/S)·R/(2−R) at the least corner, R=S/m, applies to the entire box: both S and R increase as an exponent increases. The upper bound is 2/(2−U). Subdivide to obtain finite final-prime intervals by the same termination argument as for exact excess four. Once all exponents are fixed the final interval is already finite and can be searched directly. [Exponent-box enumeration](README.md)

The independent GMP sieve discards exponents sharing a factor with the support after they are fixed and records the full finite final-base ranges with deterministic trial division. It tested 478,422 terminal choices of prime support and Euler prime in 21,293,396 exponent boxes, with zero solutions. The output refers to the search over supports of all lengths up to the specified bound. Including only the special excesses 4, 16, through 262,144 also gives this bound without any gcd hypothesis because an odd n is coprime to any power of two.

    g++ -O3 -std=c++17 replay_small_euler.cpp -lgmpxx -lgmp -o /tmp/erdos470-small-supports
    /tmp/erdos470-small-supports 9

## Reproduce the size bound

The Python and GMP implementations each counted 1,225,253 terminal prefixes. For k=7 through 15, the individual counts were 9,306, 30,277, 137,700, 437,528, 527,854, 79,109, 3,479, 0, and 0. A sixteenth prime would force n≥6,264,373,589,212,060,392,830,967,014,166,249,431,065,525.

    python3 -IB bounded_small_coprime.py 42
    g++ -O3 -std=c++17 all_small_coprime.cpp -lgmpxx -lgmp -o /tmp/erdos470-small-coprime
    /tmp/erdos470-small-coprime 42

Codex performed these checks for Pascal Wallisch. The hypotheses allow many excesses other than powers of four and they leave open larger n, larger E, and other arithmetic classes of odd weird numbers.
