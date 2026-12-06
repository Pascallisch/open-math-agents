# Audit: polynomial deletion, repeated powers and a uniform square sieve

Scope: the three fixed R258 lattices, with their integral degree-seven H(c+25n), and the R260 squarefreeness assertion for every positive d. The elementary height argument works more generally. The analytic bound is conditional on those fixed polynomial facts and does not establish the existence of a qualifying core.

## Signed-excess height bound

Let N=M r^a, r odd prime, gcd(M,r)=1, d=2M−σ(M)>0, and E=σ(N)−2N. Put s=σ(r^{a−1}). Multiplicativity gives

    (2M−rd)s=d+E.

The right side cannot be zero: 2M=rd would imply r|M. Thus, for B=d+|E|, the nonzero integer coefficient has magnitude at least 1 and s≤B. Also

    2M≤rd+B≤(r+1)B≤2rB,
    r^a≤r s,       r^{a−1}≤s≤B.

For a≥2 these yield

    N≤B²r²≤B^{2a/(a−1)}≤B⁴.

The estimate is uniform in a. Oddness of r matters: the nonzero assertion need not hold for r=2.

In the R258 core E=−10, H(c+25n)≫n⁷. Hence any a≥2 deletion with d≤D has n≪(D+10)^{4/7}; in particular none occurs in [X,2X] when D=o(X^{7/4}). This also gives at most O(min(X,(D+10)^{4/7}+1)) parameter values from repeated-power deletions, stronger than the looser O(D loglog D) upper bound. It does not apply to singleton or composite deletions.

## Uniform singleton square-sieve bound

For a=1, completing the square gives the necessary equation

    y²=F_d(n)=8d H(c+25n)+(10−d)².

Fix K>0, take 1≤d≤X^K and 1≤n≤X. By the R260 critical-value calculation, F_d is squarefree of degree seven over Q for every positive d. Its leading coefficient and discriminant are nonzero integer polynomials in d of fixed degree, so their absolute values are ≤X^{O(K)}. Thus only O_K(1) primes ℓ in [√X,2√X] divide their product; discard these and 2. There remain ≫√X/log X sieve primes.

Uniformly in the retained primes, Weil's multiplicative/additive bounds give O(√ℓ) for each complete additive twist of (F_d(n)/ℓ). By CRT and interval completion, for distinct ℓ₁,ℓ₂ in this range,

    Σ_{n≤X} (F_d(n)/ℓ₁)(F_d(n)/ℓ₂)
       =O_K(X/√X + √X log X).

The implied constants depend only on the fixed polynomial degrees, not on d. Every nonzero value F_d(n) has size ≤X^{O(K+1)}, and therefore is divisible by only O_K(1) of these ≍√X primes. A square-sieve expansion has diagonal O(X/P) for P≫√X/log X and the displayed off-diagonal contribution, giving

    #{n≤X : F_d(n) is a square} = O_K(√X log X).

If F_d(n)=0, there are at most seven such n for the given d and they may be counted separately. Summing 1≤d≤D≤X^K yields O_K(D√X log X), or trivially the minimum of this and X for a union over d. The bound is density-saving when D=o(√X/log X); the much wider condition D=o(X^{7/4}) only eliminates repeated-power deletions and does not by itself make the singleton union bound o(X).

## A large-unitary-core extension

Suppose generally N=MT, gcd(M,T)=1, T>1, d=2M−σ(M)>0, and E=σ(N)−2N. Let k=Ω(T), counted with multiplicity, u=σ(T)−T and Δ=d+max(E,0)/T. Because T/P⁻(T) is a proper divisor of T and P⁻(T)≤T^{1/k},

    u≥T/P⁻(T)≥T^{1−1/k}.

The exact identity (2M−d)u=dT+E and d≤M give M≤Δ T^{1/k}, hence

    M^{k+1}≤Δ^k N.

For a deficient H (E<0), Δ=d. Since d<H, if k≥2 this gives

    M≤d(H/d)^{1/(k+1)}≤d^{2/3}H^{1/3}.

Therefore every unitary M>d^{2/3}H^{1/3} with deficiency d has a prime complement. The R260/R261 singleton square equation and sieve consequently cover this large-unitary-core regime. Equality at the threshold does not force a prime complement.

For arbitrary proper M the overlap gcd(M,H/M) may be nontrivial, so this multiplicative identity does not apply. Even for unitary M below the threshold, a complement with multiple unrelated prime factors is not controlled by the singleton square equation. Iterating one-power deletions is not an immediate repair: absolute deficiencies of intermediate cofactors need not be bounded by the deficiency of the final M. Thus bounded-deficiency exclusion for all proper divisors remains open.
