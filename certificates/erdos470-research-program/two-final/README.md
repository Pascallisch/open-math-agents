# Unrestricted terminal prime sizes at excess two

Team Existence sought actual odd N=hpq satisfying σ(N)=2N+2. It generated 34,462 distinct deficient odd squarefree cores h with gcd(h,σ(h))=1, including selected prefixes with up to 128 prime factors. For every one of these cores it excluded all completions by two fresh distinct odd primes p<q. The terminal primes have no size limit. The initial cores were deliberately selected and do not exhaust all deficient integers.

Set s=σ(h) and d=2h−s. Solving the target gives (dp−s)q=s(p+1)−2. Thus p>s/d, and q≥p implies p≤(s+√(2hs))/d. The product T=pq satisfies hT≡−1 mod s/2. Given T, the sum of the two primes is (dT+2)/s−1; their quadratic discriminant then recovers the only possible pair. A complete upper bound on T is the larger endpoint value of p(s(p+1)−2)/(dp−s) on the permitted interval. Division by the affine denominator writes this as a positive-slope affine function plus a constant divided by dp−s. A nonnegative constant gives convexity and a negative one gives monotonicity, so the endpoint maximum applies. The method also recovers the planted exact-excess-two pair (23,29) on synthetic data h=557, s=1032.

The team's second program regenerates the starting numbers by trial division. It bounds p more loosely by 4h/d and bounds q separately by its value at the least permitted p. This gives 47 product checks, compared with 15 in the original search. Both found zero possibilities. Both have the same SHA-256 digest a219742b95c114a84b0af7cecc631ca03724bc252e01006a88b411fce43c00e2 for the sorted h,s input. The two included input JSON files record the conditional supports from which the initial nongreedy seeds are selected.

A second search considers three fresh primes p<q<r, requiring the intermediate deficiency 2hpq−s(p+1)(q+1)=2w with 1≤w≤2⁴⁰. The last prime would be r=(hpq−1)/w−1. The congruence w≡hpq mod s/2 and conservative product bounds give a rectangle in (pq,w). An exact count of its compatible points, via integer floor sums, was zero on all 29,069 selected cores with h of at least 140 bits. These are complete exclusions within that deficiency range. Team Existence is separately extending the search to arbitrary deficiencies.

    python -BI two_free_primes.py 100000 128
    python -BI near_deficiency_triples.py 1099511627776 12000
    python -BI audit_free_primes.py

The director reviewed the arithmetic, checked the planted controls and ran the independently implemented reconstruction and searches. [Two-prime receipt](two-free-primes-100000-128.json) · [Three-prime scope](near-deficiency-triples-1099511627776-12000.json) · [Independent result including input digests](audited-free-primes.json)
