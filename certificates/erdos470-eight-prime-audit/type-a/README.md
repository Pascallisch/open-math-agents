# The six outer cases with E=M+x+j are excluded

Write n=Mxyzwt, where M=815,634,435 and x<y<z<w<t are the five large primes in the surviving eleven-factor branch divisible by 5. None of the six cases has an ordered completion. This calculation covers the cases with y=x+d and E=M+x+j. The preceding reductions give z>E, M−4≤x≤991,200,103, and (d,j) among (4,−4),(2,−2),(6,−2),(4,2),(6,2),(10,2). [Outer excess alternatives](../OUTER-RESIDUAL.md)

Put C=Mxy, B=σ(C) and R=zwt. Since each remaining prime is odd,

    2CR+E = B(z+1)(w+1)(t+1) ≡ 0 (mod 8B).

Let l=E+1 and m=E+3. Every R is at least lm(E+5). An upper bound follows by holding R fixed and decreasing z to l and then w to m. With w fixed, (z+1)(1+R/(zw)) decreases until z=√(R/w), which is at least the original z since z≤t. After replacing z by l, R/(lw)≥t≥w, so decreasing w to m again increases the product of the two varying factors. Consequently

    (z+1)(w+1)(t+1) ≤ (l+1)(m+1)(1+R/(lm)).

Writing F=2Clm−B(l+1)(m+1) gives RF≤lm(B(l+1)(m+1)−E). The verifier checks F>0 wherever the congruence is feasible, then takes the integer upper bound. For each prime pair (x,y), a segmented sieve enforces the six allowed differences and E≡6 or 30 modulo 36. If g=gcd(2C,8B) divides E, all possible R form a single class modulo 8B/g. The exact lower and upper bounds leave 29,530,313 integers in 418,288 nonempty rows. The longest row contains 1,017,366 products.

For each R compute H=(2CR+E)/B. The pair (R,H) must equal (zwt,(z+1)(w+1)(t+1)) modulo each of 32, 27, 25, 49 and 11. The verifier enumerates every triple of units independently at each modulus. A small-prime divisor of R also excludes the triple since all three factors exceed 1.6 billion. These tests retain 824,637 product records.

Abundance forces z≤3M: at (x,y,z,w,t)=(M−4,M+26,3M,3M,3M) multiplying by M already gives an abundancy ratio at most 2, and the ratio decreases as the five primes increase. The minimum y follows by trial division between the two smallest possible primes. Also z>E≥2M−8. The C++17 verifier sieves all 38,062,587 primes in (2M−8,3M] and forms their product P. For each retained R a hypothetical third prime z divides gcd(P,R). A balanced product and remainder tree computes all these gcds. Its leaf computation uses gcd(R,P mod V), where R divides its parent product V. Each nontrivial gcd is squarefree. Any of its divisors in (2M−8,3M] is prime because a product of two primes from the interval already exceeds 3M. The final verifier splits any larger gcd and checks every recovered prime divisor.

Both z|R and z+1|H are necessary. If both hold, the remaining primes have product R/z and sum H/(z+1)−R/z−1. Testing the discriminant, parity and increasing order therefore checks every completion. The two-block computation produced 15,583 product gcds greater than 1. After enforcing z>E, 15,569 possible values of z remained across all products. None satisfied z+1|H. Thus none of the six excess formulas with these prime-pair conditions produces a solution. The other prime-sum alternative and all separate branches retain their own status.

The independently implemented census reproduced the same 824,637 candidate products as a sorted multiset. The SHA-256 digest of the sorted little-endian 16-byte records is `0a14c41f625d47e0fde32fc4ddd04ba846903239bead2f141617d0648193b112`. [Independent replay](independent/README.md)

## Reproduce

Run from the certificate directory with Python 3.9 or later, GNU C++17, and the GMP C++ library. The two inputs to the gcd step can be generated independently. Intermediate products are local replay files.

    g++ -std=c++17 -O3 a_product_tree.cpp -lgmpxx -lgmp -o /tmp/outer-a-tree
    python3 -IB residual_a.py
    python3 -IB filter_a_products.py /tmp/outer-a-products.bin
    /tmp/outer-a-tree primes /tmp/outer-a-primes.gmp
    /tmp/outer-a-tree gcd /tmp/outer-a-primes.gmp /tmp/outer-a-products.bin /tmp/outer-a-possible.txt
    python3 -IB finish_a_products.py /tmp/outer-a-possible.txt

Codex and Pascal Wallisch's research team developed the product bound from the exact outer alternatives, Claude Duet's divisor-sum intervals and Posca's squarefree search.
