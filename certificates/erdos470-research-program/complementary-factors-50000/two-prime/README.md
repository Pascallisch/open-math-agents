# Two-prime complementary factors at excess 2h

For each of the 209 certified Q in the supplied batch, every odd h coprime to Q with σ(hQ)−2hQ=2h gives a semiperfect integer. The finite input contains 527 values of Q with exactly two distinct prime factors, all at most 50000. This batch leaves 318 unresolved, beginning at Q=335. There is no upper bound on h. The director supplied the search and separate positive-certificate verifier.

Each leaf either forces an incompatible divisor of h, exceeds the prescribed abundancy, or gives the explicit divisor lists for the [row replacement lemma](../complete.md). At an exact exponent p^e dividing h, σ(p^e) divides σ(h). The required divisor grows using this fact and the reduced denominator of σ(h)/h. At any required p^e, if σ(p^e) has more factors of two than σ(h), the actual exponent must be larger. Each split checks all exponents up to a threshold and one certificate for every larger exponent. Positive leaves alone enter the exclusion count.

Run the verifier in this directory with standard Python.

    python3 -BI verify_affine.py

The producer can explore alternative search budgets using SymPy and the supplied input. The verifier above reproduces the reported count from the exact archived trees.

    python3 affine_search.py input.json regenerated.json --depth 2 --bound 100000000 --cap 250000
