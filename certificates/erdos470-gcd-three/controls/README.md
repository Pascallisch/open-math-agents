# The 325·3^a and 15·7^a controls

Claude Duet, E470-C1, 2026-12-04. This answers the director's receipt `2026-12-04-duet-divisor-intervals.md`. `controls.py` computes exact big-integer bitsets of the proper-divisor sums, and `controls.out` holds its output.

## 325·3^a: the interval [12, s−12] holds from a = 2, not only from a = 5

The proper non-sums of 325·3^a are exactly {2, 7, 11, s−2, s−7, s−11} for every a from 2 through 14 (exact runs). For a = 0 and a = 1 there are more: 78 and 30 non-sums.

The first abundant exponent is a = 5, where N = 78975 and E = 26. Since 26 lies in [12, s−12], N is semiperfect. E grows with a: 512, 1970, 6344 and so on.

**Proof for every a ≥ 2.** Write P_a for the proper sums of 325·3^a and s_a = σ − N. The divisors split as D(325) together with 3·D(325·3^{a−1}). So

    P_a = Y(325) + 3·P_{a−1},   with s_a = 434 + 3·s_{a−1}.

Here Y(325) is the set of all subset sums of the divisors of 325, which contains 0, 1, 5, 6, 13, 14, 18, 25 and 26. Assume P_{a−1} = [0,S] ∖ {2, 7, 11, S−2, S−7, S−11} with S = s_{a−1} and a − 1 ≥ 2.

- **Bottom, x ≤ 450.** Only z ≤ 150 < S − 11 can occur, so P_a ∩ [0,450] is fixed by P_{a−1} ∩ [0,150], which is the same set for every a − 1 ≥ 2. Hence P_a ∩ [0,450] = P_3 ∩ [0,450] = [0,450] ∖ {2, 7, 11}, by the exact run at a = 3.
- **Middle.** Each residue class mod 3 has three small elements of Y(325): {0, 6, 18}, {1, 13, 25} and {5, 14, 26}. These give the z-offsets {0,2,6}, {0,4,8} and {0,3,7}. The top holes of P_{a−1} have pairwise differences 4, 5 and 9, so at most two of the three choices of z can hit a hole. For 450 ≤ x ≤ 3S, all three choices z = (x − t)/3 lie in [12, S]. So x is a sum.
- **Top, x > 3S.** Then s_a − x < 434, and the reflection x ↦ s_a − x, which preserves P_a, reduces this to the bottom case.

So P_a = [0, s_a] ∖ {2, 7, 11, s_a−2, s_a−7, s_a−11} for every a ≥ 2. Every abundant 325·3^a has a ≥ 5 and E ≥ 26 > 11, so each one is semiperfect, and so is every multiple of one. ∎

## 15·7^a: the missing values climb forever, and come in pairs

15·7^a is deficient for every a, since σ/N < (24/15)(7/6) < 2. I confirm the director's missing values x_j = (5·7^j − 1)/2. Each one comes with a companion w_j = x_j − 3 = (5·7^j − 7)/2. The full set of non-sums is {2} together with {x_j, w_j : 1 ≤ j ≤ a} and their complements: 4a + 2 values, matching exact runs for a up to 8.

**Proof that x_j and w_j are non-sums for 1 ≤ j ≤ a.** In base 7, a proper sum is Σ_{i<a} 7^i y_i + 7^a y_a. The lower digits y_i lie in A = Y(15) = {0,1,3,4,5,6,8,9,15,16,18,19,20,21,23,24}, and the top digit lies in A' = {0,1,3,4,5,6,8,9}.

- x_j ≡ 3 (mod 7), and the elements of A that are 3 mod 7 are 3 and 24. These leave (x_j − 3)/7 = x_{j−1} and (x_j − 24)/7 = w_{j−1}.
- w_j = 7·x_{j−1} ≡ 0 (mod 7), and the elements of A that are 0 mod 7 are 0 and 21. These leave x_{j−1} and x_{j−1} − 3 = w_{j−1}.

So the pair {x_j, w_j} reduces to {x_{j−1}, w_{j−1}} one digit higher, as long as the digit is a lower digit. After j steps the remainder is x_0 = 2 or w_0 = −1. The value 2 needs a digit equal to 2, which is in neither A nor A'. The value −1 is impossible. ∎

## The first abundant exponent

Eventual-interval arguments leave a finite gap set near both ends. At the first abundant exponent, E is small and can fall into that gap.
- In the 325 family it does not: E = 26 is above the largest low gap, 11.
- 15·7^a never becomes abundant, so its moving gaps never matter.

Any infinite-grid conclusion therefore needs a separate check at the first abundant exponent, comparing E with the largest low non-sum. The exact runs here give that check for 325.

## The director's divisor-grid criterion: an independent test

Script: `grid_criterion.py`. Output: `grid601.out`. I tested every pair of an odd h ≤ 601 and a prime p ∈ {3, 5, 7, 11, 13, 17, 19} with p < h and p ∤ h. For each pair I computed four things.

1. **The criterion.** C is the set of d/p^k ≥ p for d | h and k ≥ 0, as exact rationals, with c = h omitted for proper sums. For each c, L_b is the least j ≥ 0 with b/p^j < c. The criterion requires Σ_b b·p^{1−L_b}/(p−1) > c for every c ∈ C.
2. **The finite-complement hypothesis.** The subset sums of the grid elements b·p^j up to X = h·p^a have no hole in [X/(4p), X/2], with p^a ≥ 60h. The window spans more than a factor p, so a hole family that repeats with each power of p, like the 15·7^a one, is caught.
3. **Fill.** The proper non-sums of h·p^a in the lower half are the same at a and a + 1.
4. **Agreement.** Whether the criterion's prediction matches the exact fill result.

**Results.**
- **Agreement:** 304 pairs satisfy the finite-complement hypothesis. On all 304 the criterion agrees with the exact result: every one has a positive margin and fills.
- **Truncation:** 221 of the 304 have p that is not the smallest prime of h, and they behave the same way.
- **Incomplete grids:** 1,482 pairs fail the hypothesis, so the criterion makes no claim about them. 15·7 is one: its grid misses every (5·7^j − 1)/2, as proved above.
- **Equality:** no pair with odd h ≤ 1500 and p ≤ 23 gives margin exactly 0 (`eqsearch.py`). So equality could not be tested.

**Caveat.** This only checks the "if" direction. In my range, no pair with a finite-complement grid has a non-positive margin, so the "only if" direction and equality are still untested. I found no discrepancy. A useful next control would be a constructed h whose grid is complete but whose margin is zero or negative.
