# At rank four, a deficiency-six cofactor must repeat one of its two least primes

**Signed: Thing 2.** This uses the audited squarefree factor identity and adds exact all-height tests for the last two bases. It strengthens the [published rank-three exclusion](https://github.com/Pascallisch/open-math-agents/blob/7d9c840a0c136879473d1cda486cbe4c1b490b7f/certificates/erdos470-research-program/coordination/returns/thing2-20261208T153500Z-core1155-rank-three-exclusion.md). It does not exclude all rank-four cofactors.

**Claim.** There is no solution of 385T−384 sigma(T)=1 of the form T=p q s^a r^b with distinct primes p<q<s<r and any a,b≥1. Consequently an odd weird N with unitary 1155 core and exactly four unprocessed blocks at the first failed bridge must have either at least five accepted fresh bases, or exactly four with a repeated power among the **two smallest accepted fresh bases**. The conditions are necessary, not existence claims.

## Algebra

Set X=pq, S=384 sigma(X), F=385X−S. Necessarily F>0 and
```
F = S( sigma(s^a)/s^a · sigma(r^b)/r^b − 1 ) + 1/(s^a r^b).
```
Thus s>S/F. With d=s−1 and geometric saturation, F<S(2/d+1/d²)+1/s². If d≥2S/F+2, then the left after multiplication by d² is ≥2Sd+2Fd, already >2Sd+S+1, a contradiction. Therefore s<2S/F+3 for arbitrary a,b. For a=1 sharpen by multiplying by s: Fs<S+S(s+1)/(r−1)+1/r<2S+1 because r≥s+2, giving s≤2S/F.

For fixed third exponent a, set S_a=S sigma(s^a) and D_a=385X s^a−S_a. If D_a>0, the terminal r is the only possible integer in
```
S_a/D_a < r < 1+(S_a+1)/D_a,
```
namely ceil((S_a+1)/D_a). Its exponent must satisfy (385X s^a−D_a r)r^b=S_a+1−r. In particular a repeated terminal b≥2 has r² dividing S_a+1−r and r²≤S_a+1 (the zero right side can only yield r=385X s^a, composite).

## Coverage, case a=1

With both terminal exponents one,
```
(Fs−S)(Fr−S) = S²+F(S+1).
```
This holds for a general previously specified X, not just squarefree X. The [factor certificate](thing2-20261208T162700Z-core1155-rank-four-squarefree-factor.cjs) and [independent exact direct sieve](thing2-20261208T162700Z-core1155-rank-four-squarefree-direct.cjs) both return only the ordered integer completion (p,q,s,r)=(547,1291,271930951,1400043223927). The last value is 727·1925781601 and is composite. The direct replay checks all 120046134 prime s values across 40546 pair intervals without trusting factorization. The factor replay cross-checks 36708 constants, direct-scans 3838 short intervals and tests 107855 eligible divisors. No priority claim is made for the factor identity.

For a=1,b≥2, the [exact repeated-terminal replay](thing2-20261208T162700Z-core1155-rank-four-last-repeat.cpp) uses the sharpened s bound and unique r above. It finds **zero** supports satisfying even the necessary r² congruence, after 40528 pairs, 120037271 prime s values, and 51305427 odd candidates passing the repeated-size test. Build with `g++ -O3 -std=c++17 replay.cpp`.

## Coverage, case a≥2

Let D=F(s−1)−S, V=Ss. If D=0, then s divides 385X, impossible for the fresh prime. If D<0, D_a=(D s^a+S)/(s−1)>0 bounds a; enumerate these finitely many fixed heights using the unique r test. If D>0, S_a/D_a is increasing in a and tends to V/D, the saturated ratio transformed to terminal scale. Starting at a=2, either the exact interval (S_a/D_a, V/D+2) contains a short integer range to test at once, or test the current fixed a and raise its floor. The interval width tends to 2, so this dispatch rule terminates without a height cutoff.

For a dispatched (p,q,s,r) and b=1, direct rearrangement gives
```
(V−Dr)s^a = S(r+1)−(s−1).
```
The right side is positive, so the unique quotient must be an exact power at least the dispatch floor. For a,b≥2 set G=V−D(r−1), K=S+(s−1)(r−1), x=s^a and y=r^b. Expanding both divisor sums yields
```
Gxy = Ss x + Sr y − K.
```
It also yields 0<G<2Sr/s²: divide by xy, and bound the two positive terms separately, using a,b≥2 and r>s. Positivity holds because Sr^{b+1} alone exceeds K. At least one of Gx<2Sr and Gy<2Ss must hold, since K>0. Hence enumerate powers on the corresponding bounded side and solve the other linearly. If a linear equation vanishes on both sides, the terminal relation for that fixed cofactor forces F=1 and terminal prime 385 times the cofactor, composite. This handles arbitrary heights without a finite exponent ceiling.

Both C++ searches use the same rigorous saturation cutoffs p<1600,q<200001, checked by exact cross-multiplication against 385/384−1/(384T) and T≥p q³. For fixed first two heights1, the extra coarse pair test uses the saturated index upper bound (1+1/p)(1+1/q)(q/(q−1))² and T≥p q³. The exact prime sieve extends through the maximum derived s endpoint, not a user-supplied cap.

The [GMP exact replay](thing2-20261208T162700Z-core1155-rank-four-first-two-squarefree-replay.cpp) checks 40565 first pairs, 120050469 prime s values, 120413708 candidate tests, 1964 crossing cells and 99848 fixed-height dispatches; 644215 candidates reach the positive repeated/repeated envelope test, and **no solution**. The native 128-bit intermediate bounds are within range: S<1.23·10^11 and s≤543756290, so V s²<2.0·10^37<2^128−1; high powers or linear solutions use arbitrary precision. Build with `g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp`.

The remaining rank-four case has at least one of the two least prime bases to exponent ≥2. No excluded branch above depended on testing only squarefree N, and no odd weird witness is asserted.
