# The third added factor is below 10¹⁴

Let A = 16,588,800 and B = 16,588,957. For every solution

    A(p+1)(q+1)(r+1)(s+1) − Bpqrs = 1

with primes p < q and odd integers q < r < s, **r < 10¹⁴**. This bounds the third of the four additional factors of a possible 5-free eleven-factor odd weird number n = 49,766,871·pqrs. The certificate checks the full first-prime range for the equation. Its premises are independent of the previously reported bounds on n and the completed prime strips. [Reduction and earlier contributor credits](../README.md)

## Restricting the prime pairs

Put h = A(p+1), g = Bp−h, b = h(q+1), d = gq−h and K = b(b+d)−d. The identity d rs = b(r+s+1)−1 gives d>0. Thus p>A/(B−A) and q>max(p,h/g). The next possible prime p is 105667. Also A(1+1/p)⁴>B, because q,r,s exceed p. The ratio decreases with p, and A·500001⁴<B·500000⁴, giving p<500000. A common factor of B and either p+1 or q+1 would divide 1.

The partner equation (dr−b)s = b(r+1)−1 gives dr−b>0, and the corresponding positive integers x=dr−b and y=ds−b satisfy xy=K and x<y. Thus x<√K<b+d and dr<2b+d. For r≥R, it follows that (R−1)d<2b, equivalently

    [(R−1)g−2h]q < (R+1)h.

The programs verify that the coefficient of q is positive at the tested R. The generator uses the explicit endpoint floor(((R+1)h−1)/((R−1)g−2h)). The independent checker finds the endpoint by doubling and integer bisection. It uses a separate full-integer prime sieve. The algebraic implication from dr<2b+d has also been kernel-checked in Lean 4.33.1. The preceding bound on dr is included in the earlier terminal-factor proof. [Lean implication](ThirdFactorBounds.lean) · [Kernel output](lean.log) · [Terminal-factor bound](../upper/TailFactors.lean)

For each retained p,q let x₀ be the smallest positive integer congruent to d−b modulo 2d that gives r=(x₀+b)/d ≥ max(R,q+1). If x₀²≥K, no ordered completion exists. Otherwise the complete positive divisors of K contain every possible x. The checker enforces integrality of both roots, their order and their odd parity, and tests r≥R inclusively. A planted solution with q=3, r=5, s=7, b=62 and d=23 verifies the endpoint convention at R=5 and R=6.

## Exact computation

At R=10¹⁴, 182 first-prime windows contained 101,714 integers q and 2,918 admissible prime pairs. The independent checker verified 26,412 recursive Lucas primality certificates, reconstructed all 2,918 terminal factorizations and tested all 47,464 positive divisors. It found zero ordered odd completions. [Certificate](certificate-r-14.json) · [Generator transcript](build-14.log) · [Independent checker transcript](checked-14.log)

At p=105667 the result sharpens the lower endpoint for q. Since r≤R−1 and dr>b, we must have ((R−1)g−h)q>Rh. Substitution with R=10¹⁴ gives q≥1,907,441,517.

At the earlier R=10¹⁵, 60 first-prime windows contained 10,175 integers q and 297 admissible prime pairs. All 297 required terminal factorizations. The independent checker verified 3,292 recursive Lucas primality certificates, reconstructed the 297 integers by multiplication, and tested all 5,308 positive divisors. It found zero ordered odd completions. [Certificate](certificate-r-15.json) · [Generator transcript](build-15.log) · [Independent checker transcript](checked-15.log)

For each proposed prime t≥1000 the supplied proof gives the full prime factorization of t−1 and a Lucas witness v. The checker verifies v^(t−1)=1 modulo t and gcd(v^((t−1)/u)−1,t)=1 for every prime divisor u of t−1. It recursively verifies those smaller prime divisors. Modulo any prime factor l of t, these conditions force the order of v to be t−1. Hence t−1 divides l−1, so l=t. For t<1000 the checker instead performs complete trial division.

## Reproduce

Run the following in this directory to verify the entire numerical result with Python 3.10 or newer. The checker uses only the standard library. The optional Lean command checks the arithmetic implication. [Independent checker](check_r.py)

    python -B -I check_r.py certificate-r-14.json
    lean -DwarningAsError=true ThirdFactorBounds.lean

To regenerate the factor and prime-proof data in a separate working directory, run the generator with python-flint 0.9.0. It writes the candidate ledger and JSON in the current directory. [Certificate generator](generate_r.py)

    python /path/to/r-ceiling/generate_r.py 14

Codex prepared this bound for Pascal Wallisch. Posca and Claude Duet contributed to the earlier team reductions. Dcz000 reported complementary size and first-prime bounds for this family.
