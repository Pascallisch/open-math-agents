# Searching for an exact excess of fourteen

Team Existence tested N=3ᵃ7⁴r³∏q², where the q are distinct new primes greater than 14. Every solution with σ(N)=2N+14 in the tested families would be odd weird. The only ways to form 14 from distinct positive odd summands are 1+13, 3+11 and 5+9, and the required divisors are absent.

For each a∈{3,5} and r∈{19,739}, the two programs exhausted all choices of exactly five and all choices of exactly six squared primes. For r=19 they also exhausted exactly seven for both values of a. There was no candidate in these ten cases. The squared primes have no imposed size ceiling in these conclusions. The complete receipts include empty lists of unsearched intervals. Eight or more squared primes and different exponents remain constructive targets.

For each ordered prefix h with divisor sum S and k remaining primes, the next base p must satisfy S[p/(p−1)]ᵏ>2h. All proper extended prefixes must be deficient. A nondeficient prefix would give excess greater than 14 after adding another squared prime. When just p²q² remain, let d=2h−S and T=pq. The exact equation implies 2hT²≡−14 modulo S. Group the prime powers of S to obtain permitted products by the Chinese remainder theorem. The smaller p is bounded both by the upper index test and by 2hp²>S(p²+p+1).

For the independent implementation, if L≤p≤U are these limits then

    L(L+1) ≤ T ≤ max over x=L,U of 2h x³ / (d x²−Sx−S).

Indeed q/(q−1) bounds the index of q², and the function on the right has at most one critical point for positive x in this interval. Its derivative has the sign of d x²−2Sx−3S, so its maximum is at an endpoint. Given T, solve for p+q by a quadratic and check its discriminant and both prime factors. The primary algorithm reconstructs the power sums by a recurrence. The independent program uses a different prime bound, factors the intermediate divisor sums for its character tests, and reconstructs p+q by the explicit quadratic. Both programs use SymPy for prime and modular-root arithmetic.

For seven squares and r=19, the independent program visited 1,727 terminal prefixes and tested 2,930 products for a=3. For a=5 it visited 4,679 terminal prefixes and tested 7,049 products. Its positive control recovers p=17 and q=23 for a planted excess of 1,756,492,221,134. The director reviewed the two terminal bounds and replayed the calculations. The unrestricted-rank argument gives additional conditions on every solution for r=19. [General product identities and both cores](../../even-powers/square-blocks.md)

    python -BI fourteen_cubes.py 3 4 7 10000 1
    python -BI audit_fourteen.py 3 4 19 7
    python -BI audit_fourteen.py

The six primary commands are encoded by (a,k,take) in their JSON filenames, with b=4 and upper=10000. The audit file gives the four input fields in the order a,b,r,k for each of its ten cases. The base-count and Jacobi helpers are in the sibling mixed-pairs directory. The credits for the two constructive methods belong to Team Existence. Dot's signed review is pending.
