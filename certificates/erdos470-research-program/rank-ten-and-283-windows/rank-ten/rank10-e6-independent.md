# Independent rank-ten squarefree excess-six replay

There is **no** odd squarefree N with exactly ten prime factors, 5∤N, at least three prime factors above 97, and σ(N)−2N=6. This independently verifies the director's 16,949-node ordered-prefix conclusion using a different fixed-small-support partition and exact last-pair factorizations. It uses the independently checked, previously known fact that an odd abundant number of excess below 138 has every proper divisor deficient. The prior classification covering at most two factors above 97 is separate.

## Reduction to 24 small supports

An excess-six solution is coprime to its divisor sum outside 3, since gcd(N,σ(N))=gcd(N,6). If 3∤N, then 3∤σ(N), so every squarefree input prime is 1 mod 3. Even the ten smallest such primes have product index 19608371200/13175478511<2, eliminating this branch. Hence 3|N.

Since at least three of ten primes exceed 97, there are at most six other small primes beyond 3. Enumerate each subset A of the 22 primes from 7 through 97 of size at most six. Reject any pair r<s with r|(s+1), since r>3 would divide gcd(N,σ(N)). Put K=3∏A, S=4∏(r+1), and t=9−|A|. Reject S≥2K, because a proper prefix must be deficient, or gcd(K,S)∤6. Finally, compare S/K times the t smallest squarefree index factors at primes ≥101 to 2. This ignores all exterior conflicts and is therefore an upper bound. Exact arithmetic leaves **one** small support of size five and **23** of size six.

For a surviving deficient prefix K with divisor sum S and t≥3 exterior primes to place, write p for the next. The final index is at most (S/K)((p+1)/p)^t, so an exact binary search gives a monotone finite upper bound on p. Traverse exterior primes at or below that bound, retaining only deficient prefixes with gcd(K,S)|6. Once only two primes remain, use the following inversion. The largest bound used by this independent search is 316984; it is mathematically derived at each prefix, not an assumed input-prime cutoff.

## Exact last-pair inversion

For d=2K−S>0 and exterior primes p<q, the equation S(p+1)(q+1)=2Kpq+6 is equivalent to

    (dp−S)(dq−S)=T,     T=S²+d(S−6).                                 (1)

Here S(p+1)−6>0, so the original equation forces dp−S>0. Thus u=dp−S is a positive divisor of T below √T; v=T/u must reconstruct q=(S+v)/d and p=(S+u)/d as integers with q>p>the previous base. The replay imposes **no primality condition at this final step**: it finds no integer pair at all. There are 10,761 resultants and 558,423 checked divisors u<√T. For an independent positive inversion control K=105, p=11, q=383, d=18 and T=40212; it recovers 442365 with actual excess 6. This control contains 5 and is intentionally outside the excluded target branch.

The supplied resultant factors are verified as complete: their product is checked exactly, every factor below 2^64 is checked using the deterministic seven-base 64-bit Miller–Rabin theorem, and the 3,712 supplied larger-factor certificates are recursively verified with fully factored n−1 Lucas witnesses. The largest resultant factor has 85 bits. The checker uses neither SymPy nor an unproved probable-prime claim for the resultants. It reconstructs the entire prefix partition and factor inputs before reading any stored factor line.

## Director's traversal audit

The director's ordered-prefix script uses the same necessary strict deficiency and gcd conditions, correctly tracks the maximum of seven primes ≤97, and uses a saturated squarefree-index upper bound before recursing. Its last-pair factor branch reconstructs divisors of (1); its direct branch rearranges the same equation to recover q. The lack of some compatibility filters in its final factor branch can admit extra candidates but cannot remove genuine ones. No coverage gap was found, conditional on the established primitive-excess threshold. Its node count differs from this replay because the search partitions and bounds differ.

[Standard-library checker](check-rank10-e6-independent.py) · [Receipt](rank10-e6-independent-check.txt) · [Resultant factor data](rank10-e6-resultant-factors.txt) · [Recursive prime certificates](rank10-e6-prime-certs.json). The positive control is semiperfect and lies outside the target branch. This is a rank-ten local exclusion, not a general resolution of odd weird numbers.
