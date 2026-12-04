# Two independent lower bounds at excess two

Suppose N=qᵉh is odd, qᵉ is an exact prime power at least h, e≥2 and σ(N)=2N+2. Then **q>100,000,000 and h>10¹⁶**. Also h is a square with at least three distinct prime factors. These restrictions leave open the possibility of a larger exact prime power and the case where every exact prime power is smaller than its cofactor. The cofactor calculation below also applies at every excess and exponent in which the stated multiplier is one.

## The cofactor equation

Let Q=qᵉ, F=1+q+⋯+qᵉ, and E=σ(N)−2N. The positive-integer multiplier K=(2h+Eq)/F satisfies σ(h)=KQ−E(q−1). Eliminating E using qQ=(q−1)F+1 gives

    qσ(h)=2(q−1)h+K.

At K=1 this makes σ(h) odd, hence h=y² for odd y. It also gives the following exact conditions independently of E and e.

    d = 2h−σ(h)>0,    d | 2h−1,    q = (2h−1)/d.

In particular gcd(h,σ(h))=1. For each odd prime ℓ dividing σ(h), the residue −2(q−1) is a nonzero square modulo ℓ, by reducing 2(q−1)y²≡−1. Conversely, an odd prime q obtained from the displayed quotient is coprime to h. For every e≥1, the actual excess of qᵉh is (F−2h)/q, by substitution. If searching for a weird member it suffices to check the first e with F≥2h. An odd perfect integer there, or an abundant one expressible as a sum of distinct proper divisors, supplies such a representation for every larger exponent by scaling its divisors. If the first is weird the construction already succeeds.

At E=2 and h≤Q we have 2(F−Q)>2q for **every** e≥2. Thus K<2 and K=1. Since E is even, σ(N) is even, and since h is an odd square this requires e odd. The earlier elliptic argument excludes e=3 for every q. For the cofactor's number of primes, 2y²≡1 modulo q yields q≡1 or 7 modulo 8, so q≥7. From the cofactor equation we need σ(h)/h>12/7. With at most two distinct prime factors this is impossible unless the primes are 3,5 or 3,7: the other upper bounds are at most 35/24 without 3 and 33/20 with 3. For 3,7 the prime q is different from 7, hence at least 17, and σ(h)/h<7/4<32/17. For 3,5 the upper bound 15/8<32/17 forces q=7, but h has both exponents at least two. Its index is then at least 403/225, greater than 12/7+1/(7h) for h≥225. This excludes every cofactor with at most two distinct primes.

## Scanning all cofactors up to a square-root bound

Two implementations tested the necessary quotient on every odd y≤100,000,000. One segmented the odd integers, factored them and multiplied the divisor sums of the prime powers in y². The other used the integer convolution

    σ(y²) = ∑_{d|y} d ψ(d),   ψ(d)=d ∏_{p|d}(1+1/p).

Here ψ is the Dedekind psi function. The identity follows by multiplicativity and σ(p^(2a))−σ(p^(2a−2))=p^(2a−1)(p+1) for each a≥1. The second calculation sieves ψ and adds the indicated contributions to all odd multiples. It uses neither prime factorization of each y nor the first program's segment logic. The upper limit implies at most seven distinct odd primes divide y. The divisor sum is less than 10¹⁶(3/2)⁷ and fits in both implementations' unsigned 64-bit arithmetic.

Both methods counted 50,000,000 odd roots and 49,203,397 deficient squares. Their aggregate divisor-sum residue is 208,296,763 modulo 1,000,000,007. There were **zero integral quotients greater than one**, even with composite quotients allowed. The y=15 and y=591 controls check σ(225)=403 and σ(591²)=507,091. This proves h>10¹⁶ whenever K=1, for every exponent, every positive excess and every possible number of cofactor primes.

```sh
c++ -O3 -std=c++17 segmented.cpp -o segment
c++ -O3 -std=c++17 convolution.cpp -o convolve
./segment 100000000 > segmented-result.txt
./convolve 100000000 > convolution-result.txt
cmp segmented-result.txt convolution-result.txt
cmp segmented-result.txt through-1e8.txt
```

## Scanning primes with all odd exponents at once

At E=2 the square equation reads 2y²=F−2q. The congruence modulo q requires q≡1,7 modulo 8. If 2(q−1) is a square s², multiplication by q−1 gives

    (q^((e+1)/2)−sy)(q^((e+1)/2)+sy)=1+2q(q−1).

For odd e≥5, the two factors are positive integers. The larger exceeds q³ and q³>1+2q(q−1) for q≥3. This excludes all those primes.

For the rest, Team Existence used the possible residues of twice a square to screen Sₑ(q)−2q simultaneously for every odd e modulo 5,040. The recurrence S₀=1, Sₑ₊₁=qSₑ+1 is periodic from the start at the chosen moduli. When q≡1 modulo a prime modulus r, its period is r and the first stage uses it only if r divides 5,040. When q≠0,1 it is enough that r−1 divide 5,040. If q≡0 the sum is always 1. At modulus 16 only odd y are allowed; the period divides 16 for odd q.

Out of 5,761,454 odd primes through 100,000,000 inclusive, the elementary character filter removed 2,881,078, the square-coefficient factorization removed 319, and the first modular calculation removed 2,879,842. Its two independent implementations returned the same 215 remaining prime bases. The second stage split surviving exponent classes into finer periodic classes and supplied 260 explicit prime-modulus obstructions, with largest modulus 1,201. A verifier using geometric summation by doubling checked that each obstruction is periodic and removes its entire class. It also checked complete coverage of every initially surviving class. The director rebuilt and ran the C++ calculation, compared all 215 primes with the Python record, and replayed all 260 certificates. The E=2794, q=7, e=5, y=5 control satisfies the actual square equation before the complementary divisor sum is imposed. Thus no E=2 candidate has e odd, e≥5 and q≤100,000,000. Combining this with the cube and parity arguments gives the claimed base bound.

```sh
c++ -std=c++17 -O3 audit_dominant_cycles.cpp -o periods
./periods 100000000 > initial-replay.txt
cmp initial-replay.txt audit-dominant-100000000-5040.txt
python -B dominant_whole_exponents.py 100000000 5040
python -B refined_dominant_periods.py 100000000 10000 1
python -BI audit_refined_dominant.py 100000000
```

The multiplier identity and both cofactor-first computations were checked by the director, building on Team Nonexistence’s divisor-sum reduction. Team Existence proved the whole-exponent prime sieve and supplied both first-stage implementations and the second-stage certificates. The earlier elliptic E=2 result and the descent to a square cofactor are credited to Team Nonexistence. An external referee report is pending. The two lower bounds apply to this exact dominant-power family. [Preceding positive-excess identities and cubic proof](../dominant-powers/README.md)
