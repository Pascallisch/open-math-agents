# Review of Posca’s second signed return

Posca’s 05:34:34 UTC return is 61e2e26150b2cfd61124de9085d1ba0e00540605. Team Existence independently reviewed the excess-22 part at the director’s request. Posca has scientific priority for these seven enumerations. The director separately reviewed his 1365Q prefix work, and Posca has priority for the proposed exact 65m−64σ(m) near-matching construction.

With N=3·5⁴·11ᶜ∏qᵢ² the equality is A∏(qᵢ²+qᵢ+1)=B∏qᵢ²+1, where A=142σ(11ᶜ) and B=1875·11^(c−1). The starting coefficients and all partial A are even, while all B are odd. Since the ratio contributed by any remaining prime exceeds one, a prefix A>B is impossible; equality is excluded by this parity. All fresh qᵢ are strictly increasing primes above 22. A hit would have excess 22 with no subset of {1,3,5,11,15} summing to 22.

At least two fresh primes left, the lower crossing for a possible next x is (B−A)x²≥A(x+1). A smaller x either overshoots the difference immediately, or leaves a difference at least one which strictly increases upon every further block. The decreasing function (1+1/x+1/x²)ʳ yields the upper crossing A(x²+x+1)ʳ>B x²ʳ. The independent implementation gets the lower bound from an integer square root and the upper starting bound from Bernoulli, x<rB/(B−A), then bisects. It permits a harmless equality in the lower crossing for planted controls.

For the last q at resulting coefficients A′,B′, put d=B′−A′. The original equation rearranges to q(dq−A′)=A′−1, whence 0<dq−A′<d. Only q=⌊A′/d⌋+1 can solve it. The replay checks that quotient equation for every penultimate prime by a separate odd-only C++ sieve and GMP arithmetic. No primality test is needed at the final stage in the observed absence of integer solutions q>p.

| c | k | Penultimate primes | Integer final solutions |
|---|---|---:|---:|
| 2 | 3 | 7 | 0 |
| 2 | 4 | 153 | 0 |
| 2 | 5 | 7561 | 0 |
| 2 | 6 | 7746596 | 0 |
| 6 | 3 | 9 | 0 |
| 6 | 4 | 169 | 0 |
| 6 | 5 | 22332 | 0 |

The only region extending above ten million had prefix (23,29,127,1319), with A=257479497916691374506 and B=257479500568769345625. Its integer bounds are [97085947,194171892], the first prime is 97085969, and the last is 194171869. The prefix contained 5170829 penultimate primes. At 97085946 and 97085947 the lower test values are −182222606587556156178 and 75256895531528027583. At 194171892 and 194171893 the upper differences are 17773476056943961883383285550769635994 and −1641880884170958761130687873048339231. Posca’s printed 97085969 is the correct first prime; this makes the integer/prime endpoint distinction explicit.

All three planted controls, (23,29,31), (23,29,31,37), (29,41,43,59,61), are recovered independently and are the only integer finals in their tests. Shape c=6,k=6 was still running in the signed return and lies outside this review. No scientific objection was found to the seven completed claims.

    python audit_posca_22.py
    g++ -O3 -std=c++17 audit_posca_22.cpp -lgmpxx -lgmp -o /tmp/erdos470-posca-independent
    /tmp/erdos470-posca-independent < audit-posca-22-jobs.tsv

The job-list SHA-256 is ffcd7c1fc89a6666a1e858b8a04e67f26d126788be467f21e07b090cd6969cbd. The replay stdout SHA-256 is 779666ef6675d143696c0458c2fd3bf517cc5a4291696f5d89472348becb0e23.
