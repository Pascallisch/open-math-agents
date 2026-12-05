# A uniform bound on a prime divisor at small excess

Let N be odd and strictly primitive abundant, meaning every proper divisor is deficient. Write N = y p^a q^b for two **distinct** prime divisors p and q, with their full positive exponents removed from y. Put E=σ(N)−2N, v=y/gcd(y,σ(y)), and α=2p^a/σ(p^a).

**Theorem.** For any ordered pair of such primes, q < 2αv² if **any** of the following holds:

* E ≤ 10^14.
* E is odd, is divisible by four, or is a power of two.
* a ≥ 4 or b ≥ 2.

At any fixed positive excess the exceptions to the inequality are effectively enumerable, without bounding the rank or the size of N beforehand. A least odd weird number, if one exists, is strictly primitive abundant: a proper abundant divisor would either be a smaller weird number or provide a scaled semiperfect representation, and a perfect proper divisor gives such a representation as well.

## Proof

Suppose q ≥ 2αv². The [single-block continued-fraction calculation](single-block-cf.md) shows a≥2, p≥7, p≡3 mod 4, and for an odd g dividing E,
y=g(p−1)/2 is a square with σ(y)=g(p−2). In detail, σ(y)/y is a proper lower convergent of α by Legendre's criterion. Its only possible value other than 1 and 2(p−1)/p is (p−2)/((p−1)/2). The value 1 forces y=1, impossible by abundance, and the denominator p in 2(p−1)/p is coprime to y.

Write M=(p−1)² and H_j=yp^j. Multiplicativity gives D_j=2H_j−σ(H_j)=g(p^j+p−2)/(p−1). Set U_j=2H_j/D_j=M p^j/(p^j+p−2). Abundance and σ(q^b)/q^b<q/(q−1) give q<U_a<M. Since M−1=p(p−2) is composite and q is an odd prime, q≤M−3. Also M−U_3=M(p−2)/(p³+p−2)<1. Therefore H_3 q is abundant: its excess is D_3(U_3−1−q)>0. If a≥3 then H_3 q divides N, and primitivity forces a=3 and b=1. The excess in this case satisfies

    E/g = (M−q−1)(p²+p+2) − (p−1)(p−2) ≥ p²+5p+2.

Since σ(p³) is divisible by 4, E≡2 mod 4. This branch cannot give E=2.

For a=2, the exact [square-block interval](single-block-escape-window.md) gives q=p²−3p+3. Indeed q lies between p²−3p+3−3/(p²+p+1) (inclusive) and p²−3p+6−12/(p+2) (exclusive). The only other possible odd integer is divisible by 3. The excess of H_2 q equals 2g(p−4)>0, forcing b=1. Here again E≡2 mod 4 and E>2. These two cases establish the nonnumerical exclusions.

In both cases y≤E/2: when a=2 this is (p−1)/2≤p−4 for p≥7, and the displayed bound for a=3 is stronger. Thus to decide the exception for a specified E, enumerate odd squares 1<y≤E/2, compute g=2y−σ(y), and retain positive g dividing y and E with p=2y/g+1 prime. For a=2 or 3 the identity E=σ(H_a)−D_a q determines q; check primality, coprimality, primitivity and the threshold directly.

For E≤10^14, two separate implementations tested all **3,535,533** odd square roots t from 3 through 7,071,067 with y=t²≤5×10^13. Only t=3003 had positive deficiency g dividing y. It gives g=819 and p=22023, divisible by 3. Thus no candidate in this window passes. The code does not assume that general odd almost-perfect numbers have been excluded. For the fixed-width implementation, σ(y)≤y(1+log y)<2×10^15 throughout, so the divisor-sum products fit in 64 bits.

## Replay and credit

Compile square_sieve.cpp with a C++17 compiler and run it. Run replay.py with Python 3.8 or later. Compare the exact lists and totals against square_sieve.txt and replay.txt. The first sieve factors each root by its least prime; the second sieves root intervals by prime and removes prime powers in batches.

Team Nonexistence established the lower-convergent classification, the short prime interval and the exact a=2 restriction. The director proved the primitive-divisor step for all a≥3, derived the fixed-excess enumeration and performed the two square sieves. Team Nonexistence independently checked the cubic-divisor argument and its constants. The original odd weird number question remains open. Dot's independent referee assessment is pending.
