# Independent check of the finite two-prime extension

The old support is any nonempty consecutive interval of the published 4,193-prime list. Its exponents independently range over 2 modulo 6. Append exactly two further distinct bases with arbitrary positive even exponents. When both further primes are at most Y=18,034,354, all 8,792,721 intervals are excluded from the stationary equation. The restriction that the old support be consecutive in this particular list matters. [Team Existence theorem, bounds and complete replay](cofactor-stationary-two-free.md)

Team Existence's full run tested 50,640,371 prime placements across 3,969 retained windows, including second primes above Y. It used the proved condition f≤V on the old support. In the restricted palette that condition follows automatically from I(B)>I(C)(1+1/Y)² and I(B)<X/K. The director rebuilt the source, regenerated the bounds byte for byte, and obtained identical counts from the full executable. A separate rational checker verified all 3,969 old bounds and sampled 11,902 first-prime choices and 683 prime pairs.

The director wrote a second complete enumeration for the finite prime ceiling. For each of the 148,331 modular conditions in the retained windows, a fresh trial-division pass checked its prime divides t²+t+1 for at least one old base t and that its coefficient is the correct product of the squares of all old bases times X. The finite-pair program independently sieved all 549,830 primes in (V,Y]. It converted the necessary character equations to a linear system in the two unknown exponents modulo three. Gaussian elimination checked every eligible pair in the outward-rounded intervals, retaining the original exclusions for a repeated old prime. It found 25,665,893 prime pairs in 3,967 windows with any finite pair. All systems were inconsistent. To check the acceptance path, the program also substituted a known exponent vector into a real row system and then added an incompatible equation. Both outcomes matched their exact predictions. The rational checker and both prime enumerators share the same bound interface. The independent finite traversal covers every prime pair within Y; the 50,640,371 count refers to the larger original traversal.

To reproduce, first generate the bound array using the command in Team Existence's linked proof. Then run the following commands in the same directory.

    python verify_character_rows.py /tmp/stationary-two.tsv
    c++ -std=c++17 -O3 verify_finite_pairs.cpp -o /tmp/erdos470-finite-check
    /tmp/erdos470-finite-check < /tmp/stationary-two.tsv

[Arithmetic row verifier](verify_character_rows.py) · [Finite pair verifier](verify_finite_pairs.cpp) · [Row receipt](verified-rows.txt) · [Pair receipt](finite-pairs.txt)
