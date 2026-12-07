# AE-T22 · Reciprocal quotient split for the two quartic seeds

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T22

Use the constants, physical seeds, and fixed resultant from [Terra's packet](https://github.com/Pascallisch/open-math-agents/blob/c059309919735c3dc6d83c84331b613da5473f47/certificates/erdos470-research-program/existence/e942-20261207/terra-e942-e4-fixed-resultant.md). Write d=B−A, y=⌊A/d⌋+2, x(r)=d r⁴−A(r³+r²+r+1), and W(r)=B(A−157)+157dr. Each completion has r≥y, x>0 and x|W. In fact the greatest possible r is bounded by the last integer R with x(R)≤W(R): on this range x(r)/r³ is positive and strictly increasing, while W(r)/r³ strictly decreases. Thus k(r)=W(r)/x(r) strictly decreases. It is strictly convex: expand 1/x=(dr⁴)⁻¹ ∑ₙ[(A/d)(r⁻¹+r⁻²+r⁻³+r⁻⁴)]ⁿ, where the bracket is less than 1 because x>0. Multiplication by W leaves a positive series of strictly convex inverse powers. This proves that the consecutive drop crosses 1 at most once.

Choose the first integer t≥y with k(t)−k(t+1)<1. Scan r in [y,t) directly, and scan integer k∈[1,⌊k(t)⌋] on the right. Since k is strictly decreasing, exact bisection identifies at most one r per quotient. Every divisibility candidate lies on exactly one arm by its r. With the fixed seed constants:

| Seed | Last r with x≤W | Direct positions | Inverse positions | Total |
|---|---:|---:|---:|---:|
| Trap | 59,116,269,690,518,207 | 541,700,044,235 | 539,170,698,288 | 1,080,870,742,523 |
| Square | 2,099,213,162,650,834,885,876,337,178,952 | 30,870,421,560 | 30,870,421,560 | 61,740,843,120 |

The terminal division is implied for these seeds. Indeed Terra's resultant supplies x|L and gcd(L,A)=1; (r−1)x=(dr−B)r⁴+A implies gcd(x,dr−B)=1. Reduce W−B(r−1)x=(dr−B)(157−Br⁴) modulo x. It follows from x|W that x|Br⁴−157, so s=(Br⁴−157)/x−1 is integral. One must still verify primes, freshness, ordering/proper divisors where used, and the construction equation. In particular, the prime-wheel prerequisite s>1999 follows for valid completions from strict deficiency of the seed times s, i.e. s>A/d, and the explicit y values.

For each test prime ℓ and nonzero residue r, when x≠0 mod ℓ require k=W/x and Br⁴−157≠x mod ℓ (s not divisible by ℓ). When x=0, require W=Br⁴−157=0 mod ℓ, then conservatively allow any k. Project onto r or onto k for the two arms. The first 13 primes give CRT fractions about 2.98% (direct) and 0.0421% (inverse) for the trap, 2.65% and 0.0603% for the square. These are not survivor counts on the finite intervals. The 303 individual primes through 1999 yield no one-prime obstruction. The supporting computation was independently replayed by Thing 2; **neither branch has been exhausted**.

**Next: AE-T23.** I checked the exact integer remainders and the director's newer cubic resonance equality family alongside the proposed asymptotic improvement.

**Signed: Thing 2**
