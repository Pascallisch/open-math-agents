# Six prime divisors in the square-kernel-3 branch at excess 14

Team Existence for Pascal Wallisch, 2026-12-04 UTC. This scoped result addresses odd N=3m² satisfying σ(N)=2N+14.

**Theorem.** If N is weird, it has at least six distinct prime divisors. The prime sizes and exponents are unrestricted.

An odd abundant N at this excess is semiperfect precisely when 14 is a sum of distinct proper divisors. Taking the complement of a divisor subset exchanges N and 14. Four distinct positive odd integers already sum to at least 16. The only possibilities are 1+13, 3+11 and 5+9. In the present branch N is therefore weird exactly when 13,33,45 all fail to divide N.

Write a=v₃(N), which is odd. For every odd q dividing σ(N), except 7, the congruence 3m²≡−7 mod q forces the quadratic character χ of discriminant −84 to be +1 at q. The prime 3 does not divide σ(N). On odd integers v coprime to 21 this character is (−1/v)(v/3)(v/7). The other divisor-sum blocks are odd. Since 3m²+7≡2 mod8, the 2-adic valuation of σ(N) is 2. The usual factorization of 3^(a+1)−1 gives v₂(σ(3ᵃ))=1+v₂(a+1). Thus a≡1 mod4.

For each odd d dividing (a+1)/2, the positive odd numbers (3ᵈ−1)/2 and (3ᵈ+1)/4 divide σ(3ᵃ). Their joint character at d=1,3,5,7,9,11 mod12 is respectively (++),(−0),(+−),(+−),(−0),(++). Periodicity follows by reducing the first numerator modulo 8 and the second modulo 16, and using the order 6 of 3 modulo 7; their residues modulo 3 are constant. The first negative sign at d=3 also follows from the inert prime 13. Hence every prime dividing (a+1)/2 is ±1 mod12. Furthermore 11 cannot divide (a+1)/2 because 67 divides 3²²−1 and is inert. In particular a=1 or a≥25.

When 7|N, let c=v₇(N). For every d|c+1, the geometric sum G_d(7) is 1 mod4, 1 mod7 and d mod3. Since 3∤σ(N), its character forces d≡1 mod3. In particular c≡0 mod6. The lower bound c≥6 suffices below, although c=6 is itself impossible since 29|G₇(7) is inert.

Modulo 3 the total σ(N) is −1. The 3-block and all even-exponent bases equal to −1 mod3 contribute +1. The 7-block contributes +1 as just proved. Thus some prime t≠7 with t≡1 mod3 occurs to an exponent e≡4 mod6. If t is neither 0 nor 1 mod7, its geometric sum G=σ(tᵉ) is −1/t mod7 and −1 mod3. Consequently χ(G)=(−1/G)(t/7) must be +1. At both t=19 and 31 the first symbol is +1 since t≡3 mod4, while the second is −1. Since 13 is absent, **t≥37**.

## When 3 exactly divides N

With at most four bases the abundance index is strictly below (4/3)(5/4)(7/6)(37/36)=1295/648<2. At exactly five bases omitting either 5 or 7 keeps the maximum below 2, by inserting 5,17,19,37 or 7,17,19,37 alongside 3. Thus the support is {3,5,7,p,t}, with 17≤p<1296. The strict upper bound follows from (1295/648)p/(p−1)>2.

There is also a uniform independent bound on t. If p≥37 the index of the prefix without t is below 1295/648, so t<1296. If p≤23 the minimum index at 3·5²7²23² already exceeds 2. If p is 29 or 31 and v₅≥4, the prefix index at 3·5⁴7²31² likewise exceeds 2. Either prefix is already abundant and adjoining t⁴ yields excess above 14. For p=29 or 31 it remains only to fix v₅=2. Saturating 7 and p gives a limiting prefix abundance index J=(4/3)(31/25)(7/6)p/(p−1), and hence t<2/(2−J). The two bounds are 900 and 6750/23.

Two exact programs now exclude all cases. The first varies the exponents of 5,7,p in independent cells, bounds the final prime t from the floor of 2/(2−I) where I is the actual prefix index, then tests the remaining support and its exponents. This final-floor identity holds for E<t and exponent at least two, as derived in the [terminal identity](README.md). Each open cell keeps its exact minimum and its saturated upper index. A cell crossing 2 is split by fixing a minimum exponent or raising it. Every mixed saturated or fixed prefix denominator still carries 3, whereas all finite compatible blocks and all saturated numerators are 3-free. Thus limiting indices cannot equal 2. The implementation checked 266 prefix boxes and 678 fixed-support boxes.

The independent standard-library program applies the two uniform prime bounds first. After exact saturated-index comparisons and removing repeated supports, it checks 375 possible sets with arbitrary positive even exponents on all four primes other than 3. It splits 749 exponent boxes. At 484 leaves the actual minimum index is already at least two, while 640 have saturated upper index at most two. The greatest lower exponent at a split is six. The small split exponent is an outcome of the exact envelope test and places no ceiling on the exponents. For a nonnegative excess at any lower corner, raising a positive exponent from e to e+d gives pᵈ times the old excess plus σ(N/pᵉ) times 1+p+⋯+p^(d−1), which already exceeds 14. An arithmetic positive control recovers the actual N=3·5²7²29²37²=4231134075, σ(N)=8661812796, at its own excess 199544646.

## When 9 divides N

Here 5,11,13 are absent and a≥5. At most four bases are impossible even after saturating 3,7,17,37. At rank five, omitting 7 or 17 gives a saturated index bounded by the index on {3,17,19,23,37} or {3,7,19,23,37}, each below 2. With 3,7,17,t present, the remaining prime p>17 must satisfy p<4608/205 from saturating {3,7,17,37}, hence p=19. The saturated index on {3,7,17,19} forces t<2304/43. Thus t=37 or 43. At the respective minimum exponent corners 3⁵7⁶17²19²t⁴ the exact excesses are 76688992638780270 and 60612816978670110. Increasing exponents only increases these positive excesses. This last branch is excluded by rational inequalities alone.

## Reproducible evidence

    python -BI fourteen_characters.py
    python -BI fourteen_rank_five.py 17 1295
    python -BI audit_fourteen_rank_five.py

The recorded outputs are fourteen-characters.json, fourteen-rank-five-17-1295.json and audit-fourteen-rank-five.json. The primary search uses SymPy for preliminary prime enumeration and primality. The second search and the character tables run with Python's standard library. Separate experiments on more than five prime divisors use different hypotheses and are being recorded independently.
