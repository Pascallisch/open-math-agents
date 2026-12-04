# Cofactors of a cluster of odd prime powers at excess divisible by four

Let N be odd, E=σ(N)−2N a positive multiple of four, and select any r≥1 distinct prime divisors p_i=u+d_i of N. Here 0=d₁<⋯<d_r=W are even. Write e_i=v_(p_i)(N), K=Σe_i and A=N/∏p_i^e_i. The number and powers of the remaining prime divisors of A are unrestricted.

**Explicit bound.** If u≥4E(W+2)^[K(2K−1)], then

    A > u^K / [4(W+1)^(K²−Σe_i²)].

**Uniform bound.** Fix the offsets and an integer L≥2. There are effective positive constants c,C depending only on the offsets and L such that, for all choices of exponents and every positive multiple E of four,

    u ≥ C E    implies    A > c u^min(K,L).

The result constrains a group of primes at any rank. No quadratic-character or multiplicative-order condition on their differences is required. It leaves open all candidates with a sufficiently large remaining cofactor.

## The integer obstruction

Write S_e(z)=1+z+⋯+z^e. Put f(x)=∏(x+d_i)^e_i and g(x)=∏S_(e_i)(x+d_i). Both are monic of degree K. Their absolute resultant is the positive odd integer

    M=∏_i |g(−d_i)|^e_i ≤ (W+1)^(K²−Σe_i²).

Indeed g(−d_i) is a product of odd integers because every difference d_j−d_i is even. None vanishes, and the same-base factor is S_(e_i)(0)=1. For every other factor |S_e(z)|≤(1+|z|)^e.

The Sylvester matrix gives integer polynomials B,H, each of degree <K, with fB−gH=M. Its shifted f,g columns have Euclidean norms bounded by their coefficient one-norms. These are at most (W+2)^K, since S_e(1+d_i)≤(2+d_i)^e. Hadamard's bound on the size-(2K−1) minors bounds every coefficient of B by T=(W+2)^[K(2K−1)]. Therefore |B(u)|<2T u^(K−1) for u≥2. At the stated size u, |E B(u)|<g(u)/2.

Since σ(A)g(u)=2Af(u)+E, the integer 2MA+E B(u) is divisible by g(u). Its residue modulo four is two: A and M are odd and 4 divides E. It cannot vanish. Its absolute value is at least g(u), so 2MA>g(u)/2>u^K/2. This proves the explicit bound. The odd resultant and this parity argument hold for arbitrary offsets and powers as specified above.

## Making the exponents uniform

Reorder the e_i nondecreasingly, keeping each exponent attached to its corresponding prime. Assume u≥2W+2 and u≥2^(r+1)E. For a cut after the first s exponents write S for their sum, t=r−s>0, b for the next exponent, H=A times the first s prime powers, and P for the product of the remaining t primes. If b≥S+t+L−1, saturate the remaining t factors. The positive integer

    J = σ(H)P − 2H∏_(remaining)(p−1)

is positive since every saturated factor increases the abundancy and N is abundant. The exact equality gives

    J = σ(H)P [1−∏_(remaining)(1−p^(−e−1))]
        + E∏_(remaining)(p−1)/∏_(remaining)p^e.

Since σ(H)/H≤σ(N)/N≤3, the first term is at most 3t·2^(S+t) A u^(S+t−b−1) ≤3t·2^(S+t) A/u^L. The second is at most 2^t E/u≤1/2, as b≥2. Thus A≥u^L/[6t·2^(S+t)].

Use the first cut satisfying this condition, allowing s=0. Before it, the running sum obeys S_(i+1)≤2S_i+r+L, starting at zero. Hence S≤K₀=(r+L)2^r. If there is no cut the same recurrence bounds K≤K₀. In that case apply the explicit bound. For example one may take

    C=max(2W+2,2^(r+1),4(W+2)^[K₀(2K₀−1)]),
    c=min(1/[12r·2^(K₀+r)],1/[4(W+1)^(K₀²)]).

The director derived the odd-resultant obstruction and the uniform multi-prime saturation argument from Team Nonexistence's two-input Bézout construction. These theorems concern the divisor-sum equation at the indicated excess; a complete solution of Erdős 470(i) is still open.


## Two further parity criteria

The second exact identity in a cancellation is Mσ(A)=−E H(u). Therefore v₂(σ(A))<v₂(E) suffices for the entire explicit bound, for every positive even E. In particular, an odd square cofactor A has odd σ(A). At excess two this applies to any cluster that contains all prime bases of N whose exponents are odd. The uniform saturation proof above applies to square A as well, since the fixed-pattern estimate is used on the original cluster and the saturation step uses only the exact divisor-sum equation. Team Nonexistence derived this extension during its independent review.

There is a second test for even E when every e_i is even. Reduce fB−gH=M modulo two, so f=x^K, M=1, and H is the canonical truncated inverse of g modulo x^K (the two signs agree in characteristic two). Therefore H(1) is the coefficient of x^(K−1) in 1/[(1+x)∏S_(e_i)(x)], since summing the first K coefficients is multiplication by 1/(1+x). If that coefficient is one, evaluating at x=1 gives B(1)=0 and hence 2MA+EB(u)≡2 modulo four. This rules out cancellation for arbitrary cofactor A and every even E on that exponent pattern. For three squared bases the coefficient equals one by expansion. Duplicating all exponents preserves the value because the new series equals (1+x) times the square of the old series. This yields arbitrarily large clusters of exactly 3·2^h squared primes. This criterion is Team Nonexistence’s.

At odd excess the whole odd integer is square. For even exponent patterns with the binary coefficient H(1)=0, B(1)=1, so 2MA+EB(u) is odd and cannot vanish. For a single even exponent e, the series 1/S_e(x)=(1+x)/(1+x^(e+1)) equals 1+x through degree e−1, giving H(1)=0. The duplication identity then shows that any 2^h inputs carrying the same even exponent have the explicit bound at every odd excess. The director and Team Nonexistence independently derived this complementary parity case.
