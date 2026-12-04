# Three prime divisors above 31 at excess two

Suppose N is odd with σ(N)=2N+2 and has exactly three distinct prime divisors above 31. An equality at this excess would itself be a weird number: among the proper divisors of an odd integer only 1 is smaller than 3, so their subset sums cannot equal 2. Taking complements shows that a sum of proper divisors equal to N is likewise impossible.

If all three primes exceed 1,205,257, **the 31-smooth part must be H=3⁷·7³·13⁴·19³, and at least one of the three exterior primes occurs more than once**. The other exponents, sizes of the three primes and total integer have no prescribed upper bound.

Write H for the smooth part before determining it. Since gcd(N,σ(N))=1 and an abundant or perfect H would give excess exceeding 2 after the three multiplications, H is deficient and gcd(H,σ(H))=1. The first three primes above 1,205,257 are 1,205,287, 1,205,293 and 1,205,339. For arbitrary exterior exponents, the tail abundancy is bounded above by the product of p/(p−1) at those three primes. Two exact exponent-tree partitions use this bound to isolate the single H. In either search the current minimum index and the upper index obtained by saturating undecided exponents bound the entire cell. A common prime of the body and the divisor sums of fixed prime powers discards a cell. Each program partitions all surviving exponent rays disjointly. The binary partition visited 2,263 cells and the independent three-way partition 3,187. Both returned only the fixed H with σ(H)=293904846080000.

In fact this particular H admits no completion by **any** three distinct primes 47<r<p<q, all to exponent one. Abundance requires σ(H)(r+1)³>2Hr³; deficiency of Hr requires r>σ(H)/(2H−σ(H)). Put h=Hr, s=σ(h), d=2h−s>0. At a solution

    (dp−s)(dq−s)=s²+d(s−2),       d(pq)+2=s(p+q+1).

The smaller factor is positive, because dp≤s would give excess s+sp+q(s−dp)>2. The first program checks small p directly and then uses the necessary class for pq modulo s/gcd(s,d). As p rises to the diagonal p=q, pq falls: writing v=dp−s, the product is a constant plus s(v+C/v)/d² with C=s²+d(s−2) and v≤√C. Every remaining candidate product gives an integer quadratic for p and q. Among 162,983 possible first primes the program retained 58,774 coprime prefixes and found no completion.

The second program sieves primes independently up to the looser bound 4σ(H)/(2H−σ(H)). It splits on the largest prime q. Above the cutoff it tests every possible p using q=(s(p+1)−2)/(dp−s), a decreasing function. Below it, the sum p+q belongs to one class modulo d/gcd(s,d), and the quadratic recovers both factors. This search found zero integer terminal pairs even before their primality check. Both programs recover the exact control (h,p,q,E)=(315,107,3739,90).

    python -BI high_bodies.py exact
    python -BI three_body_audit.py
    python -BI product_search.py 146952546135759
    python -BI sum_search.py '3^7,7^3,13^4,19^3'

Credit: director for the complementary product/sum searches and independent partitions; the smooth-body maximum and earlier local three-prime scan informed the choice of threshold. The repeated-exponent case on this fixed body is open.
