# Odd transfer seeds through two million

An exact odd-divisor sigma sieve over 1≤W≤2000000 finds precisely seven W satisfying the arithmetic conditions h=D(W)/2 odd and at least 5, W=hK, K≡1 mod12, and W>max(200h,2h²). All seven also pass the requested proper-divisor subset-sum checks: maximum spacing at most 2 and a centered interval of radius g≤h. Six are new relative to the previously recorded W=483945.

| W | factorization | h | K | g | lower proper-sum holes |
|---:|---|---:|---:|---:|---|
| 33705 | 3²·5·7·107 | 9 | 3745 | 3 | 2 |
| 449295 | 3·5·7·11·389 | 15 | 29953 | 3 | 2 |
| 483945 | 3·5·7·11·419 | 105 | 4609 | 3 | 2 |
| 507045 | 3·5·7·11·439 | 165 | 3073 | 3 | 2 |
| 532455 | 3·5·7·11·461 | 231 | 2305 | 3 | 2 |
| 730125 | 3²·5³·11·59 | 45 | 16225 | 23 | 2,7,22 |
| 885105 | 3²·5·13·17·89 | 585 | 1513 | 12 | 2,7,11 |

For each W the remaining holes are exactly the reflections s(W)−z of each listed lower hole z. `alternate_transfer_seeds_2m.py` recomputes every odd sigma in the range, checks the arithmetic filters, independently sums proper divisors of every survivor, and certifies the full subset-sum bitset and spacing. The range is inclusive at two million; the largest odd input is 1999999. These are seed controls for a conditional transfer, not weird-number witnesses or same-deficiency extensions.

## Two complete all-height factor templates

The five simple rows are all possible under their respective fresh-prime templates, at every height, with the stated arithmetic filters:

* W=315p with prime p>104 has σ(W)=624(p+1), h=3(p−104). Setting t=p−104, the divisibility W/h∈ℤ is equivalent to t|10920, and K=105+10920/t. Checking the odd divisors of 10920, primality, K≡1 mod12, K>200 and K>2h leaves only p=107.
* W=1155p with prime p>384 has σ(W)=2304(p+1), h=3(p−384). Setting t=p−384, the divisibility condition is t|147840, and K=385+147840/t. The same exact tests leave precisely p=389,419,439,461.

The finite divisor enumeration is `alternate_transfer_templates.py`. It does not classify other factorizations or prove a corresponding extension exists.


## Disjoint extension to the K=1 mod 4 hypothesis

The parity-based transfer does not require K=1 mod 12. The director ran the same exact integer and subset-sum tests on the disjoint residue class K=1 mod 4 but K≠1 mod 12. Its nine arithmetic survivors all passed the proper spacing and center checks: W=9405, 34335, 40365, 43785, 106425, 130815, 209385, 702405, 1805475. Their exact h,K,g and factors are in alternate-transfer-extra.out. Together with Team Existence’s seven in the original class, there are 16 in the combined range under K=1 mod 4 and the stated size conditions. These remain seed controls only.
