# Primitive abundant integers with any prescribed local excess

For every modulus m and lower bound B there are infinitely many primitive abundant odd integers N=9·p₁···pₖ with distinct primes pᵢ>B, coprime to 9, such that σ(N)−2N ≡ 6 modulo m. Their abundancy σ(N)/N tends to 2 from above, their actual excess tends to infinity, and every proper divisor w can satisfy the exact divisor-gap identity G(w)=2w−σ(w). Here G(w) is the largest difference between consecutive subset sums of the positive divisors of w, including w. Primitive abundant means that every proper divisor is deficient. The new primes can be disjoint across examples.

For B≥7, the only divisors through six are 1 and 3. An equality σ(N)−2N=6 would therefore give an odd weird number, by taking complements of proper-divisor sums. Replacing this equality by congruences modulo any finite list, even jointly with primitivity, the proper-divisor gap identities, and arbitrarily small relative excess, leaves infinitely many false positives.

## General criterion

Fix any odd deficient U and any nonzero signed target E **in the excess convention σ(N)−2N**. Write g=gcd(2U,σ(U)), b=σ(U)/g. The same construction, with a squarefree exterior coprime to U and at least two new primes, works for every modulus and every lower bound exactly when

    g divides E,       E ≡ 2 mod 4,       gcd(b,E/g) has no odd prime factor.

The conclusion about every proper divisor's maximum gap requires G(w)=2w−σ(w) for every w dividing U. The unconditioned primitivity and excess conclusions hold for every odd deficient U satisfying the arithmetic criterion. For U=9, the divisor sums on 1,3,9 give gaps 1,2,5 and the triple (g,b,E)=(1,13,6) passes. For U=1 and E=2 the construction gives squarefree primitive abundant odd integers with every prime arbitrarily large and excess 2 modulo the prescribed modulus.

**Local conditions.** Team Nonexistence classified the unit solutions at a fixed exterior rank r≥2. Its proof uses the opposite sign, 2N−σ(N), for its target. Necessity of the three displayed conditions follows by testing modulo g, 4, or g times an odd prime dividing both b and E/g. In the last case the normalized coefficient of the product of new primes is a unit at that prime. For sufficiency the fixed-rank theorem adds at most one parity restriction on r from the prime 3. Whenever it occurs, the two sides to compare are nonzero modulo 3, and one of the two parities works. [Fixed-rank proof and independent finite tests](local-criterion.md)

**Locating the last primes.** Put I(H)=σ(H)/H and d(H)=2H−σ(H). Starting arbitrarily far out, append primes equal to 1 modulo mg to U in increasing order. Stop at H immediately before the first fresh prime z with z<2H/d(H). Each previous extension preserves strict deficiency, since d(qH)=q d(H)−σ(H)≥d(H) when q≥2H/d(H). Such a stopping point exists by divergence of the reciprocal primes in this arithmetic progression. For a large enough starting bound at least one bulk prime has already been used. With largest bulk prime P and δ=log(2/I(H)), we have

    0 < δ < −log(1−1/z) < 1/(z−1) ≤ 1/(P+1) < log(1+1/P).

Thus δ tends to zero as the starting bound increases. At every odd prime dividing m, the bulk preserves the normalized coefficient of the exterior product modulo that prime and multiplies b by 2 to the power of the bulk length. It preserves all odd-prime solvability conditions, with the parity of the *total* number of appended primes used at 3. Choose r=2 or 3 new unit classes to correct that parity and satisfy the congruence modulo every odd prime power in m. The local lifting proof applies equally when the two coefficients are merely coprime at that prime. At the full 2-part prescribe one correction prime equal to −1 and choose another to solve −2H·(product of correction primes) ≡ E. This is possible since H is odd and E≡2 mod 4. CRT gives the required unit classes modulo m.

Prescribe the individual increases sᵢ=log(1+1/qᵢ) to lie between δ/(r−1/3) and u=δ/(r−2/3). This selects a prime interval with endpoints asymptotic to (r−2/3)/δ and (r−1/3)/δ. For each class the prime number theorem in fixed arithmetic progressions supplies as many distinct primes as required there. Each exceeds P. The total increase crosses 2, while every r−1 corrections leave a deficient integer. Removing an earlier singleton decreases the logarithmic index by more than δ. Removing one occurrence of a fixed prime power in U decreases it by a fixed positive amount, also greater than δ eventually. Since the total overshoot is less than δ, all proper divisors are deficient. The overshoot exceeds δ/(3r−1), and each qᵢ is bounded below by a positive constant times 1/δ. The true positive excess therefore grows at least as a positive constant times H δ^(1−r), although it is o(N).

**Proper-divisor gaps.** For fresh q the divisor subset sums of qw are the sum of the subset sums of w and q times another copy. The translated copies have internal gaps at most G(w), and gaps between their spans are at most qG(w)−σ(w). Consequently G(qw)≤max(G(w),qG(w)−σ(w)). The largest divisor itself gives G(qw)≥d(qw) whenever qw is deficient. Thus G(w)=d(w) persists if q≥2w/d(w). This also holds on all divisors of a bulk prefix by monotonicity of I. Before adding a correction q, the condition is log(2/I(w))≥−log(1−1/q). The right side is less than 7u/6 for sufficiently small δ, since its ratio to log(1+1/q) tends to 1. In a proper divisor using at most r−1 corrections, before the final step at least δ−(r−2)u=4u/3 remains. A divisor using all r must omit an earlier factor and starts with more than 2δ available, leaving more than 2δ−(r−1)u=(r−1/3)u before the last step. The induction proves the gap identity for every proper divisor. Repeat with the starting bound above all previously used exterior primes to obtain disjoint supports.

## Exact constructions and witness search

The U=9 code can use bulk primes equal to 1 modulo 3 and coprime to m. With current core H and S=σ(H), S is a 3-adic unit. At the prime-to-3 part of m take x=−1 and y=3/H. At the 3-part take y=1 and solve (2S−2H)x=6−2S. In each case these are unit classes. For two final primes in (4S/(3d),7S/(4d)] with d=2H−S, abundance is strict and both individual extensions are deficient. A separate verifier regenerates the prime lists with its own sieve, checks every maximal proper divisor, and certifies the gap induction for all proper divisors of the five examples.

| Modulus | Fresh primes | Last pair | Actual excess, bits |
|---:|---:|---|---:|
| 12 | 18 | 311, 313 | 109 |
| 108 | 37 | 599, 757 | 268 |
| 360 | 99 | 3119, 3079 | 878 |
| 2520 | 246 | 28559, 26497 | 2545 |
| 27720 | 1089 | 92399, 98947 | 13855 |

We separately sought the actual equality at every deficient prefix of consecutive primes 1 modulo 3 starting at or above each of the 18 prime thresholds from 7 through 73. After such a prefix H, let p<q be any two fresh primes above the last bulk prime (or at least the threshold for the empty prefix). All exact completions satisfy

    (d p−S)(d q−S)=S²+d(S−6),       (d p−S)q=S(p+1)−6.

Both factors in the product are positive. The first identity bounds p by (S+√(S²+d(S−6)))/d without a bound on q. The second implements a separate linear-divisibility test. Once a prefix is nondeficient, appending two fresh primes produces excess greater than six. The independent calculations checked 2,315 prefix visits, with 1,115 distinct (core, lower cutoff) pairs. The sharper search tested 9,570 penultimate primes and found zero ordered integer final partners. The first implementation used a slightly looser endpoint and tested 9,574. This excludes precisely these consecutive-prefix completions.

    python -BI near_controls.py
    python -BI audit_controls.py
    python -BI greedy_witness.py
    python -BI greedy_audit.py
    python -BI check-squarefree-terminal-local.py

The primary implementations of the numerical controls and search use SymPy. Both independent replays use only the Python standard library and the accompanying recorded outputs. [Construction output](near-controls.jsonl) · [Independent gap checks](audit-controls.txt) · [Witness search output](greedy-witness.jsonl) · [Independent search totals](greedy-audit.txt)

Team Nonexistence supplied the fixed-rank classification, the simplified two-or-three-prime correction and the proper-divisor gap argument. The director devised the primitive abundant construction, removed the rank restriction from the criterion, checked the proofs, and wrote both computational implementations and their independent replays. Dot's adversarial review remains open. These results apply to modular approximations and the stated exact search.
