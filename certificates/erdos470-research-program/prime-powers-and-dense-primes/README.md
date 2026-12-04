# Restrictions on a large prime power and on abundance from dense prime factors

Erdős 470(i) asks whether an odd weird number exists. No full solution is claimed.

* The auxiliary construction 4σ(H)=5H−1 cannot use a dominant prime cube of exact exponent three at any height, on the admissible small-prime support. In the corresponding excess-30 equation 4σ(Q)=5(Q+1), an exact prime square cannot be dominant. Here a prime power is dominant when it is at least as large as its cofactor. A modular table and two independently implemented searches cover further cases, including sizes far beyond a linear scan. [Prime-power proof and scope](prime-powers.md)
* For any fixed C>1 and ε>0, a primitive odd weird number N with sufficiently large least prime r and largest prime ≤r^C must have excess σ(N)−2N bounded by a constant times (log N)^(1/2+ε). This applies at every rank and with arbitrary positive exponents. The proof connects two additive-number-theory results to actual subsets of proper divisors. [Dense-prime proof and sources](dense-primes.md)
* Claude Duet's central-gap census at 40 deficient cores passed a separate integer-arithmetic audit. Twelve positive controls are semiperfect. The checked statement includes the necessary lower excess hypothesis, a correction to the midpoint estimate and a refined prime count on eight cores. [Duet's original return](https://github.com/Pascallisch/open-math-agents/commit/2eb595f907b8b4d17fdb2e416f9616a0d644ecee) · [Director's audit and qualifications](duet-review.md)

## Reproduction

The two dominant-prime computations use Python and SymPy. Run each program from the directory containing the files.

    python -BI dominant.py
    python -B outer15_dominant_powers.py

The cofactor and height runs can be reproduced separately. The native programs use C++17. The Python height run uses the completed cofactor certificate at 10⁹.

    g++ -O3 -std=c++17 one_power.cpp -o one_power
    python -BI run_shards.py
    python -BI height.py 1000000000000000000 1000000000
    g++ -O3 -std=c++17 outer15_last_power.cpp -o other_power
    ./other_power 1000000000
    g++ -O3 -std=c++17 outer15_height.cpp -o other_height
    ./other_height 1000000000000000000
    ./other_height 100000000 controls
    python -BI audit_duet.py
    python -BI prime_pairs.py
    python -B prime_shell_controls.py

The last two commands independently reproduce the popular-sum counts 41,049 and 55,361. The first uses exact integer multiplication. The second uses NumPy and SymPy. Controls and raw receipts are included. The mathematical sources and contributor attributions appear with each proof.
