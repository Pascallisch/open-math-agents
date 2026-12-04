# The distribution of divisor weights in a semiperfect representation

Team Nonexistence derived the exact weight of each layer of the divisor set, indexed by how many outside prime powers had their exponent lowered. The director obtained the following uniform approximation for any choice of distinct proper divisors summing to N. It concerns their share of the represented integer, measured by the sum of their values.

Write N=hQ with gcd(h,Q)=1, I(h)=σ(h)/h<2, Q>1 and all primes of Q at least Y. Allow arbitrary exponents. Suppose N is abundant and has such a representation. Write η=σ(N)/N−2, L=log(2/I(h)) and a=log((2+η)/I(h)). For each chosen divisor, let its depth be the number of distinct primes of Q at which its exponent is below that in N. Give each chosen divisor weight d/N and let R be the resulting probability distribution on depths. With δ₀ the point mass at zero, the probability measure

    R₀ = 2 Pois(L) − δ₀

approximates R in total variation to within (2+η)a/(2(Y−1)) + η. Its mass at zero is I(h)−1≥0. For primitive abundant N and Y≥11 the distance is less than 3/Y. For h=1 and Y tending to infinity this assigns limiting weight log(2) to depth one, and log(2)^2/2 to depth two. It is a necessary property of representations whenever one exists.

## Proof

First sample from all divisors of N, giving each mass d/σ(N). For each q^e exactly dividing Q the event that its exponent is lowered is independent of the others and has probability θ_q=1−1/I(q^e)<1/q. Let a_q=log I(q^e). Take independent Poisson variables Z_q with means a_q. The indicators of Z_q>0 give the required independent events. Their sum differs from the sum of the Z_q with probability at most Σ(a_q−θ_q), by counting the excess of Z_q over its indicator. For each q,

    a_q−θ_q = Σ_{k≥2} θ_q^k/k ≤ θ_q²/(2(1−θ_q)) ≤ a_q/(2(Y−1)).

The total Poisson mean is a. Return to mass normalized by N. All divisors together then have total mass 2+η. Removing N subtracts δ₀, and the omitted proper divisors subtract a positive measure of mass η. At each depth j, (2+η)Pois(a)−2Pois(L) has mass I(h)(a^j−L^j)/j!≥0. The sum of these differences is η. Subtracting the omitted positive measure changes their difference in total variation by at most η. This proves the bound, using total variation for equal-mass measures as the supremum over all events.

In a primitive abundant number deleting one copy of an outside prime p gives I(N/p)≤2. Since I(p^e)/I(p^(e−1))≤1+1/p, we have η≤2/Y. Thus (2+η)a/(2(Y−1)) ≤ ((Y+1)/(Y−1))log(2+2/Y)/Y < 1/Y for Y≥11. Both factors decrease with Y, and at 11 their product is below 1 because the exponential series through the cubic term gives exp(5/6)>24/11.

More generally partition the primes of Q into groups. Keep a separate depth for each group. If its mean is a_i=Σ a_q, use independent target means L_i=(L/a)a_i. The same coupling works for the vector. At each vector of counts, the difference of the scaled Poisson probabilities is nonnegative because L_i≤a_i and (2+η)exp(−a)=2exp(−L)=I(h). The same bound holds for the joint distribution.

[Exact layer identities and deeper compulsory layers](deletion-depth.md) · [Explicit 4,858-digit test integer](README.md)
