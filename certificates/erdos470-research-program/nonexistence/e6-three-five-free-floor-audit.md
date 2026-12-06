# C47 3,5-free excess-six floor: audit

For odd N with σ(N)=2(N+3), 3∤N forces 3∤σ(N). Hence input primes −1 mod 3 have even exponents; input primes 1 mod 3 have exponents not 2 mod 3; and since N≡1 mod 3, σ(N)≡2 mod 3, an odd number of the latter have exponents 1 mod 3. This uses no bound on the number or heights of odd blocks. The exact t-adic and 2-adic leaf ledgers follow from the same identity and LTE.

The ordered-prefix search bounds each completion by the saturated index of the smallest feasible remaining primes at first-power cost. That is a valid relaxation. For N≤N₀=5689522852191527958490586326142521, at most six input primes are ≥10^5. Removing them gives N'≤N₀/10^5 and I(N')>2(1−10^−5)^6>2·0.9999, while the local exponent restrictions survive and global parity may be dropped. This justifies the separate small-prime fallback.

The incoming Python uses exact integers and Fractions for indices, but branch-pruning upper bounds are binary64 with a 10^−12 cushion. The cushion needs a proven rounding bound or an independent rational replay before treating the search as a rigorous certificate. Theorem B is only for input primes below 10^5; the large-prime argument quoted is specific to the smaller N₀ floor.

A separate exact necessary condition: if 7^a||N with 4|(a+1), then σ(7³)=400 divides σ(N), so N≡−3≡22 mod25. In the 3-free class N≡1 mod3, so N≡22 mod75. The reported minimizer N₀ is 21 mod25, hence fails the actual E=6 equation independently of the reported 2-adic failure.
