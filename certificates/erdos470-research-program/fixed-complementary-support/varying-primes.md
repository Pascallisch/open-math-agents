# A restriction when the prime set and its size vary

Let σ(N)−2N=kh with a fixed positive integer k. Suppose N=hnT is odd, gcd(T,hn)=1 and nT>k. Fix just two primes p,q of T. The [divisor interval proof](README.md) gives C and δ depending only on p and q. Begin with sufficiently large powers X=p^a and Y=q^b so that their divisors fill [C,δXY]. Require also

    min(X,Y) ≥ 3k/(2δ),   max(X,Y) ≥ (C/δ)².

Add any number of distinct new odd primes, to any positive exponents, provided each new base r satisfies floor(δ·current product)≥C(1+r) before it is appended. Then if N is weird, the fraction

    (2nT+k)/σ(T)

in lowest terms has denominator strictly less than C/k. For fixed n and k its value is at most 2n+k. Hence there are only finitely many possible fractions, even as the prime set changes. There can still be infinitely many integers T giving any one such fraction. For an ordered search, the alternative is a first base that exceeds the stated threshold at its prefix.

**Proof.** The disjoint rows in the interval proof preserve [C,δT] at every allowed new base. Write X_i for the exact powers of all the primes in T, M=max X_i, D=gcd(σ(T),2nT+k) and F=σ(T)/D. For each individual prime power put F_i=σ(X_i)/gcd(σ(X_i),2nT+k). All F_i and F divide h. If k times any one of them belongs to [C,δT], its divisor-sum representation, scaled by h divided by that integer, gives kh as a sum of distinct proper divisors of N. Thus weirdness precludes every such representation.

For all i, T/X_i≥min(X,Y), so kF_i≤(3/2)kX_i≤δT. Hence kF_i<C and D≥σ(X_i)/F_i>kX_i/C. A bound independent of the number of primes now matters. Let P be the largest prime of T, so P≤M. The inequality (2j+1)/(2j)≤√((2j+1)/(2j−1)) gives by telescoping the product over every odd integer through P. Consequently

    σ(T)/T < ∏_{r prime dividing T} r/(r−1) ≤ √P ≤ √M.

It follows that kF<CT/√M≤δT, forcing kF<C. This F is the exact reduced denominator, as claimed.

## An unrestricted necessary congruence from the two seed primes alone

For k=2 one can dispense with the growth condition on every other prime, at the price of a different conclusion. Set U=p^a q^b with a,b above the same two-seed thresholds and write the rest of the complementary factor as m, with gcd(U,hnm)=1. Apply the preceding proof to U alone with n replaced by nm. If N=hnmU is weird at excess 2h, then for some integer 1≤v<C/2,

    s_v=σ(U)/gcd(σ(U),2v) divides nmU+1.

Indeed v can be the reduced denominator of 2(nmU+1)/σ(U). For each v, if gcd(nU,s_v)>1 the congruence is impossible. Otherwise it selects one class for m modulo s_v, with s_v≥σ(U)/(2v)>U/C. Therefore the count of possible m≤H is O_{p,q}(1+H/U), uniformly in n and the factorization of m. Summing over a≥A,b≥B, U≤Z, gives at most O_{p,q}(Z/(p^(2A)q^(2B))+(log Z)²) possible mU≤Z for which such a weird example exists. The thresholds on A,B depend on the chosen two primes. The geometric series for 1/U² and the O((log Z)²) pairs of exponents give the stated estimate. This counts complementary factors, not all odd integers N.

The literature scout derived the varying-prime extension, the telescoping bound and the two-seed distribution consequence. Team Nonexistence and the director checked the rank-independent denominator proof. The director checked the progression calculation and its summation. The full odd weird number question remains open.
