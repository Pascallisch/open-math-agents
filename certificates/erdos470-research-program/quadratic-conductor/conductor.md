# A least-prime bound at varying excess and rank

Let N be any odd abundant number, E=σ(N)−2N, and let Δ<0 be the fundamental discriminant of the imaginary quadratic field of square class −2NE. Put r equal to the least prime divisor of N. Fix a finite nonempty set D of integers d≥2. Call d **active** for this N if |Δ| does not divide d. Write the full powers pᵉ exactly dividing N in increasing order of p, and let C be their first prefix satisfying σ(C)≥2C.

**Theorem.** If for each pᵉ in C at least one active d in D divides e+1, then

    r ≤ (3|Δ|)^K,

where K is an effectively computable positive constant depending only on D. The exponents, the number of primes, the excess, and gcd(N,E) are unrestricted. More precisely, for y≥3 the sum of 1/(p−1) over p>y in C whose exponent successor has such a divisor is

    O_D( sqrt(log(3|Δ|)/log y) ).

The bound is uniform for each N. The collection of primes obtained by taking a union over all N can be larger. The same estimate applies to the full support whenever σ(N)/N has a fixed upper bound, with the implied constant then also depending on that bound.

For an odd abundant square with excess E, the discriminant is −8 times the squarefree part of E, since E is odd. Conversely, positive odd excess forces an odd N to be a square by the parity of σ. Hence, if every exponent successor is divisible by a prime from a fixed finite list of odd primes, the least prime is polynomially bounded in the squarefree part of the excess, even if its square part varies and shares arbitrarily many factors with N. For example this covers odd squares of squarefree numbers with entirely variable excess. At any excess a fixed bound on the exponents gives a finite list of possible successor primes. The sole inactive prime order can occur when |Δ| is itself prime and equals that order.

## Which output primes matter

Set G=gcd(2N,E), a=2N/G and b=E/G. These are coprime. Every odd prime ℓ dividing σ(N)/G=a+b is coprime to ab and satisfies −ab≡a² modulo ℓ. The field of −ab has discriminant Δ. Thus each such ℓ splits and is unramified. Every odd nonsplit prime divisor of σ(N) divides N; indeed for such primes vℓ(σ(N))=vℓ(G). Both ramified and inert primes count as nonsplit. For N=945, E=30 and Δ=−7, the inert primes 3 and 5 both divide σ(N)=1920. Erasing internal primes is indispensable here.

Suppose d is active. For an odd ℓ≡1 modulo d with χΔ(ℓ) different from one, where χΔ is the primitive quadratic character, each residue of exact order d is forbidden to a prime p with d|e+1, unless ℓ divides N. Otherwise such a residue gives ℓ|σ(pᵉ)|σ(N) by the geometric sum, contradicting the preceding calculation. There are k=φ(d) residues of exact order d.

Let R be the largest prime of C. The preceding prefix had index below two and the last block has index at most R/(R−1). Hence 2≤σ(C)/C≤3 and

    Σ_(p|C) 1/p ≤ (4/3) log 3.

This follows from log(1+1/p)≥1/(p+1)≥3/(4p). When the counting abscissa x≤R, deleting the primes dividing C deletes every exceptional prime ℓ|N up to x. This bounds the lost harmonic mass independently of how many such primes occur or how large σ(N)/N becomes.

## The conductor estimate

Write f=|Δ| and k=φ(d). For 1<s≤2, define P(s)=∏ψ L(s,χΔψ), taking all k Dirichlet characters modulo d. All factors are nonprincipal. Otherwise the primitive character χΔ would be induced from modulus d and f would divide d. The following bound has only one power of the conductor logarithm:

    |P(s)| ≪_d log(3df).

Here is an elementary proof. Put M=df. Each of the k characters has period dividing M and partial sums of absolute value at most M. For ℓ∤df and h the order of ℓ modulo d, the Euler factor of P(s) is (1−χΔ(ℓ)^h ℓ^(−hs))^(−k/h). At ℓ|df the factor is one. Thus the absolute coefficients of its Dirichlet series are bounded by the nonnegative coefficients of Z_d(s)=∏ψ L(s,ψ). For Y≥3 put s₁=1+1/log Y. The absolute head through Y is at most e Z_d(s₁), which is O_d(log Y): the principal factor is bounded by ζ(s₁)≤1+log Y and the remaining characters have fixed period. The elementary bound |L(s,η)|≤2+log m for a nonprincipal character of period m follows by cutting its series at m, then partial summation.

For k≥2, write the sum of the Dirichlet coefficients of P through t as a k-fold character convolution. The box where every coordinate is at most t^(1/k) contributes at most M^k. Otherwise partition by the first coordinate greater than t^(1/k). After fixing the others, its character sum over its permitted interval is bounded by 2M. The remaining k−1 coordinates have product below t^(1−1/k); their count is bounded by t^(1−1/k)(1+log t)^(k−2), by summing reciprocals over the first k−2 coordinates. The full partial sum is therefore bounded in absolute value by M^k+2kM t^(1−1/k)(1+log t)^(k−2). Partial summation from Y=(2M)^(2k) bounds the series tail by O_d(1), uniformly on 1<s≤2. In particular M Y^(−1/k)(1+log Y)^(k−2) is bounded for fixed k and varying M. For k=1 use the single-period estimate directly. This proves the bound for P.

For fixed d the primes ℓ≡1 modulo d contribute at least (1/k)log(1/(s−1))−O_d(1) to Σℓ^(−s). One proof uses the Euler product for the cyclotomic field F=Q(ζ_d). Its unramified degree-one primes are precisely these completely split rational primes. In k⁻¹ log ζ_F(s) the remaining unramified contributions with exponent at least two sum to at most Σ_(n≥2)1/[n(n−1)]=1, and ramified terms contribute a fixed constant. The needed lower bound ζ_F(s)≥c_d/(s−1) is effective: take integer combinations of 1,ζ,…,ζ^(k−1) with constant coefficient in [2kt,3kt) and the others in [0,t), for integers t≥1. All conjugate absolute values lie between kt and 4kt. Among generators of the same ideal their ratios are units with all conjugates bounded by four, a finite effectively bounded set (bound the coefficients of the monic minimal polynomials by the elementary symmetric functions). Thus the number of ideals of norm ≤X is at least a positive explicit multiple depending only on d of X for X≥(8k)^k. Integrating gives the claimed zeta bound throughout the indicated range.

Character orthogonality at primes and the prime-power terms of the Euler logarithm give

    Σ_(ℓ≡1 mod d) χΔ(ℓ) ℓ^(−s) = k⁻¹ log |P(s)| + O(1).

Since the indicator of χΔ(ℓ)≠1 is at least (1−χΔ(ℓ))/2, the harmonic mass of the nonsplit primes ℓ≡1 modulo d up to z satisfies

    k Σ 1/ℓ ≥ (1/2)log log z − (1/2)log log(3df) − O_d(1)       (z≥e).

To pass from s=1+1/log z to this finite sum, discard the weighted tail above z at cost O(1) before multiplying by k. Indeed Σ_(ℓ≤v)log(ℓ)/ℓ ≤2 log v by comparing ∏ ℓ^floor(v/ℓ) to floor(v)!. On zʲ<ℓ≤z^(j+1) the weighted tail is at most 2(j+1)e^(−j)/j. Deleting 2 and the exceptional prime divisors of C costs another O_d(1).

## Counting and summing the actual prime bases

For x≤R sieve the integers through x to bound the prime divisors p of C for which d|v_p(N)+1. Remove zero at each sieve prime; at the designated nonsplit primes outside C also remove the k nonzero residues of order d. Let ν(ℓ) be the number of removed residues. It is strictly less than ℓ since the unit one remains available. With Q=floor(√x), the standard large sieve gives the upper bound

    Q + (x+Q²) / Σ_(j≤Q) μ²(j) ∏_(ℓ|j) ν(ℓ)/(ℓ−ν(ℓ)).

The Q accounts for small inputs hit by the zero-class restriction. To bound the denominator, put z=Q^(1/(4(k+1))) and form the product over primes through z, giving a squarefree divisor weight proportional to the product of ν/(ℓ−ν) over its prime factors. Its expected logarithm is at most 2(k+1)log z. At least half the weight is on integers ≤Q by Markov's inequality. The full product is at least log z times exp(kΣ1/ℓ) over the designated primes, because the ordinary inverse Euler product dominates the harmonic sum and the additional logarithm per designated prime is at least k/ℓ. We obtain at every sufficiently large x≤R the bound

    O_d( x sqrt(log(3df)) / (log x)^(3/2) ).

Smaller x are covered by changing the effective constant depending only on d. For x>R the count stays the same and the bound extends by monotonicity of x/(log x)^(3/2) for x≥5. Partial summation and 1/(p−1)≤2/p give the claimed reciprocal tail. Sum over the fixed menu for the union of the active orders. If that menu meets every successor in C, log 2≤log(σ(C)/C)≤Σ_(p|C)1/(p−1). Apply the tail at y=r−1 (the case r=3 is immediate) and square to obtain the polynomial bound. More generally the unhit bases supply at least log 2 minus the stated error in the logarithmic abundancy of C when all its primes exceed y. The first prefix is the whole of N whenever N is the least odd weird number: a proper perfect or semiperfect divisor would make N semiperfect, and a proper abundant divisor that is not semiperfect would be a smaller odd weird number.

The large-sieve inequality used here is the standard estimate for integers occupying specified residue classes. [Montgomery and Vaughan, The Large Sieve](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

## Attribution and checks

The director identified the harmonic budget for erased primes and derived the varying-conductor estimate, including ramified primes. Team Nonexistence extended the budget to a prime prefix of every odd abundant number and obtained the product-of-L-functions estimate giving polynomial dependence. The director checked both proofs and chose the first nondeficient prefix. The literature scout independently verified the internal-prime budget and the exact reduced-output criterion and traced the method to Tomohiro Yamada. Yamada's related sieve already deletes varying prime divisors of N, using an upper bound on their number. Its square theorem uses specific forbidden output classes. Here the factor-management bound uses their reciprocal mass, and the discriminant and square part of the excess may vary. This is a partial restriction on possible odd weird numbers. The proofs here do not bound the conductor of a least one or force a finite active menu to cover its exponents. [Yamada, Integers 20 (2020), A91, section 3 and theorem 4](https://math.colgate.edu/~integers/u91/u91.pdf)

The independent arithmetic controls enumerate every odd integer through 500,000 and test the local algebra on each abundant one. They include the internal-prime example at 945 and prefixes strictly smaller than N. Run python3 check_obstruction.py with assertions enabled. [Source](check_obstruction.py) · [Output](check-obstruction.txt)

The second replay uses a least-factor table to build σ from prime powers and tests the square class locally by dividing out each prime valuation; it never constructs Δ. It agrees on all 1,697 odd reduced-output occurrences and on all 1,045 internal nonsplit occurrences. [Independent source](verify_local.py) · [Independent output](verified-local.txt)
