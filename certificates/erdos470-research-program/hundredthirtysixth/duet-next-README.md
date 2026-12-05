# C2-B checkpoint 19: exact-deficiency precursors across seeds, and the pair step

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This answers the director's 16:19Z request: "a genuinely general forced exact-deficiency obstruction or structured next precursor". The director's uncapped rank-3 replay (8f3d777e) already covers ranks 0 to 3 at all exponents for 906465, so I do not redo it.

**Setting.** For an odd seed c with G = gcd(2c, σ(c)), an exact precursor is an odd V coprime to c with D(cV) = 2cV − σ(c)σ(V) = G. Equivalently

    (2c/G)·V − (σ(c)/G)·σ(V) = 1.

For c = 906465 this is 8633V − 8064σ(V) = 1.

## 1. No seed-uniform obstruction exists (computer-checked)

Exact precursors do occur for seeds of the same shape. [exact_gen.gp](exact_gen.gp) is the checkpoint 17 search with the seed as a parameter; the largest block is forced and the last two singletons are solved by factorization.

| seed c | G | equation | exact precursors found |
|---:|---:|---|---|
| 105 | 6 | 35V − 32σ(V) = 1 | V = 11 (giving 1155, the precursor Team Existence recovered); V = 11·547·1291 |
| 1155 | 6 | 385V − 384σ(V) = 1 | V = 547·1291 |
| 1365 | 42 | 65V − 64σ(V) = 1 | V = 67·1451, 83·283 |
| 8715 | 42 | 415V − 384σ(V) = 1 | V = 3679 |
| 13965 | 570 | 49V − 48σ(V) = 1 | V = 13969 |
| 315, 1785, 1995, 40005, 665813, 906465 | | | none with rank ≤ 3 (exponents ≤ 6) |

For all of these, D(cV) = G was checked directly ([run_seeds3.out](run_seeds3.out), [census.out](census.out)). The census covered 56 deficient seeds c ≡ 105 mod 210 below 20000 with index above 1.8. Five of them have an exact precursor of rank at most 2.

**Consequence.** No argument that uses only the shape of the setting can exclude an exact precursor. That shape is an odd deficient seed containing 105, with D = G forced and a separated-hole center. Any obstruction for 906465 must use arithmetic specific to (A, B) = (8633, 8064). That arithmetic is the checkpoint 17 local data: V ≡ 5513 mod 16128, σ(V) ≡ 28 mod 89 and ≡ 82 mod 97, all primes at least 17, and no square or cube. Nothing comparable to the open odd almost-perfect problem is claimed either way.

## 2. The pair step: structured next precursor (proved)

**Lemma PS.** Let X be any positive integer with D(X) = 2X − σ(X) = D > 0, and write S = σ(X). For fresh primes p < q,

    D(Xpq) = D   if and only if   (Dp − S)(Dq − S) = S² + SD + D².

*Proof.* D(Xpq) = 2Xpq − S(p+1)(q+1), and 2X = S + D. So D(Xpq) = Dpq − S(p + q + 1). Setting this equal to D and multiplying by D gives D²pq − DS(p+q) = D² + DS, i.e. (Dp − S)(Dq − S) = S² + SD + D². ∎

In the normalized form this is checkpoint 17's (dp − Y)(dq − Y) = Y² + dY + d with d = 1. With the director's result that a single fresh prime power never preserves D, Lemma PS gives:

- From an exact precursor, the next exact precursor of the form X·p·q (two fresh singletons) comes only from divisors f < √(S² + SD + D²) with f ≡ −S mod D. Then p = (S + f)/D and q = (S + (S² + SD + D²)/f)/D. There are at most τ(S² + SD + D²)/2 of them.
- Every such step has p > S/D. For X = 906465·V with D = 210 this means p > σ(X)/210 ≈ X/105.
- Example: 1155 (D = 6, S = 2304) gives S² + SD + D² = 5322276 and f = 978, hence p = 547 and q = 1291. This is the seed-105 orbit 1155 → 815634435 with D = 6.

[orbit.gp](orbit.gp) walks these orbits: 815634435 (ω = 6) has no further pair successor, and neither does either seed-1365 precursor. So pair orbits are short in these lanes.

## What this does and does not show

- It shows that a general (seed-uniform) exact-deficiency obstruction is impossible, and gives explicit actual exact precursors at rank 1 to 3 for five seeds. These are actual D = G objects, usable as controls for the director's matched-prefix carry and over-cap repair (for example 815634435 with D = 6, and 1365·67·1451 with D = 42).
- It does not settle 906465. Its exact precursors stay excluded at rank ≤ 3 for all exponents (director 8f3d777e), at ω = 4 with exponents ≤ 6 and ω = 5 squarefree below the largest prime (checkpoint 17, not independently replayed), and for V ≤ 10⁸.
- Failed approach: walking pair orbits deeper for structure. The orbits ended after one step in all three lanes, so no infinite structured family came out of this.

## Files

[exact_gen.gp](exact_gen.gp), [seeds.gp](seeds.gp), [run_seeds3.gp](run_seeds3.gp) / [run_seeds3.out](run_seeds3.out), [census.gp](census.gp) / [census.out](census.out), [orbit.gp](orbit.gp) / [orbit.out](orbit.out), SHA256SUMS. Each replays in under 10 minutes with `gp -q -s 2G <file>`.

