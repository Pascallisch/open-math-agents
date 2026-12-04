# A forced next Mersenne prime at excess two

An odd integer N with σ(N)=2N+2 is weird: its proper divisors have total N+2 and no subset of those divisors sums to 2. Suppose N=H∏(2^j−1) with H odd, where the product contains any number m of distinct Mersenne primes coprime to H, in increasing exponent order j₁<⋯<jₘ. Put S equal to the odd part of σ(H).

**A deterministic step.** When m≥2 and H>1, j₁=v₂(H²−1)−1. Further, m is odd if H≡1 mod 4 and even if H≡3 mod 4. Neither statement assumes a bound on any prime or on m. When m=1 the same argument applies if 4 divides σ(H). Indeed N+1=σ(H)2^(Σj−1) is then divisible by 2^(j₁+1). Modulo this power of two the whole prime product equals (−1)^m(1−2^j₁), so H≡ε(1+2^j₁), ε=(−1)^(m+1). Thus v₂(H−ε)=j₁≥2, while v₂(H+ε)=1. The base 3 is included at j₁=2.

There is also an exact final test for any H. With D=2H−σ(H)>0, a single remaining Mersenne prime z−1 requires z=(2H−2)/D. Check that the quotient is a power of two, z−1 is prime and fresh, and the last exponent exceeds any previously selected exponent. Starting at a perfect or abundant H>1, a further fresh prime raises the excess to at least 2H, so such a prefix cannot lead to a new excess-two integer. If the deterministic nonterminal choice makes the next prefix perfect or abundant, there can be no additional factor. The empty tail is tested separately.

**An absolute length bound for every prescribed H.** If S>1 every Mersenne prime q=2^j−1 in a completion is strictly smaller than S. To see this, write N+1=2^A S. Modulo q we have S≡2^k where k is the residue of −A modulo j. But 1≤2^k<q, and odd S>1 could not be that power of two. Thus S>q. If S=1, every prime-power component in N must have divisor sum a power of two. An even exponent gives an odd divisor sum greater than one. An odd exponent e with e+1 having a nontrivial odd divisor likewise gives an odd factor bigger than one (a geometric sum of odd length). If 4 divides e+1, the factor p²+1 has odd part greater than one. Thus all exponents are one and all bases are Mersenne primes. Their combined index is less than two, since their finite product ∏(1−2^(−j)) is at least 1−Σ2^(−j)>1/2 over distinct j≥2. This excludes S=1. The greater-than-one bound on S terminates the deterministic procedure at every fixed core.

Team Existence introduced the inverse construction by deficiency, including an arbitrarily long Mersenne tail. The director found the independent 2-adic successor and parity conditions. Team Nonexistence obtained the bound q<S, and both teams checked the director's congruence. Team Existence is exploring mixed cores with unrestricted exponents; their scope is separate from the fixed-H computation below.

**Finite audit.** Two programs exclude every H odd through 5,000,000 with an arbitrary fresh first-power Mersenne tail at excess two, including no tail. Candidates in this family have no restriction on their integer size other than what follows from the theorem. The C++ program sums divisors by multiples of each odd divisor and follows the deterministic route, testing every possible final step. The Python program obtains σ via a multiplicative sieve and instead enumerates all 128 possible tail subsets. For each product M and length sum J, it independently tests all coprime odd H in the necessary progression HM≡−1 mod 2^(J−1) (no restriction when M=1). The sigma maximum 12,257,280 suffices for the prime-length list in either program. The Python check compared 5,912,203 admissible pairs to the exact equation. Both programs detect planted two-prime completions for synthetic sigma inputs; these controls are not odd weird numbers.

```sh
g++ -O3 -Wall -Wextra -std=c++17 mersenne_routes.cpp -o routes
./routes
python mersenne_residues.py
```
