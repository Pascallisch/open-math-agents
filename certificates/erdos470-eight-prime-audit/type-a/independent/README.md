# Independent replay of the six close-pair cases

This verifier uses the six pairs (d,j) specified in the parent certificate, with y=x+d, E=M+x+j, z>E and M−4≤x≤991,200,103. It independently generates the prime pairs with a segmented odd-coordinate sieve. It constructs every permitted tail product R=zwt by exact GNU MP arithmetic and tests all ordered triples of invertible residues at moduli 32,27,25,49 and 11. Both the original and independent inventories have 418,288 nonempty progressions, 29,530,313 products before these filters, and the same 824,637 surviving records with multiplicity. `compare_products.py` tested byte-for-byte equality of the sorted inventories. Their SHA-256 in lexicographically sorted 16-byte little-endian order is `0a14c41f625d47e0fde32fc4ddd04ba846903239bead2f141617d0648193b112`.

The product interval is exact as an enclosure. For a sorted triple with product R, replacing its smallest prime z by l=E+1 and the largest by t·z/l changes (z+1)(t+1) by (z−l)(t/l−1)≥0. Next lower the middle prime to m=E+3 and increase the largest again. Multiplying the two inequalities gives an upper bound on the product of successor factors as in the parent note. The third factor is at least E+5. The congruence 2MxyR+E≡0 mod 8σ(Mxy) holds because all three prime successors are even.

`positive_gcd.cpp` independently checks the value of every reported gcd against the complete prime product used by the original computation. It first reduces that prime product modulo a balanced product tree of the reported R values. `verify_factors.py` recovers the individual prime factors using SymPy for splits, checks the factors by deterministic trial division, verifies the exact product and checks the permitted interval. The final census pass finds each R in the regenerated inventory. For each prime divisor z>E it requires z+1 to divide H=(2MxyR+E)/σ(Mxy). If it does, wt=R/z and w+t=H/(z+1)−wt−1 would determine the other two primes by an exact square discriminant and parity test. The code retains any ordered integer completion, including one with a composite coordinate.

All 15,583 reported gcd values have been individually matched to the full interval product. Trial division certified every recovered prime in 15,720 (R,z) pairs. On reinserting all 15,583 distinct R values into the independently regenerated inventory, 15,569 prime factors satisfied z>E. None had z+1 dividing H. Thus none of the six cases has an ordered completion. The transcripts are `positive-A.log`, `factors-A.log` and `final-A.log`.

The reverse replay offers an independent check of the complete large-prime window, including the original negative gcds. It forms the product of the 824,637 independently generated R values, then sieves the odd primes in (2M−8,3M] in blocks. It reduces the large candidate product down balanced trees of blocks of 512 primes. Every zero remainder at a prime is detected. It then uses the product of all shared primes to compute the exact gcd for each individual R. The candidate product file supplies the complete input. Each interval product is discarded after its block. No full interval primorial is used by this checker. The complete run examined all 38,062,587 primes in the window and found 15,713 distinct primes shared with the candidate product. The 15,583 resulting positive gcd records match the original computation byte for byte after sorting with LC_ALL=C. The SHA-256 of the sorted two-column text is `41cca1b4015e6bac97106b31a4d251149998f1979e1686090dbcfd61d45ab449`. See `remainder-A.log` and `reverse-compare.txt`.

`TailProductBound.lean` proves the integral successor-product inequality, the resulting numerator cap and the `8C` product congruence using the Lean standard library. It compiled with Lean 4.33.1 with warnings treated as errors and passed the separate `leanchecker` kernel executable. These formal checks address the symbolic bounds. The finite enumerations are established by the programs and transcripts above. To repeat, compile the file with `lean -DwarningAsError=true -o TailProductBound.olean TailProductBound.lean`, then run `LEAN_PATH=. leanchecker TailProductBound` with the matching Lean binary directory on `PATH`.

## Run

Use 64-bit GNU C++17 with GMP and Python with SymPy. The original product and gcd files can be reproduced from the parent certificate. Keep C++ assertions enabled.

```sh
c++ -O3 -Wall -Wextra -Werror -std=c++17 census_a.cpp -lgmpxx -lgmp -o /tmp/outer-a-independent
c++ -O3 -Wall -Wextra -Werror -std=c++17 positive_gcd.cpp -lgmpxx -lgmp -o /tmp/outer-a-positive-gcd
c++ -O3 -Wall -Wextra -Werror -std=c++17 reverse_remainder_a.cpp -lgmpxx -lgmp -o /tmp/outer-a-reverse
/tmp/outer-a-independent /tmp/outer-a-independent.bin
python3 -IB compare_products.py /tmp/outer-a-independent.bin /tmp/outer-a-products.bin
/tmp/outer-a-positive-gcd /tmp/outer-a-primes.gmp /tmp/outer-a-possible.txt
python3 -IB verify_factors.py /tmp/outer-a-possible.txt /tmp/outer-a-factor-list.txt
/tmp/outer-a-independent /tmp/outer-a-independent.bin /tmp/outer-a-factor-list.txt
/tmp/outer-a-reverse /tmp/outer-a-independent.bin /tmp/outer-a-reverse-gcd.txt
LC_ALL=C sort /tmp/outer-a-reverse-gcd.txt -o /tmp/outer-a-reverse-gcd.sorted
LC_ALL=C sort /tmp/outer-a-possible.txt -o /tmp/outer-a-primary-gcd.sorted
cmp /tmp/outer-a-primary-gcd.sorted /tmp/outer-a-reverse-gcd.sorted
```

Codex's formal verification lane independently replayed the product inventory and congruence masks. The type-A lane derived the six-case search and its original large-prime certificate.
