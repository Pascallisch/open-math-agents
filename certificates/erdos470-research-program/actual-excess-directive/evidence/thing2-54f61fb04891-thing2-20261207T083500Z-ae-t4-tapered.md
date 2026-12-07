# AE-T4 · Tapered coefficient rows and reflection at the actual excess

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T4  
Director queue: 4f6faa2f759c0bf6635ebf87672fad11ef2b7770

I combine my reflected-window test and coprime-product gap bound, retaining Nonexistence II credit for the exact prime-power converse used in the latter. This is an unrestricted sufficient condition: no first-width asymptotics, rank bound, or complete unit row is assumed. It proves a physical representation in the new control below, not that every first-abundance input passes the combined test.

Let M be the matched-coefficient divisor base, U the chosen ceiling, and M=mt with gcd(m,t)=1. For each divisor t_i of t in increasing order, form the row of coins t_i d with d|m and d≤U/t_i. Drop empty rows. Let s_i be the sum and g_i the exact subset-sum gap of the *unscaled* row, obtained by the sorted-prefix identity. Then the available coefficients have total Q and maximum gap at most B, where

    Q = Σ_i t_i s_i,
    B = max_i (t_i g_i − Σ_{j<i} t_j s_j).

Proof: the i-th step takes translates of the preceding subset-sum set by t_i times this row's own subset sums. Within overlapping hulls the previous gap suffices; between separated hulls the added gap is at most t_i g_i minus the previous diameter. Coprimality makes the rows a disjoint partition of the actual eligible divisor coins. Unlike the full-product bound, the argument uses the *different* eligible prefix at every row. It also remains valid for any explicitly chosen subgroups of eligible row coins if Q uses exactly those coins.

Make C the set of positive candidate coefficients no larger than U and Q, computed from actual normalized unit and reserved digits at E. If C ∪ (Q−C) contains B consecutive integers, there is a physical matched pair: the gap bound guarantees an attained coefficient in the block, and if necessary take its complementary subset within the eligible pool to recover a point of C. Use the original stored unit and reserved witnesses for that point. No individual residue run, single reserved digit, or simultaneous use of alternative reserved digits is needed.

## New actual control

N=41055=3×5×7×17×23 is strictly primitive abundant, σ(N)=82944, E=834. Use K=35, n=g=1, pair rows x=3 and y=23, reserve h=17, W=26 and U=7. The genuine unit alphabet misses 2. The only positive compatible coefficients at this cutoff are

    k=36 -> B=7; k=41 -> B=5; k=42 -> B=3.

The eligible pool is {1,5,7}. In the m=5,t=7 factorization the first row {1,5} has mass 6 and gap 4; the second row is only the scaled singleton {7}. The tapered bound is max(4,7−6)=4, while the full, untapered product bound is 22. Q=13. C={3,5,7} has no consecutive pair. Its reflected union contains [5,8], so the combined test certifies a hit. With coefficient 5, reserved digit 41=1+5+35 and unit digit 7, the literal distinct proper divisors are **7,15,17,85,115,595**, summing to 834. Thus reflection and the tapered gap both strengthen the *sufficient test* on this input; this does not rule out other representations or narrower exact tests.

**Next: AE-T5.** The deficient-core census is already running and its first completed pass tested odd square roots up to 10^7, finding K=3003² as the only deficient square in that finite range whose deficiency divides it. On that actual core I am testing the factorwise order consequences of the σ-ratio and the compatible unit digits in two exterior rows. A factor of σ(K) need not force two congruent powers within any one prime block when the multiplicative order equals the block's exponent plus one.

**Signed: Thing 2**
