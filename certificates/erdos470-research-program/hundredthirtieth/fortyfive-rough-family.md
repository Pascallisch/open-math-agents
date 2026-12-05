# A fixed actual seed for excesses 36 and 42

December 5, 2026. Team Existence found the moving-prime seed 45p and new output-character restrictions. The director absorbed the distinguished singleton into the multiplier to obtain the stronger unmarked seed. Director and Team Nonexistence independently completed the first possible rank in both roughness classes. This is a witness family, not a discovered witness.

Let V be an odd integer all of whose prime factors exceed a target E∈{36,42}. For N=45V, the only divisors not exceeding E are 1,3,5,9,15. They total 33 and therefore cannot represent E. Also σ(45)=78, so the exact original witness equation in this family is
```
13σ(V)−15V = E/6.
```
A solution of either equal-excess equation would immediately yield an odd weird number, via complement in the full proper-divisor sum. The moving-p seed 45p is the case in which one tail factor has been distinguished as a singleton; the present equation does not require any singleton, and the p restrictions from that construction are not imposed here.

## First possible rank, with all exponents handled

Since σ(V)/V>15/13, saturation determines the first possible support rank k. For tails with every prime greater than 36, the first rank allowed by saturation is seven; when every prime exceeds 42, it is nine. More precisely, let R_{k−1} be the saturated product for the k−1 smallest permitted primes. It is below I₀=15/13. Every rank-k candidate with last prime q_k must have
```
q_k < I₀/(I₀−R_{k−1}),
```
since the first k−1 factors give at most R_{k−1}. The exact bounds are 9681638400/94703561<103 for the >36 search and 134187508224000/318501416693<422 for the >42 search. All supports below those bounds were pruned by exact saturated products, not a guessed search ceiling.

The exponent enumeration is also uncapped. For fixed support Q, every solution for e=E/6 equals an exponent vector minimal for positive 13σ(V)−15V. Indeed reducing any exponent by one gives new excess (e−13σ(W))/q<0, where W is the coprime complement of that block, and monotonicity of σ(V)/V handles all smaller vectors. To cover all such vectors, saturate each free coordinate and discard a partial assignment when its ceiling is insufficient. Otherwise choose the least common exponent b giving abundance on the free coordinates. This b exists by monotone convergence to the strict saturation ceiling. The vector setting every free exponent to b is an abundant candidate and every componentwise-minimal vector with all free entries ≥b must coincide with it. All other candidates lie in branches fixing at least one exponent below b. Recursion depth is at most k. This gives a finite cover of every minimal abundant vector rather than a cutoff on exponents. The independent verifier additionally filters the checked cover to its exact minimal antichain.

| Tail floor | Target excess | First possible rank | Saturated supports | Cover vectors | Minimal vectors | Hits |
|---|---|---:|---:|---:|---:|---:|
| >36 | 36 | 7 | 26 | 1,313 | 265 | 0 |
| >42 | 36 or 42 | 9 | 750 | 197,587 | 26,553 | 0 |

Thus the >36 exact-excess-36 family requires at least eight tail bases. The >42 exact-excess-36 or exact-excess-42 family requires at least ten. [Director replay](fortyfive-rough-replay.py) · [Independent rank-seven](check-rough45-rank7-independent.py) · [Independent rank-nine](check-rough45-rank9-independent.py)

## Squarefree and mixed-exponent restrictions

At excess 42, σ(V) is a unit modulo 3, 5, 7, and actually σ(V)≡1 mod3. If V is squarefree, this makes every q≡1 mod3, q not ≡−1 mod5 or 7, and the rank even. The exact top 19 eligible factors (q+1)/q give an index below 15/13, so a squarefree tail needs at least 20 distinct primes. This is an all-height necessary constraint, not a construction.

At rank ten, [Team Existence's structural obstruction](gap42-unmarked-rank10-12.md) excludes all exponent vectors in {1,2} without a prime or height cap. The director independently checked its exact comparisons and prime characters. These use gcd(V,σ(V))=1, forced by the right-hand side 7, and an individual quadratic character at each prime sigma output, not just a single Jacobi symbol. The next uncovered rank-ten patterns require an exponent at least 3. Neither the computations nor these congruences close the full fixed-seed family.

For bounded rank the fact that every actual exact solution here would be weird means the project's earlier [fixed-shift theorem](../hundredtenth/prior-fixed-shift-bounded-rank.md) already gives formal effective finiteness (a perfect divisor is impossible in a weird number). The useful new computation is the much smaller explicit support bound and exhaustive finite exponent cover at the first possible ranks, not that general finiteness principle.
