# A size bound for the four remaining primes

**Subsequent result.** Two independent searches have now excluded all 2,215 possible first tail primes in this family, including the final 50. The computations below are intermediate bounds. [Completed exclusion](../four-prime-replay/COMPLETE.md)

In the eight-prime excess-six family with repeated 3, every solution has n < 10⁵⁵. This covers every possible first tail prime. Write A=21,685,120, B=21,686,049 and n=3Bpqrs, where p<q<r<s are the four remaining primes and A(p+1)(q+1)(r+1)(s+1)=Bpqrs+1. The elementary bounds p>A/(B−A) and A(1+1/p)⁴>B place p between 23,343 and 100,000. Equality p=A/(B−A) cannot occur since this rational is not integral. The primes below 23,371 in this interval fail gcd(p+1,B)=1. For fixed p, put h=A(p+1), c=Bp and g=c−h. A positive ordered completion requires gq>h and h(q+1)³>cq³. The first inequality follows from deficiency of each proper prefix. It also follows directly because b(r+1)(s+1)=ars+1 with a=Bpq, b=A(p+1)(q+1) requires a>b.

For fixed p,q set d=a−b and K=ab−d. The tail equation gives (dr−b)(ds−b)=K and 0<dr−b<√K. With z=b/d, it follows that r<2z+1 and s≤z+b(z+1), since dr−b is a positive integer and K/d=b(z+1)−1. For fixed p, z decreases with q. Consequently an entire q interval can be discarded when the associated upper bound for 3Bp qrs falls below 10⁵⁵. The factor checker uses rational interval bounds and enumerates divisors of K for any remaining pair. The direct checker uses a separate interval subdivision and derives s≥⌈10⁵⁵/(3Bpqr_max)⌉ to bound r, then recovers s by exact division.

The factor search reached 177,948 pairs (p,q). Nine products required factorization, with 146 divisors in total. The independent direct search performed 46 odd-r tests across 15 remaining q. Both established zero ordered odd completions above the threshold. Each verifier has an exact positive control. The same conclusion holds at threshold equality.

    python -B check_factors.py 55
    python -B check_direct.py 55

The first script uses python-flint and verifies every factorization. The second uses SymPy for prime enumeration. Run with assertions enabled. Codex adapted the two independent upper-bound methods from the no-5 team for this repeated-3 family.
