# Two singleton primes and eight squared primes at excess 22

Fix the exponents at 3 and 5 to be (2,2), (2,6), or (5,2). Add two distinct primes to exponent one, each between 23 and 499 inclusive, and eight other distinct primes greater than 22, each to exponent two. There is no ordering between singleton and squared bases and no upper cutoff on the latter. **No number in these three families has excess 22.** All would pass the earlier small-divisor weirdness criterion if the excess equation were met.

Write a seed with its two singleton primes as h=K w², where K is squarefree. A positive odd prime k|σ(h) must have −11K a quadratic residue if the equation holds, since σ(N)=2(K z²+11). Here 11 is absent and k is coprime to K. The exact 2-adic valuation of σ(h) also equals that of 2(K z²+11), because the remaining blocks have odd divisor sum. Every singleton prime is 1 modulo 3 and every squared prime is 2 modulo 3. Both follow from 3∤σ(N). The 5- and 11-divisibility tests on the singletons leave 378 pairs per seed for the local tests. Only (127,331) survives on the first seed, (127,331) and (211,271) on the second, and (97,367) on the third.

For a deficient prefix h with divisor sum S and k further primes, a necessary condition on the next prime p is S(p/(p−1))ᵏ>2h. A nondeficient proper prefix already yields excess greater than 22 on any extension here. With one squared prime left the equation gives (2h−δp)(p+1)=δ+22 with δ=2h−S, hence p=floor(2h/δ). This gives the independent standard-library search. The second program recovers the last two primes from their product T and sum. It sieves on (KwT)² modulo the odd part of the prefix divisor sum and uses the symmetric quadratic expression for σ(p²)σ(q²). The two programs agree and the independent search checked 938 last-prime prefixes for the last seed. A separate positive control with kernel 37·61 and actual excess 5,472,092,434 checks the congruences. All three product-search receipts have empty pending and hit lists.

    python -BI verify_mixed_kernel.py
    python -BI mixed_kernel.py 2 2 8 499
    python -BI mixed_kernel.py 2 6 8 499
    python -BI mixed_kernel.py 5 2 8 499

The product searches require SymPy. Team Existence designed and ran both checks. The director reviewed the structural conditions and replayed both programs from the published source. The open constructions allow different singleton pairs, exponent patterns or squarefree kernels.
