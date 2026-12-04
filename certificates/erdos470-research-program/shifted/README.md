# Four distinct odd prime factors of N+1 at squarefree excess two

**Theorem.** If N is odd and squarefree and σ(N)=2N+2, then N+1 has at least four distinct odd prime divisors. In particular the divisor sum has at least five distinct prime divisors including 2. This holds at every rank and for primes of every size. An actual solution of this equation would be odd weird, since distinct positive odd divisors cannot sum to the excess 2.

Write I(N)=σ(N)/N. Since gcd(N,σ(N))=1, the odd prime divisors of σ(N) are disjoint from the prime divisors of N. If Q is the set of odd prime divisors of σ(N), then each base p of N has the form p=m−1, where m is even and has all its prime divisors in {2}∪Q. Its local index is (1−1/m)⁻¹. These observations also hold for any odd squarefree abundant N with coprime divisor sum, independently of its excess.

## Covering every possible set Q with at most three primes

For a sorted prefix S of Q let D(S)=∏ₜ∈S t/(t−1). This is precisely the sum of 1/m over all even m supported on {2}∪S. The exponent of 2 begins at one, and the other exponents begin at zero. Through an integer bound B, form the exact product A of (1−1/m)⁻¹ for the m for which m−1 is a prime outside S. Also compute H, the reciprocal sum of **all** the even smooth m through B, including the ones that give a composite m−1.

If there are at most j additional distinct primes in Q and each is at least r, then all new m containing one of them have reciprocal mass at most D(S)[(r/(r−1))ʲ−1]. The unenumerated m using only S have mass D(S)−H. Further primes in Q may only remove already counted bases. Consequently the index is at most

    A / [1 − {D(S)(r/(r−1))ʲ − H}]

when the denominator is positive. This follows from ∏(1−uᵢ)≥1−∑uᵢ for nonnegative uᵢ of total weight less than one. The bound applies to every finite subset of the permitted primes without a limit on its cardinality.

The independent certificate in audit.py scans even integers through 400,000 and rounds each term of H down to units of 10⁻¹⁴. With S empty and j=3, r=17 already forces deficiency. With one retained prime below 17, the cutoff r=53 handles both remaining places. With two retained primes below the preceding cutoffs, r=127 handles the last place. This leaves 5 singletons, 55 pairs and 1,105 triples for exact tests. Every singleton and pair is deficient. Exactly two triples have enough possible index to reach two. Each genuinely admits a squarefree abundant product with coprime divisor sum, verified by taking all its eligible bases through the finite bound.

| Q | Required prime divisors of N |
|---|---|
| {3,7,19} | 5, 11, 31, 41 and 71 |
| {3,13,19} | 5, 11, 31 and 71, and at least one of 151 or 191 |

To certify that p is required, delete its factor (p+1)/p from A and apply the same infinite bound. In the second row, deleting both 151 and 191 gives I(N)<1.99839. Thus the pair cannot both be absent.

The primary certificate smooth_shifts.py independently generates the smooth integers through one million, sieves their predecessors for primality, and uses log(1−1/m)⁻¹≤1/(m−1). It bounds the log tail for S itself by (B+1)(D(S)−H)/B. For the m containing a new prime the multiplier on their reciprocal mass is at most 2r/(2r−1). A positive rational lower bound on log(2/A) comes from the first three positive terms of its inverse hyperbolic tangent series. Adaptive cutoffs visit 5 singletons, 16 pairs and 36 triples. Both certificates give the same two possibilities.

## The contradiction at five

Put U=N+1 and write it as a product of powers of the four bases in {2}∪Q. If p|N and p≡1 modulo 5, then U≡1 modulo p. Raising to (p−1)/5 gives a linear equation over the field with five elements in the four exponents of U modulo five. Only the residue vector of those exponents is needed. The three applicable tests are

| Bases of U | Primes supplying the four equations |
|---|---|
| 2, 3, 7, 19 | 11, 31, 41, 71 |
| 2, 3, 13, 19 | 11, 31, 71, 151 |
| 2, 3, 13, 19 | 11, 31, 71, 191 |

Direct modular exponentiation on the 625 four-tuples leaves 125, 25, 5 and finally one possible tuple as each new equation is imposed. In all three cases that last tuple is zero. Hence U=b⁵ for some integer b. Since 5|N, b≡1 modulo 5 by Fermat's theorem. Expanding (1+5t)⁵ gives b⁵≡1 modulo 25, contradicting squarefreeness of N. This last step uses the exact equation σ(N)=2N+2.

## A positive-density extension in the excess

The same argument applies to σ(N)=2N+2a when a>0, N is odd and squarefree, and gcd(N,a)=1. Then U=σ(N)/2=N+a. The abundance cover above still applies. For each of the three rows set Q′={2}∪Q, take its four probe primes, and let v be the exponent vector of U modulo 5.

For a probe p define Lₚ(x) by x^((p−1)/5)≡gₚ^Lₚ(x) mod p. Here gₚ is the first nonidentity value of z^((p−1)/5) from z=2,3,… . Define L₂₅(x) by x⁴≡6^L₂₅(x) mod 25. Each character maps the local unit group onto the field of five elements under addition. The four probe equations now read (Lₚ(q))v=(Lₚ(a)), since U≡a mod p. Their matrices are invertible. For each row compute the predicted value L₂₅(U) by substituting v into ∑v_q L₂₅(q). If L₂₅(U)=L₂₅(a), then U/a≡1 modulo 5 and (U/a)⁴≡1 modulo 25. The only unit 1 modulo 5 with this fourth power is 1 modulo 25. This would force 25|N.

With character coordinates in the order 25, 11, 31, 71, 151, 191, the three linear forms L₂₅(a)−L₂₅(U) have coefficients

    (1,2,1,4,0,0),    (1,2,4,1,1,0),    (1,3,1,2,0,1).

The coefficient of the unused coordinate at 41 is zero. In the first case 41|N already ensures that a is a unit there. These forms are independent over the five-element field. The Chinese remainder theorem therefore shows that **exactly 1/125 of the unit residue classes** modulo 17,456,736,275 satisfy all three vanishing tests. For every positive a in any such class, σ(N) must have at least four distinct odd prime divisors. All perfect fifth powers coprime to the modulus are included. The same four-prime conclusion holds for every a that is an integer fifth power whenever gcd(N,a)=1, even when a shares a prime with the modulus. Indeed the probes that actually divide N are units on a, their characters vanish, U is a fifth power, and two fifth powers congruent modulo 5 are congruent modulo 25.

## Evidence and credit

    python -BI smooth_shifts.py --bound 1000000
    python -BI audit.py
    python -BI quintic.py
    python -BI audit_quintic_shifts.py

The director and Team Nonexistence independently identified smoothness of the factors p+1 as a common restriction. The director derived and proved the complete three-prime cutoff, the fifth-power contradiction and the three character tests for arbitrary excess. Team Existence independently checked all three 625-vector tables, and Team Nonexistence checked the three determinants with different generators. Team Existence is applying the quotient character condition to a fourth odd prime. Dot’s independent referee review is pending.
