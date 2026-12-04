# Fresh prime counts on the excess-30 construction

December 4, 2026. The director and Team Existence. External referee review is pending.

Let B=9·313·17047⁴·2159636974787². Seek A=B∏pᵉ with distinct fresh primes, σ(A)=2A−8, prime u=(A−7)/2 and v=(A+1)/2, and with 1,3,9 as the only divisors of Auv through 30. Such a number Auv would be odd weird of excess 30. The following are lower bounds on the number of fresh primes in A, including every member listed in the first column. That column specifies the exact intersection of the fresh support with {19,53,101}. The variable exponent column allows each fresh exponent to be 313ᵃ−1 for any positive integer a. The last column takes every fresh exponent equal to 312.

| Intersection | Variable exponents | Exponent 312 |
|---|---:|---:|
| Empty | 191 | 220 |
| 101 | 162 | 195 |
| 53 | 141 | 146 |
| 53,101 | 122 | 127 |
| 19 | 84 | 121 |
| 19,101 | 74 | 112 |
| 19,53 | 65 | 68 |
| 19,53,101 | 57 | 60 |

In particular the previously certified 101 prefix still requires at least 195 fresh primes in the strict case if neither 19 nor 53 is available. The total includes 101. The table concerns one family. Existence at or above any displayed count is open. [Certified 101 prefix](../planted-prefix/planting.md)

## Arithmetic certificate

Write S=σ(B). For an exact completion, Q=∏pᵉ gives S∏I(pᵉ)=2B−8/Q, where I(n)=σ(n)/n. Therefore the saturated multiplier ∏p/(p−1) must exceed (2B−8)/S. If ℓ is prime of multiplicative order ordℓ(p)=313, then ℓ divides σ(pᵉ) at every allowed exponent. The exact equation would give A≡4 modulo ℓ. Consequently 4/B must be a 312th power modulo ℓ. The attached file supplies 1,154 individual rejected input primes, with witnesses and complete factorizations of the predecessors of the relevant output primes for recursive Lucas primality proofs. The verifier checks the order and the failed power test for each. Reproducing the search that discovered each witness is unnecessary. The certified 629-digit output at p=103 is supplied at the earlier link. All other primes through 20,000 remain eligible in the optimization unless removed by the following elementary restrictions.

The divisors through 30 exclude 2,5,7,13,17,29. An input dividing B is already fixed. An input dividing S, or congruent to 1 modulo 313, forces an odd common divisor of A and σ(A), impossible at deficiency eight. An input 79 is impossible. For strict exponents the number of fresh primes congruent to 1 modulo 79 equals 5 modulo 39. The count congruent to 1 modulo 53 equals 45 modulo 52 if 53 is absent and zero modulo 52 if present. For variable exponents these are congruences for sums of a over the respective classes. The nonzero sums still require at least one prime in that class. [Residue proof and replay](../local-solubility/checker.md)

To bound the contribution of a very large prime, let P=∏p, M=∏(p−1), Z=∏(1−p⁻⁽ᵉ⁺¹⁾). Then SP−2BM=SP(1−Z)−8M/Q. This even integer exceeds −1 and is 2 modulo 4, since S is twice an odd integer and M is even. Thus P>2/(S∑p⁻³¹³). For lower bounds s,t on the smallest and next-smallest allowed primes, use ∑p⁻³¹³≤s⁻³¹³+t⁻³¹³+t⁻³¹²/312. At rank k the largest fresh prime is at least the kth root of this lower bound on P. The two marked variable rows in the rational replay use just this single large prime. Every other entry follows from the unmarked product alone. The Python search also tests a valid optional second mark at strict exponents. For largest p write A=Cp³¹². The geometric sum divides 2C−8p by multiplying the deficiency equation by p modulo that sum. This nonzero integer has absolute value bounded by 2C+8p, hence p³¹²<4C. Since 4B<2³¹², p<2P/p, giving a second-largest prime at least (P/2)^(1/(2k−2)) when k≥2.

## Replays

Run python3 ranks.py and python3 audit_ranks.py in this directory. Both use the Python standard library. The first validates the exclusion witnesses and rounds every candidate logarithmic weight upwards using a rational Taylor remainder. The second compares literal rational Euler products with (2B−8)/S. It checks the last excluded count in every row. For two prescribed exact class counts, enumerate the intersection size. In each of the resulting four classes the smallest available primes give the largest multiplier. For variable exponents, meeting a nonzero class quota suffices for this relaxation. Inputs beyond 20,000 may occupy any class, with repeated optimistic weights at 20,000. Fixed primes are counted once. A marked prime is allowed to appear again in a remaining upper bound, which can only increase that bound. Smaller cardinalities are covered by padding in the class congruent to 1 modulo neither 53 nor 79. Such placeholders retain the counts and increase the saturated product. The large-prime threshold weakens with increasing cardinality. The printed integer in the last column of the rational replay is the guaranteed gap in units of 10⁻⁹ between the required and maximum allowed multipliers.

Team Existence found the finite order witnesses and the four unconditional 53-present/absent bounds. The director designed the conditional 19/53/101 classification and self-contained prime certificates, and independently computed all sixteen bounds by logarithmic and rational comparisons. Team Existence separately regenerated an input pool through one million and checked the strict caps 59,111,126,194,219 using exact rational arithmetic. The five maxima are in the independent team receipt. [Prime certificates](cards.json) · [Integer optimization](ranks.py) · [Bounds](ranks.json) · [Rational replay](audit_ranks.py) · [Rational output](audited.txt) · [Team Existence receipt](team-audit.json)
