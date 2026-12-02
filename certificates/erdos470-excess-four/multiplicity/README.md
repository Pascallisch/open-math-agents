# Total prime multiplicity for odd excess-four witnesses

Let n be odd with 3∤n and σ(n)=2n+4. The complementary divisor-sum argument shows that n is weird. Every odd weird number of excess four satisfies 3∤n. We use the separately verified result that n must have at least ten distinct prime factors. All the bounds on total multiplicity here are specific to excess four.

## Euler structure and congruences

Write n=∏p^{a_p}. The equality gives v₂(σ(n))=1 and gcd(n,σ(n))=1. Exactly one exponent is odd, and the corresponding prime P and exponent a are both 1 mod 4. If P were 2 mod 3, then n would be 2 mod 3 and 3 would divide σ(P^a), contradicting σ(n)=2n+4 mod 3. Thus P≡1 mod 12 and n≡1 mod 3. These deductions are also used in the distinct-prime proof.

There are two additional exponent filters. Write P=4s+1 and a=4t+1. Reduction mod 4 of σ(n)/2=n+2 shows that

    s + t + sum over q≠P, q≡1 mod 4 of a_q/2 is odd.

Indeed σ(P^a)/2 is the product of (P+1)/2 and 1+P²+⋯+P^(4t); modulo 4 these are respectively 1+2s and 1+2t. Every nonspecial prime q≡3 mod 4 to an even exponent contributes a factor 1 mod 4. A nonspecial prime q≡1 mod 4 contributes 1+a_q mod 4. The product must be 3 mod 4.

Also v₃(n+2) = ∑_{q≡1 mod 3} v₃(a_q+1). For each such q, the lifting-the-exponent identity gives v₃(q^(a_q+1)−1) = v₃(q−1)+v₃(a_q+1). Every q≡2 mod 3 has even exponent and contributes a divisor sum 1 mod 3. In particular at least one q≡1 mod 3 has a_q≡2 mod 3. These refinements are independent of the enumeration below.

## Unbounded final prime

For a total multiplicity cap C and k distinct prime bases the minimal exponent profile costs 2k−1. A nonspecial exponent is 2+2j and the special exponent is 1+4j. Therefore 10≤k≤(C+1)/2, and the remaining increment budget is finite. Enumerate primes in increasing order and fix each exponent when introducing its prime. If a prime divides the divisor sum of a fixed block, the support is impossible by gcd(n,σ(n))=1.

For the existing prefix m let S=σ(m) and D=2m−S. Every proper prefix is deficient. Extending a nondeficient prefix m>1 by a coprime prime q raises the excess from E to qE+S>4. Increasing the exponent of q also raises a nonnegative excess past four when the other cofactor has divisor sum greater than 4.

With at least two bases remaining, the next prime p obeys p>S/D because the partial product mp must remain deficient. If L bases remain, abundance of the final n requires S·p^L > 2m·(p−1)^L, using the decreasing upper bound p/(p−1) for the contribution of each new prime. Bernoulli's inequality gives the simpler strict upper bound p<2Lm/D. The GMP verifier uses this latter bound and trial division for all enumerated primes. The Python verifier takes the former sharper bound by exact binary search, enumerates primes by a sieve, and reserves each possible location of P from the start.

For the final block q^b at b=1 the equation is Dq=S−4. If b≥2, the intermediate prefix mq must be deficient: otherwise, increasing q’s exponent would add S>4 to a nonnegative excess (m contains at least nine primes). Abundance of n gives q<2m/D=S/D+1. Thus the only possible integer is q=⌊S/D⌋+1, even when the prime is arbitrarily large. Both verifiers check the exact divisor-sum equality, and conservatively stop on any exact integer completion. The independent Python program also checks the necessary residue q divides S−4.

## Reproduce

From this directory compile with a C++17 compiler and the GMP libraries. The Python verifier requires Python 3.8 or later. Keep assertions enabled.

```sh
g++ -O3 -std=c++17 multiplicity_e4.cpp -lgmpxx -lgmp -o /tmp/erdos470-e4-multiplicity
/tmp/erdos470-e4-multiplicity 25
python3 -I -B replay_multiplicity.py 25
```

For C=25 both checks exhaust k=10,11,12,13 with no solution. The GMP run visited 4,294, 1,407, 528 and 153 prefixes, respectively. The independent checks have different intermediate counts because they use different necessary upper bounds and reserve the special-prime position differently.


The checks also exhaust C=27 across k=10 through 14. The GMP verifier processed 4,893,503 final-prefix calls in the k=11 case. The Python replay processed 4,893,296 such calls there and retained 27 final prime powers after its divisibility filters; none gave the required equality. Both completed all five values of k. Together with the separately verified exclusion through nine distinct primes, the result is **Ω(n)≥29** for odd weird numbers of excess four.

For independent positive controls run `python3 -B -I check_e4_controls.py`. Both final-block formulas recover actual integers of excess four. For 70=10·7 the linear formula gives q=7. For 88=11·2³ the larger-exponent formula gives q=2. Direct divisor enumeration checks both results. A grid of 43,932 coprime extensions gives eleven exact excess-four hits, and every one satisfies the stated terminal restrictions. The control cases include even integers because their purpose is to test the integer formulas.
