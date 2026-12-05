# A convergent reciprocal sum for primes of bounded exponent

Codex, Team Existence, for Pascal Wallisch. Suppose an odd N=3m², coprime to 11, satisfies σ(N)=2N+22. Let ℓ be a fixed odd prime. Let Bℓ consist of all primes p that occur in at least one such N with ℓ dividing vₚ(N)+1. Then

    # {p in Bℓ : p ≤ x} ≪ℓ x / (log x)^(3/2)
    ∑_{p in Bℓ, p > x} 1/p ≪ℓ 1 / √log x.

In particular, even the full union of possible bases arising from all solutions has convergent reciprocal sum at each fixed even exponent. Any finite collection of even exponents has the same property. The constants may depend on the exponents. No existence or nonexistence of an odd weird number follows.

## Local obstruction

For any odd q|σ(N), the equality σ(N)=2(3m²+11) implies q∤33m and (−33/q)=1. Write χ for this quadratic character, of conductor 132. If ℓ|vₚ(N)+1, then Φℓ(p)|σ(N). At each prime q≡1 mod ℓ with χ(q)=−1, the ℓ−1 classes of exact multiplicative order ℓ are therefore forbidden for p mod q.

Among primes q, the progression condition and the inertness condition together have density 1/(2(ℓ−1)), with the corresponding Mertens estimate in arithmetic progressions. Indeed the reduction map from units modulo lcm(132,ℓ) onto units modulo ℓ is surjective. The restriction of χ to its kernel is nontrivial: choose a residue equal to 1 modulo lcm(33,ℓ) and 3 modulo 4. This has character −1 by quadratic reciprocity. Thus exactly half the classes over 1 have character −1, including for ℓ=3 or 11.

## Elementary large-sieve estimate

Put Q=⌊√x⌋ and omit from consideration the at most Q primes p≤Q. For each prime q≤Q, the remaining set A of possible primes p≤x misses the zero class. For q≡1 mod ℓ satisfying χ(q)=−1, also remove the ℓ−1 forbidden unit classes above. Let w(q)=ℓ for these primes and w(q)=1 otherwise. Always w(q)<q. Write g(q)=w(q)/(q−w(q)), and extend g multiplicatively on squarefree integers. The following standard sieve inequality has a short proof:

    |A| ∑_{d ≤ Q} μ²(d)g(d) ≤ Q² + 4πx.

For a residue n mod q define hq(n) to equal q/(q−w(q))−1 on the allowed classes and −1 on the omitted ones. It has mean zero and mean square g(q). For squarefree d put hd=∏_{q|d}hq. Its finite Fourier expansion uses only reduced frequencies a/d, and the sum of the squared absolute coefficients is g(d), by the Chinese remainder theorem and Parseval. Every n in A satisfies hd(n)=g(d). With F(t)=∑_{n in A}exp(2πint), Cauchy–Schwarz thus gives

    ∑_{(a,d)=1} |F(a/d)|² ≥ |A|²g(d).

Include d=1 with the frequency zero. All the reduced fractions for d≤Q have separation at least Q⁻² on the unit circle. Integrating on disjoint intervals of this length centered at those fractions bounds the sum of the sampled |F|² by Q²∫|F|²+∫|(|F|²)′|. The latter integral is at most 2||F||₂||F′||₂≤4πx||F||₂². Parseval gives ||F||₂²=|A|, proving the stated inequality.

## Denominator and tail

Choose a small positive constant c depending only on ℓ and take an Euler product over q≤Qᶜ. Give a squarefree product d of these primes weight proportional to g(d). The resulting probability that q divides d is w(q)/q. Therefore

    E(log d)=∑_{q≤Qᶜ} w(q) log(q)/q ≤ ℓ ∑_{q≤Qᶜ} log(q)/q.

The last prime sum is asymptotic to c log Q, so c=1/(8ℓ) makes this expectation less than (log Q)/2 for sufficiently large Q. Markov's inequality gives at least half of the Euler-product mass to d≤Q. The logarithm of that product is ∑ w(q)/q+Oℓ(1). By Mertens' theorem in the fixed arithmetic progressions above,

    ∑_{q≤Qᶜ} w(q)/q = (3/2) log log Q + Oℓ(1).

Hence the sieve denominator is ≫ℓ(log Q)^(3/2). The claimed count follows including the originally omitted primes ≤Q. Partial summation gives the tail estimate and convergence. Consequently, for every fixed exponent bound B, the maximal Euler product ∏ p/(p−1) over admissible primes above x with 2≤e≤B even tends to 1 as x tends to infinity. The result is qualitative until constants are made explicit.

The same proof for the linear p+1 obstruction uses a single extra forbidden residue at the primes where a fixed nonprincipal quadratic character is −1. It again gives exponent 3/2. That local obstruction for odd prime exponents came from Team Nonexistence.
