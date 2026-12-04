# The reduced Mordell parameters of a least odd weird number

If an odd weird number exists, take the least one N. Let D=gcd(2N,σ(N)), A=2N/D, B=σ(N)/D and δ=B−A. Write c for cubefree part and s for squarefree part. Then

    δ c(A)²s(B)³ > 1000   and   δ c(B)²s(A)³ > 1000.

There is no bound on the excess E=σ(N)−2N, the size of N, or its prime factorization. The larger parameter bound of ten million in the [companion result](README.md) holds under its stated excess or integral-scale hypothesis. Both parameters may exceed the bounds simultaneously.

Every proper divisor of a least odd weird number is deficient. Indeed, a smaller odd abundant divisor is semiperfect by minimality, and a perfect divisor equals the sum of all its proper divisors. Scaling either representation by the quotient gives proper divisors representing N. For each full prime-power block p^e of N, the strict deficiency of N/p now forces

    j(σ(p^e)−1) < 2b,   where σ(N)/N = (2b+j)/b in lowest terms.

To see this, the abundancy of N/p is that of N times (1−1/σ(p^e)). In particular every p^e is less than 2b/j. For each fixed slope the candidate set is finite because N divides the least common multiple of the positive integers below 2b/j. Bennett and Ghadermarzi's complete tables give only finitely many slopes in any one tabulated parameter window, as each positive point determines j/b=2|k|/min(X³,Y²). Conversely, the reduced pair of any prospective counterexample generates an integral point as shown in the companion proof.

For 0<|k|≤1000 the two signed tables give 967 positive-coordinate entries and exactly 921 distinct slopes. The director first tested whether distinct proper divisors of b sum to j, in which case scaling by N/b represents E. An even denominator cannot divide an odd integer. At b=1 the prime-block bound is impossible. For other slopes, choosing a full block from a required denominator prime updates the remaining abundancy by multiplying by p^e/σ(p^e). A remaining reduced denominator must divide the unchosen cofactor. The block bound gives all possible exponents, and residual index one forces the remaining cofactor to be one. When the chosen blocks multiply to n and the reduced residual denominator is v, lcm(b,nv) divides N. For any d dividing lcm(b,nv)/b, an omission of j·d among the proper divisors of b·d therefore certifies all completions by scaling. Three slopes needed this last refinement. They closed after 14, 6 and 25 search nodes. All four explicit terminal numbers found in the initial traversal have direct omission certificates.

Team Nonexistence independently rebuilt the signed point list and worked with lower bounds on the necessary input blocks, the full divisor sums of assigned blocks, and the exact exponent of two in the numerator. Its entire calculation took 491 branching states and left zero open slopes. The reconciliation checks every point, ratio, terminal certificate and exceptional slope against both records. The result is a uniform test on primitive candidates. It leaves both unbounded Mordell parameters open. [Reconciliation receipt](primitive-check.txt)

From the directory of the companion release use the first positive and negative source PDFs and adjacent text files as in its reproduction instructions, then run the commands below. The first command writes a new file and preserves any existing result.

    python primitive_inverse.py /tmp/e470-scout-mordell 1000 2000 /tmp/erdos470-director-1000.jsonl
    cmp /tmp/erdos470-director-1000.jsonl primitive1000.jsonl
    python forced_scale.py
    python audit_mordell_primitive_window.py 0 1000 /tmp/erdos470-independent-1000.json
    cmp /tmp/erdos470-independent-1000.json mordell-primitive-window-1000.json
    python check_primitive.py

The complete integral points are prior work of Bennett and Ghadermarzi. The literature scout brought these tables into the project. The director and Team Nonexistence developed and verified the primitive inversion. Independent external referee review has been requested for this research program.
