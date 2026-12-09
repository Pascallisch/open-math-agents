# ALT1: two-prime-power cores P = H_b · p^a · r^c with a, c ≥ 2 (Posca's own choice)

Route chosen by Posca after P28 (closed per height for b ≤ 13, commit 63203dc) and P29 (stalled, f4b4a54), under card 25430e1107.
This route avoids the 317^4·631·967·997·1051·1237 family and the R379 square-core scan.
Codex may redirect.

Notation: A = H_b, s = σ(A), D = 2A − s, d = 6 (R6: σ(P) = 2P − 6).
E_k(q) = D q^k − s σ(q^{k−1}).

## Identity (I) — exact (check_ident.py: 3000 random cases + 292/292 planted generic-d controls)
σ(P) = 2P − d with P = A p^a r^c holds if and only if
    E_a(p) · E_c(r) = d·D + 2As · σ(p^{a−1}) · σ(r^{c−1}).
This generalizes P27 (a = c = 1) and P28 (c = 1).
Hand control: A = s = D = 1, p = 3, a = 2, r = 5, c = 2, d = 47 gives 5 · 19 = 95 = 47 + 2·4·6.

## Ordering bound
min(p, r) < 2s/D + 2, because (1 + 1/(2T'+1))² < 1 + 1/T' with T' = s/D.

## Per-(p, a) uniqueness lemma (unique_r.py: exact on 19355 cases)
Set al = D E_a(p) and be = s E_a(p) + 2As σ(p^{a−1}). Any solution satisfies
    r^c (be − al(r−1)) = be − dD(r−1).
If E_a > d and be/al > 16/9, then Z := be − al(r−1) lies in [1, be/r²].
This forces r = ⌊be/al⌋ + 1, Z = be mod al, and r^c = (be − dD(r−1))/Z.
So each (p, a) has at most ONE candidate (r, c), and checking it is an O(1) exact test.
The c-search in alt1.roots_c is independently certified: f/r^c is strictly increasing, so there is a unique real root, and the exact cutoff checks n0−1..n0+1.

## Pilot (pilot.py, certified, exact integer arithmetic)
Smaller prime p ∈ (⌊s/D⌋, ⌊s/D⌋ + X], a ∈ [2, 40], all c ≥ 2. Results are in pilot.jsonl.

## Heuristic
The single exact equation per (p, a) has probability ~ r/al ~ p^{1−a}/D. Summed over all p and a, the expected count is far below 1 at every b.
This is a heuristic obstruction, NOT a proof.

## Gap / blocker for a family closure
- The smaller prime ranges over (T', 2T'+2), about 2.4e15 primes at b = 1, so a sweep is infeasible.
- The (p, r) dependence is bilinear, so there is no fixed modulus to which HG/Coppersmith applies. This is the same obstruction as P29.
- There is no uniform bound on a for fixed p; the pilot caps a at 40.
Next idea, if Codex wants it: for c = 2, write Z r² + dD r = be + dD as a quadratic in r.
Its discriminant d²D² + 4Z(be + dD) must be a square, which gives a norm-form condition in p for each fixed small Z.
The open point is whether Z is small uniformly.

## Checkpoint, Dec 9, 2026 (PROGRESS 2)

### Pilot (complete)
`pilot.jsonl` has one record each for b = 1, 4, 6 and 9: X = 1.5e7 above ⌊s/D⌋, about 382.5k primes per b, a ∈ [2, 40], all c ≥ 2 (exact cutoff). The result is **0 hits and 0 not-cut**, and max c reached is 2.
Re-verification: `verify_tiny.jsonl` reruns X = 2000 for each b with the same verdict, and b = 1 reproduces `pilot_test.jsonl`.
**Caveat:** ⌊s/D⌋ = 100088415978312719 for every b ≥ 2 (`lim2.py`), so the b = 4, 6 and 9 rows use the same p-interval. They are different computations because A, s and D differ, but they are not disjoint p-coverage.

### Closed forms (exact)
- be = s·D·σ(p^a), so ρ := be/al = s·σ(p^a)/E_a(p). (`zclosed.py`)
- **L·be − p·s·al = −2·A·s·D**, with L := D·p − 2A. Sympy returns 0 (`z7s.py`), and the identity holds on 78000/78000 numeric cases, b ≤ 40, a ≤ 40 (`z7.py`).
  Hence ρ = p·s/L − 2As/(L·E_a) = s/D + 2As(p^a − 1)/(D(L p^a + s)). Also L/D = δ − 1, where δ = p − s/D.
- E_a(p) = 2A p^a − σ(A p^a) is the deficiency of A·p^a.
- The strip s/D < p ≤ s/D + 1 contains one integer. It is composite for every b ≤ 400 (399 are divisible by 3·5·7; `strip.py`), so L > 0 for every admissible prime p.

### Z is NOT uniformly small (settles the README question)
Z/al = frac(ρ) (`z8.py`, 230k (p, a) pairs at b = 1, 4, 9). It is spread over (0, 1), with median ≈ 0.50, min ≈ 7e-6, max ≈ 1 − 1e-5.
A "fixed small Z" norm-form enumeration therefore covers only a vanishing tail and cannot close the family.

### Lemma R (exact, general d, general c ≥ 1)
With al = D·E_a, be = s·D·σ(p^a) and Z = be − al(r − 1):
  σ(A p^a r^c) = 2A p^a r^c − d  ⇔  Z·σ(r^{c−1}) = al − d·D  ⇔  E_a(p)·σ(r^c) − 2A·p^a·σ(r^{c−1}) = d.
Sympy confirms both: the ratios to identity (I) are −1 and 1/D (`red3.py`).
Consequences:
- If E_a > d, then Z ≥ 1 and (r − 1) | (al − dD − Z).
- For fixed (p, a), the test is the single exact condition Z·σ(r^{c−1}) = D(E_a − d) at the unique r = ⌊ρ⌋ + 1.
- This removes the bilinear (p, r) coupling. r is no longer a free variable; it is a function of p.
Planted controls for Lemma R with large p and r: see the next checkpoint. The first small-prime attempt gave d ≤ 0 in every draw, so it tested nothing.

### Necessary-condition margin
A solution needs r^{c−1}·Z < al + 6D(r − 1).
- In the pilot window (`near.py`) the left side exceeds the right by at least 2^75 (c = 2) and 2^166 (c = 3).
- Sampled across the whole ordering range of p (`wide.py`) the excess is at least 2^54.
- This is evidence, not a proof.

### Blocker
A closure needs a **lower bound on frac(ρ) ≈ frac(p·s/L)**, roughly frac(ρ) > 1/r for c = 2, over all primes p in (s/D, 2s/D + 2) and all a.
There is no fixed modulus. ρ ≈ s/D + 2As/(D·L) is a linear-fractional function of p, so the problem becomes a Diophantine approximation of the rationals s/D and 2A/D by p-dependent denominators (`cf.py` prints the continued fractions).

### Does the method extend beyond the chosen cores?
- The identities are core-independent. The closed forms, the L-identity, Lemma R and the uniqueness lemma hold for any odd core A with D = 2A − σ(A) > 0, any d, and any two fresh prime powers. The uniqueness lemma also needs E_a > d and ρ > 16/9.
- The size margins are core-specific. They come from A having 200–2000 bits with D ≪ A, which makes r ≈ p·(s/D)/(δ − 1) huge.
- For a small or moderately deficient core, ρ and r are small. Then frac(ρ) < 1/r is not rare, and the exact per-(p, a) test is still O(1) but is no longer a near-certain exclusion.
- So the method is a uniform O(1)-per-(p, a) test for every core. It is a proof of closure for no core yet. Closing a core needs the Diophantine bound above, and that bound depends on the continued fractions of s/D and 2A/D for that core.
## Diophantine assessment of frac(ρ) (Dec 9, 2026; analytic, from the exact identities)
For a ≥ 4, ρ = p·s/L − ε with 0 < ε < 1e-17, where L = D(p − θ), θ = 2A/D = s/D + 1.
Write δ' = p − θ ∈ (~0.5, θ + 2). Then ρ ≈ T·p/δ', with T = s/D, and dρ/dp ≈ −T·θ/δ'².
Since T·θ ≈ 1e34 and δ' ≤ θ ≈ 1e17, |dρ/dp| > 1 on the **entire** ordering range. Consecutive primes therefore move ρ by more than one unit, and frac(ρ) carries no continuity: no continued-fraction or "small-denominator" structure in p controls it.
The c = 2 inequality r·Z < al + 6D(r−1) is roughly frac(ρ) < 1/ρ. Its heuristic expected count over primes p is
  Σ_p δ'/(Tθ) ≈ θ/(2T·ln p) ≈ 0.013.
**Conclusion:** the inequality alone cannot give a closure. Even a perfect Diophantine lower bound on frac(ρ) would only show that a few exceptional p might exist. A closure must use the **exact** condition of Lemma R, (r+1) | (E_a(p) − 6) with cofactor Z/D, whose heuristic probability is ~1/al per (p, a).

## (a, c) = (2, 2) is a genus-1 curve (c22.py, exact)
- In Lemma R form, F(p, r) = E_2(p)σ(r²) − 2A p²σ(r) − 6 = 0. This equals deficiency(P) − 6, is symmetric in p ↔ r, and has bidegree (2, 2).
- With y = 2E_2(p)r − sσ(p²), we get y² − Q(p) = 4E_2(p)·F, where Q(p) = s²σ(p²)² + 4E_2(p)(sσ(p²) + 6) is a quartic.
- So solutions are integer points on the genus-1 quartic y² = Q(p). Siegel gives finiteness for each b.
- Runge's method needs lc(Q) = s(s + 4D) = (2A − D)(2A + 3D) to be a square. **It is not a square for any b ≤ 400**, so Runge does not apply.
- Elliptic-logarithm or Baker methods need the Mordell–Weil group of a curve whose coefficients have 400+ digits. Rank and generators are not computable with box tools, because the conductor would have to be factored.

## Next idea
Use the exact divisibility (r+1) | E_a(p) − 6, with r+1 = ⌊ρ⌋ + 2 forced, for a ≥ 3. For a ≥ 4 we have ρ ≈ ps/L with error below 1e-17, so r+1 = ⌈ps/L⌉ + 1 exactly, a rational function of p.
- Clearing L gives (ps + L·k)·m = L·(E_a(p) − 6), where k ∈ {0, 1, 2} absorbs the ceiling and m = Z/D.
- For fixed k and a this is a curve in (p, m). A uniform obstruction would come from L | ps·m. Since gcd(L, p) | 2A and L | ps − (s/D)L·D ..., this reduces to L | 2As·m/D-type conditions.
- This has not been worked out yet.
