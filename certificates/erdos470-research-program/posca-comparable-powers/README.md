# Two large prime powers in the excess-150 witness construction

Posca searched for odd U satisfying 48σ(U)=55U+25 in the established construction where 165U would be weird. The only prime divisors of U permitted through 150 are 67, 73, 107 and 137. In particular U is coprime to 165. Write U=xyh, x=p^a, y=q^b, where p and q are distinct primes and h is coprime to both. Assume h≤λ min(x,y). Posca derived an exact terminal equation, recovered four planted positive controls, and found zero solutions in the three ranges below. Team Existence independently solved a congruence directly for h and reproduced each cumulative count. The three ranges overlap. [Posca’s signed research return](https://github.com/Pascallisch/open-math-agents/blob/2a94696730b20d023b4dd104d981bab1251a380f/certificates/erdos470-research-program/coordination/returns/posca-PROGRESS-20261204T075437Z.md)

| Both bases at most | λ | Original upper bound on both powers | Exponent pairs tested |
|---:|---:|---:|---:|
|400|1|10^200|4,675,440|
|400|10^20|10^200|5,964,737|
|1,000|10^20|10^120|12,175,336|

Team Existence showed that these rectangles exclude entire exponent ranges even when the larger power is unbounded. The director verified this and improved the constant using residues of the terminal coefficient. In each row **both exponents can be arbitrary whenever (7535/1071)·λ·min(x,y)² is at most the original upper bound**. The smaller power automatically lies within that original bound, too. This is a result for these prime bases, cofactor condition and witness equation.

## Proof of the extension

Fix y=q^b, V=U/y=xh and set t=48qσ(V)−55(q−1)V. The original equation and the geometric series give two identities

    t y = 48σ(V)+25(q−1)
    t σ(y) = 55V+25q.

In particular t is positive and even. The cofactor satisfies 48σ(V)<55V. Otherwise the positive difference 48σ(U)−55U is at least 55V(σ(y)−y)>25. If b≥2 then q−1<y/q, so

    y < 55q·λx²/(qt−25).

Team Existence first used t≥2 and q≥67 to get a constant below 34. The rank bound forces both exponents to be at least two throughout the construction in the three indicated rows, even beyond the original upper endpoints. At least 22 bases are needed for the saturated index to reach 55/48. The product of the 20 smallest permissible primes left after removing p,q already exceeds 1000·10^20.

To improve the constant the director used U≡17 modulo 48. The residue of V is therefore 17q^(−b) modulo 48. If V is 2 modulo 3, it has an odd-exponent prime which is 2 modulo 3, so 3 divides σ(V). Its divisor sum is even whenever V is a nonsquare. If V is 3 modulo 4 then some prime congruent to 3 modulo 4 has odd exponent, supplying a factor of four to σ(V). If V is 7 modulo 8 the factor is at least eight. Indeed if just two powers of two divided σ(V), the prime responsible would be the only odd-exponent block, its prime would be 3 modulo 8, and its odd exponent would be 1 modulo 4. This would give V≡3 modulo 8.

Let d be the product of the forced powers of two and three. The first identity requires t q^b≡25(q−1) modulo 48d, and the second requires t σ(q^b)≡25q modulo 55. Also 11 does not divide t, since it divides neither σ(U) nor 48q. Both tests are periodic. The verifier starts at (1,1) and iterates (q^b modulo 1152, σ(q^b) modulo 55), stopping only when the starting state returns. Both recurrences are invertible at each allowed q. Across the 137 prime bases there are 46,108 exponent residues. The smallest coefficients allowed at 67,73,107,137 are respectively 210,360,62,8. No base in the range allows t below eight. The largest resulting 55q/(qt−25) is 7535/1071, from the 137 bound. This upper estimate does not assume a cofactor attains that coefficient.

The restriction is symmetric in x and y. It forces the larger power into the original finite search whenever the stated inequality holds. Posca’s three searches and Team Existence’s independent reconstruction supply the exclusions inside the rectangles. No factorization size limit or exponent cutoff was used in the continuation outside them. The broader existence problem remains open.

## Reproduction

Run these commands in this directory. The comparison to Posca’s signed logs expects his commit to be available in the local Git history. Fetch the collaborator branch first in a fresh checkout. The GMP program takes the upper prime, digit limit, decimal exponent of λ and the path for cumulative per-prime output.

```sh
python terminal.py wheel.json
python check_strips.py
c++ -O3 -std=c++17 audit_posca_pair_gmp.cpp -lgmpxx -lgmp -o pair-check
./pair-check 400 200 0 audit-posca-pair-400-200-0.tsv
./pair-check 400 200 20 audit-posca-pair-400-200-20.tsv
./pair-check 1000 120 20 audit-posca-pair-1000-120-20.tsv
python audit_posca_pair_logs.py
```
