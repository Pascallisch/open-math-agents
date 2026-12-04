# Finite terminal exponents at excess twice a complementary divisor

**Theorem.** Fix an odd positive integer n and an odd prime q with q∤n. An odd weird number N=h·n·q^a of excess 2h, with q∤h, has a in an effectively computable finite set depending only on n and q. All other prime bases, exponents and the size of h are unrestricted. The integers h and n may have common factors. This is a necessary condition for weirdness; genuine semiperfect examples occur on both sides of the sieve.

Team Existence found the cyclotomic omission argument, the ramified exponent bound, and its constructive use of Birch's theorem. The director checked the full proof and independently replayed the controls. Team Nonexistence independently reviewed the ramified argument and had earlier brought Birch's completeness theorem into the project through its work on semiperfect cones. The directed complementary-divisor and omission constructions were developed in collaboration with the director.

Write Q=nq^a, so σ(N)=2h(Q+1). A sum of distinct proper divisors of N equal to 2h is an omission certificate for semiperfection.

**Unramified factors of a+1.** For each prime power ℓ^j|a+1 form W=Φ_(ℓ^j)(q). It divides σ(q^a), hence σ(N). Its ℓ positive geometric terms are distinct divisors of q^a. If ℓ is odd, W is odd. If W is coprime to Q+1, then W divides h and 2h is obtained by scaling W plus those geometric terms by h/W. Distinctness holds because W>1 is 1 modulo q, and all terms except 1 are divisible by q. For ℓ=2 and j≥2, W=1+q^(2^(j−1)) is 2 modulo 8. Unless W/2 has an odd common prime divisor with Q+1, W/2 divides h and its two geometric terms give 2h after scaling by h/(W/2). This last reasoning also applies for j=1 if q is 1 modulo 4. All constructed summands are proper since Q>1 and in fact Q≥3, while each summand is at most 2h<N.

Consequently each such W has an odd common prime divisor r with Q+1. Then q^(a+1)=1 modulo r and n+q=q(Q+1)−n(q^(a+1)−1) vanishes modulo r. If r≠ℓ, the multiplicative order of q modulo r is exactly ℓ^j. This follows by dividing the ℓ^j geometric series, or by noting that q^(ℓ^(j−1))=1 modulo r would give W≡ℓ modulo r. When r=ℓ is odd, q≡1 modulo ℓ because its order divides both ℓ^j and ℓ−1. Thus ℓ divides gcd(q−1,n+1). For ℓ=2 the common prime r is always odd; ramification at 2 cannot supply it.

For a prime ℓ outside this exceptional odd set, the exponent v_ℓ(a+1) requires *all* the orders ℓ,ℓ²,…,ℓ^(v_ℓ(a+1)) to be present among the odd prime divisors of n+q. The order 2 requirement alone may be dropped when q≡3 modulo 4; the orders 4,8,… still apply. If gcd(q−1,n+1) is a power of two, this immediately bounds a+1 by divisibility into lcm(2,r−1 for odd r|n+q), with the stated stronger order-by-order tests.

**Ramified odd primes.** Fix an odd ℓ|gcd(q−1,n+1) and write z=v_ℓ(n+q). By Birch's theorem on coprime integers ℓ,q>1, every sufficiently large integer is a sum of distinct ℓ^i q^j, i,j≥0. In particular some 2ℓ^b, b≥1, has such a representation. Each used i is at most b since ℓ>2, and each j is less than b since q≥2ℓ+1. For an exact search, increase b and enumerate all ℓ^i q^j≤2ℓ^b, then use the subset-sum recurrence. Birch proves termination; an explicit numerical threshold in his theorem is unnecessary. [B. J. Birch, “Note on a problem of Erdős,” *Proc. Cambridge Philos. Soc.* 55 (1959), 370–373](https://doi.org/10.1017/S0305004100034150)

If k=v_ℓ(a+1)≥z+b, LTE gives v_ℓ(σ(q^a))=k. Multiplying Q+1 by q gives n+q+n(q^(a+1)−1). The second term has valuation v_ℓ(q−1)+k>z, so v_ℓ(Q+1)=z. Since σ(q^a) divides σ(N)=2h(Q+1), we have ℓ^b|h. Also a≥ℓ^k−1≥b. Scaling the Birch representation by h/ℓ^b gives 2h among distinct proper divisors of N. A weird number therefore has k≤z+b−1. This bound applies even if a different prime divisor of n+q also has order a power of ℓ.

**Effective list.** Factor n+q and gcd(q−1,n+1). For each nonexceptional prime use the contiguous list of exact prime-power orders just proved. For an exceptional odd prime ℓ use the computed z+b−1. The product of the resulting bounded prime powers is an explicit finite multiple of every possible a+1. The search has no exceptional input at q=3: gcd(q−1,n+1) is then always a power of two. In particular q=3,n=23 leaves a=1,2,5; q=3,n=25 leaves a=1.

**Independent evidence.** With ℓ=3,q=7,
    2·3^4 = 81+49+21+7+3+1.
For n=5 we have z=1. At a=242, v₃(σ(7^a))=5 and v₃(5·7^a+1)=1. Thus the six terms scaled by h/81 give an unconditional omission on any actual equality. The full candidate list here is a=1,2,5,8,17,26,53,80,161. At n=15,q=17 the list is empty. Larger certified examples include ℓ=5,q=31,b=9. A finite bitset experiment and a separate bidirectional carry search produced the patterns; failure of an expressly bounded experiment says nothing about the theorem's unbounded search.

Actual positive control N=78975=13·25·3⁵ has σ(N)=157976 and E=26. Its a=5 orientation at q=3,n=25 is correctly excluded by Φ₃(3)=13 and 26=13+9+3+1. In the other orientation q=5,n=243, the same actual a=2 survives the order test, with ord₃₁(5)=3. Source and a separate modular verifier are below. The verifier reconstructs the lists using geometric residue sums, and checks all selected Birch terms by exact divisibility instead of relying on the carry search.

```sh
python direct_exponent_orders.py
python verify_direct_exponents.py
python direct_exponent_orders.py 23 3
```

Run the Python programs with SymPy installed. The two-argument invocation runs a terminating unbounded Birch search whenever a certificate is required. A finite negative result from a capped test alone supplies no exponent bound. The director also prepared an independent check by primitive multiplicative orders and explicit proper divisors on a concrete input.

    python3 -BI verify_ramification.py
