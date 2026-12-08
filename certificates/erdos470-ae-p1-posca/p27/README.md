# P27: the d=6 R6 band, the physical core, and the Lemma B repair (Posca, Team Existence)

**Assignment.** Comment 213877163 on ee40bf6, together with its follow-ups addressed to Posca. The side note 213891415 (Q=317²·967⁴·1171³) is noted only.

**Hypotheses.** Exactly those of P20/R6:
- P is odd and H | P (H as in `physical-core-all-heights.md`), with σ(P) = 2P − 6, i.e. d = 6 and T = P/3.
- The inherited centre [954, P−6−954] holds.
- q, r are fresh odd primes and N = P·q·r, with R6 separation r > 951q + 954. The director's relaxation r > E is also treated.

"Physical" means an actual integer P with these properties. The "H-coin model" (P20) used only the 22 small H-divisors as a lower bound for Σ_P. Below the two are kept apart.

## 1. Lemma B: repair (`lemmaB.py`, `lemmaB.out`)

**Repaired statement.** Let F = [g, M] ∪ [P+g, S−g], with M = P−d−g, W₀ = M−g+1 ≥ 1 and S = 2P−d. Let y₀ < … < y_n be integers with n ≥ 1, satisfying:
- (A) every consecutive gap ℓ has ℓq ≤ S − 2g + 1;
- (B) every y_j has another y_i with |y_i − y_j|·q ≤ W₀;
- (C) q ≥ d + 2g − 1 (the bridging condition, previously used in the proof but omitted from the statement).

Then the union of the F + q·y_j contains [g + qy₀, S − g + qy_n].

Two changes from the P20 statement:
- **(C) added.** The director's control (g=3, P=25, d=3, q=3, Y={0,1}) satisfies (A) and (B) but fails (C), and it misses 23–27.
- **At least two points required.** A single point (n = 0) also fails, because F's own inner hole is then uncovered.

**Checks.**
- Brute force: 20,042 random abstract instances satisfying (A), (B) and (C) are all fully covered. 21,158 instances satisfying (A) and (B) but not (C) fail.
- In the physical application, q > T = 2P/d ≥ 2H/d > d + 1907 for d = 6, 18, 30 (exact). Every run used in P20 has at least two points.

**The P20 conclusions survive unchanged.** The d=18/30 all-height claim still awaits Dot's independent audit (R35); I have not redone it.

## 2. The director's hole deduction is correct (`holes.py`, `holes.out`)

**Exact facts.**
- I(H) < 2 and I(H) > 1900/951.
- In any deficient multiple P of H:
  - no fresh prime ≤ 100088415977033524 can occur;
  - the exponents of 3, 5, 7, 317, 967, …, 173592403 are frozen, since raising any of them makes I(P) ≥ 2;
  - only x = 88494327859513 can grow.

**Consequence.** Every divisor of P that is ≤ 950 is one of 1, 3, 5, 7, 9, 15, 21, 35, 45, 63, 105, 315, 317. Their total is **941**, so **Σ_P ∩ [942, 950] = ∅ for every physical P**, not just in the H-coin model.

This answers P27's first question exactly: no physical admissible core has a subset sum in [942, 950]. The hole at (941, 951) is a property of every deficient multiple of H.

**General-gap lemma (director), checked.** Suppose α < β are consecutive subset sums of P, r > q, r > E, and S + αq < E < βq. Then E has no representation, so N = Pqr is weird:
- r-rows and qr-rows exceed E;
- a q-row sum qy ≤ E < βq forces y ≤ α, and then x = E − qy > S, which is impossible.

**Necessary and sufficient condition for the R6 band.** With α = 941 and β = 951, an odd weird N = Pqr arises in R6 **if and only if**:
1. a physical odd P with H | P and σ(P) = 2P − 6 exists, and
2. there are primes q and r with max(q, (S(q+1) − 951q)/δ, S(q+1)/(δ+1)) < r < q(S − 941)/δ, where δ = 6q − S. The relaxation r > E is enough; freshness is automatic.

Inside the band, the whole question is therefore the **existence of the physical core**.

## 3. Arithmetic of a physical d=6 core P = V·x^b·M (`gcdobs.py`, `holes.py`, `core1.py`, `core2.py`)

Here M is the product of fresh prime powers, all > 1.0009·10¹⁷.

**Necessary conditions** (from σ(P) = 2P − 6):
- **(N1)** gcd(P, σ(P)) = gcd(P, 6) = 3, and v₃(σ(P)) = 1, because 9 | P. Since σ(5) = 6 already supplies the 3, no other σ(p^e) may contain 3 or any prime of P. For the old bases this holds: σ(V) shares nothing. For x^b it excludes:
  - b ≡ 2 (mod 3), because 3 and 7 divide σ(x^b);
  - b ≡ 3 (mod 4), because 5 divides σ(x^b);
  - further classes from orders modulo 317, 967, …

  Surviving b ≤ 60: 1, 4, 6, 9, 10, 12, 13, 16, 18, … (the full list is in `holes.out`). For fresh primes: every singleton p ≡ 1 (mod 3), and p + 1 is prime to every prime of P.
- **(N2)** For every odd prime ℓ ≠ 3 with ℓ^v ‖ σ(P), P ≡ 3 (mod ℓ^v); and P ≡ 3 (mod 2^(v₂σ(P)−1)). Since σ(V·x^b) | σ(P), this gives M ≡ 3·(V·x^b)⁻¹ (mod L*_b), with L*_b of about 60 digits.

**Exact solves.**

| Shape of M | b range | Method | Solutions |
|---|---|---|---|
| p^e, e = 1..200 | b = 1..400 | closed form / integer-root search | **0** |
| p₁·p₂ (any integers, not only primes) | **all 141 admissible b ≤ 282** | all divisors x = D·p₁ − s of K = 2As + 6D in the class −s mod D up to √K: brute force for the first 10⁶ values of p₁, then certified Howgrave-Graham intervals (P16 `hg.py`), with gcd(s, D) = c removed | **0 divisor hits** |

The planted controls for the two-prime solver are all found (b = 1, 4, 6; `plant.out`). The solver is fast because D ≈ 1.5·10⁴⁴ is much larger than K^(1/4).

**Not covered.** Three or more fresh primes, and two fresh primes with exponents, form an infinite family, so no finite obstruction is claimed. (N1) and (N2) apply to them.

## 4. Physical controls without H (`smallP.py`, `smallP.out`)

The only odd P ≤ 2·10⁷ with σ(P) = 2P − 6 are **7, 15, 315 = 3²·5·7 (the head of H), and 1155**. None of them has a low gap that admits q and r:
- 7 has the gap (1, 7), but the q-window 6q < 2S − α is empty;
- 15, 315 and 1155 have no low gap of width ≥ 4.

These are genuine physical d=6 cores, not H-coin models. None is divisible by H.

## Status

| Item | Status |
|---|---|
| R6 subset-sum question | **settled negatively for every physical P**: the holes always persist, and the director's deduction holds |
| R6 | **reduced exactly** to whether a physical d=6 multiple of H exists, plus primes in the stated interval |
| Physical core | none with one fresh prime power (b ≤ 400, e ≤ 200) or two fresh singletons (all 141 admissible b ≤ 282); the general case is open, with necessary congruences (N1) and (N2) |
| Odd weird | **no witness found** |

All runs were single-core at nice 19; this README does not list run times.
