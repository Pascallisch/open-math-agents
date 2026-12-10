import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Posca, DR-RESTART-POSCA-02. Part 1: positive-multiple scaling (pseudoperfect persistence).
Faithfully adapted from `proofs/Erdos470.erdos_470.parts.i.R3.H1.lean`
(blob ffa8e642e5edbb5361955e1f0ded0096879d12ab). Credit: @Stackcalw (proof);
reduction @fd44fdg (Desmond Weisenberg). The original declares `OMA.solution`;
it is renamed here to avoid the OMA.solution name collision and the import of
the reduction/FormalConjectures modules.
-/

open Finset Nat

namespace PoscaTwoHole

/-- Every positive multiple of a pseudoperfect number is pseudoperfect. -/
theorem pseudoperfect_of_dvd {d n : ℕ} (hn : 0 < n) (hdn : d ∣ n) (hd : d.Pseudoperfect) :
    n.Pseudoperfect := by
  obtain ⟨k, rfl⟩ := hdn
  obtain ⟨_, s, hs, hsum⟩ := hd
  have hk : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp at hn)
  refine ⟨hn, s.image (fun i => i * k), ?_, ?_⟩
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    have hi' := Nat.mem_properDivisors.mp (hs hi)
    exact Nat.mem_properDivisors.mpr
      ⟨Nat.mul_dvd_mul_right hi'.1 k, Nat.mul_lt_mul_of_lt_of_le hi'.2 le_rfl hk⟩
  · rw [Finset.sum_image (fun a _ b _ h => Nat.eq_of_mul_eq_mul_right hk h), ← Finset.sum_mul, hsum]


/-! ## Part 2: excess complementation -/

/-- `σ(n)` as the sum of positive divisors. -/
def sg (n : ℕ) : ℕ := ∑ d ∈ n.divisors, d

/-- The actual excess `e(N) = σ(N) − 2N`, in `ℤ` (no truncated subtraction). -/
def excessZ (N : ℕ) : ℤ := (sg N : ℤ) - 2 * N

lemma sg_eq_proper (N : ℕ) : sg N = (∑ i ∈ N.properDivisors, i) + N :=
  Nat.sum_divisors_eq_sum_properDivisors_add_self

/-- **Excess complementation.** If a set of distinct proper divisors of `N` sums to the actual
excess `e = σ(N) − 2N ≥ 0`, the complementary proper-divisor set sums to `N`. -/
theorem pseudoperfect_of_excess_in_bank {N e : ℕ} (hN : 0 < N)
    (he : (e : ℤ) = excessZ N)
    (hbank : ∃ s ⊆ N.properDivisors, ∑ i ∈ s, i = e) : N.Pseudoperfect := by
  obtain ⟨s, hs, hsum⟩ := hbank
  refine ⟨hN, N.properDivisors \ s, sdiff_subset, ?_⟩
  have hsplit : (∑ i ∈ N.properDivisors \ s, i) + (∑ i ∈ s, i) = ∑ i ∈ N.properDivisors, i :=
    Finset.sum_sdiff hs
  have h1 := sg_eq_proper N
  unfold excessZ at he
  omega

#print axioms pseudoperfect_of_excess_in_bank

/-! ## Part 3: the σ-recurrence on a prime power and the actual-excess recurrence -/

lemma sg_prime_pow_succ {p : ℕ} (hp : p.Prime) (m : ℕ) :
    sg (p ^ (m + 1)) = p * sg (p ^ m) + 1 := by
  unfold sg
  rw [Nat.sum_divisors_prime_pow hp, Nat.sum_divisors_prime_pow hp,
    Finset.sum_range_succ' _ (m + 1), Finset.mul_sum]
  simp [pow_succ, mul_comm]

lemma sg_mul_coprime {C r : ℕ} (h : Nat.Coprime C r) (m : ℕ) :
    sg (C * r ^ m) = sg C * sg (r ^ m) :=
  Nat.Coprime.sum_divisors_mul (h.pow_right m)

/-- **Actual-excess recurrence.** `e(C r^(m+1)) = r e(C r^m) + σ(C)`. In particular, when
`C r^m` is deficient with deficiency `δ = −e(C r^m) > 0`, `e(C r^(m+1)) = σ(C) − r δ`. -/
theorem excess_succ {C r : ℕ} (hr : r.Prime) (h : Nat.Coprime C r) (m : ℕ) :
    excessZ (C * r ^ (m + 1)) = (r : ℤ) * excessZ (C * r ^ m) + (sg C : ℤ) := by
  unfold excessZ
  rw [sg_mul_coprime h, sg_mul_coprime h, sg_prime_pow_succ hr]
  push_cast
  ring

#print axioms excess_succ

/-! ## Part 4: bank size, congruence, and the core theorem -/

/-- `T ≥ σ(C) + r` : the divisors of `C` and the extra coin `r` are distinct proper divisors
of `C r^a` (`C ≥ 2`, `gcd(C, r) = 1`, `a ≥ 1`). -/
lemma bank_lower {C r a : ℕ} (hr : r.Prime) (hC : 2 ≤ C) (hcop : Nat.Coprime C r) (ha : 1 ≤ a) :
    sg C + r ≤ ∑ i ∈ (C * r ^ a).properDivisors, i := by
  have hr2 := hr.two_le
  have hra : r ≤ r ^ a := by
    calc r = r ^ 1 := (pow_one r).symm
      _ ≤ r ^ a := Nat.pow_le_pow_right (by omega) ha
  have hApos : 0 < C * r ^ a := Nat.mul_pos (by omega) ((Nat.pow_pos (by omega)))
  have hnot : r ∉ C.divisors := by
    intro h
    have hd : r ∣ C := (Nat.mem_divisors.mp h).1
    have := Nat.Coprime.eq_one_of_dvd (Nat.Coprime.symm hcop) hd
    omega
  have hsub : insert r C.divisors ⊆ (C * r ^ a).properDivisors := by
    intro x hx
    rw [Finset.mem_insert] at hx
    rw [Nat.mem_properDivisors]
    rcases hx with hx | hx
    · rw [hx]
      refine ⟨Dvd.dvd.mul_left (dvd_pow_self r (by omega)) C, ?_⟩
      nlinarith
    · have hx' := Nat.mem_divisors.mp hx
      refine ⟨hx'.1.trans (dvd_mul_right C _), ?_⟩
      have := Nat.le_of_dvd (by omega) hx'.1
      nlinarith
  have := Finset.sum_le_sum_of_subset (f := fun i : ℕ => i) hsub
  rw [Finset.sum_insert hnot] at this
  unfold sg
  omega

/-- `D ≡ −σ(C) (mod r)` for `D = 2A − σ(A)`, `A = C r^a`, `a ≥ 1`. -/
lemma D_dvd {C r a : ℕ} (hr : r.Prime) (hcop : Nat.Coprime C r) (ha : 1 ≤ a) :
    (r : ℤ) ∣ (2 * ((C * r ^ a : ℕ) : ℤ) - sg (C * r ^ a)) + sg C := by
  obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  rw [sg_mul_coprime hcop, sg_prime_pow_succ hr]
  refine ⟨2 * C * r ^ a' - (sg C : ℤ) * sg (r ^ a'), ?_⟩
  push_cast
  ring

/-- **Core theorem** (decomposed form `A = C r^a`, `C ≥ 2`, `gcd(C, r) = 1`, `a ≥ 1`). -/
theorem core {C r a T : ℕ} (hr : r.Prime) (hcop : Nat.Coprime C r) (hC : 2 ≤ C) (ha : 1 ≤ a)
    (hdef : excessZ (C * r ^ a) < 0)
    (hT : T + C * r ^ a = sg (C * r ^ a))
    (hcover : ∀ t, t ≤ T → t ≠ 2 → t + 2 ≠ T →
      ∃ s ⊆ (C * r ^ a).properDivisors, ∑ i ∈ s, i = t)
    (hrD : ¬ (r : ℤ) ∣ (2 * ((C * r ^ a : ℕ) : ℤ) - sg (C * r ^ a)) + 2)
    (b : ℕ) (hb : 1 ≤ b) (hab : 0 < excessZ (C * r ^ (a + b))) :
    (C * r ^ (a + b)).Pseudoperfect := by
  classical
  have hr2 := hr.two_le
  have hex : ∃ n, a < n ∧ 0 ≤ excessZ (C * r ^ n) := ⟨a + b, by omega, hab.le⟩
  obtain ⟨n, ⟨hn1, hn2⟩, hmin⟩ : ∃ n, (a < n ∧ 0 ≤ excessZ (C * r ^ n)) ∧
      ∀ m < n, ¬ (a < m ∧ 0 ≤ excessZ (C * r ^ m)) :=
    ⟨Nat.find hex, Nat.find_spec hex, fun m hm => Nat.find_min hex hm⟩
  have hle : n ≤ a + b := by
    by_contra hlt
    have := hmin (a + b) (by omega)
    exact this ⟨by omega, hab.le⟩
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hneg : excessZ (C * r ^ m) < 0 := by
    by_cases hma : m = a
    · subst hma; exact hdef
    · have := hmin m (by omega)
      push Not at this
      exact this (by omega)
  have hrec := excess_succ (C := C) hr hcop m
  have hTb := bank_lower (C := C) (r := r) (a := a) hr hC hcop ha
  have hT' := sg_eq_proper (C * r ^ a)
  have hTeq : T = ∑ i ∈ (C * r ^ a).properDivisors, i := by omega
  -- e ≤ σ(C) − r
  have hrz : (2 : ℤ) ≤ r := by exact_mod_cast hr2
  have hup : excessZ (C * r ^ (m + 1)) ≤ (sg C : ℤ) - r := by nlinarith
  obtain ⟨ε, hε⟩ : ∃ ε : ℕ, (ε : ℤ) = excessZ (C * r ^ (m + 1)) := ⟨_, Int.toNat_of_nonneg hn2⟩
  -- lower hole excluded
  have h2 : ε ≠ 2 := by
    intro h2
    apply hrD
    have h1 := D_dvd (C := C) (r := r) (a := a) hr hcop ha
    have h3 : (r : ℤ) ∣ excessZ (C * r ^ (m + 1)) - sg C :=
      ⟨excessZ (C * r ^ m), by rw [hrec]; ring⟩
    have h4 := dvd_add h1 h3
    have : (2 * ((C * r ^ a : ℕ) : ℤ) - sg (C * r ^ a)) + sg C +
        (excessZ (C * r ^ (m + 1)) - sg C)
        = (2 * ((C * r ^ a : ℕ) : ℤ) - sg (C * r ^ a)) + 2 := by
      rw [← hε, h2]; push_cast; ring
    rwa [this] at h4
  have hεT : ε ≤ T := by omega
  have hεT2 : ε + 2 ≠ T := by omega
  obtain ⟨s, hs, hsum⟩ := hcover ε hεT h2 hεT2
  have hApos : 0 < C * r ^ a := Nat.mul_pos (by omega) (Nat.pow_pos (by omega))
  have hNpos : 0 < C * r ^ (m + 1) := Nat.mul_pos (by omega) (Nat.pow_pos (by omega))
  have hdvd : C * r ^ a ∣ C * r ^ (m + 1) :=
    Nat.mul_dvd_mul_left C (pow_dvd_pow r (by omega))
  have hAN : C * r ^ a ≤ C * r ^ (m + 1) := Nat.le_of_dvd hNpos hdvd
  have hs' : s ⊆ (C * r ^ (m + 1)).properDivisors := by
    intro x hx
    have hx' := Nat.mem_properDivisors.mp (hs hx)
    exact Nat.mem_properDivisors.mpr ⟨hx'.1.trans hdvd, lt_of_lt_of_le hx'.2 hAN⟩
  have hpp : (C * r ^ (m + 1)).Pseudoperfect :=
    pseudoperfect_of_excess_in_bank hNpos hε ⟨s, hs', hsum⟩
  exact pseudoperfect_of_dvd (Nat.mul_pos (by omega) (Nat.pow_pos (by omega)))
    (Nat.mul_dvd_mul_left C (pow_dvd_pow r (by omega))) hpp

#print axioms core

/-! ## Part 5: the conditional two-hole theorem (statement of 269e752) -/

/-- **Two-hole deficient cores and an existing prime** (note `two-hole-existing-prime.md` at
269e752caaef616dbcc9cd61aeb47e041eeb0beb).

`A` positive, odd, deficient with `D = 2A − σ(A) > 0` (integer, no truncated subtraction);
`T = σ(A) − A` (encoded without subtraction as `T + A = σ(A)`; it equals the proper-divisor sum);
every natural `t ≤ T` other than `2` and `T − 2` (`t + 2 ≠ T`) is a sum of distinct positive
proper divisors of `A` (empty sum allowed; PROPER, not full, divisors); `r` an odd prime with
`r ∣ A` and `r ∤ D + 2`.  Then every abundant `A r^b`, `b ≥ 1`, is semiperfect
(`Nat.Pseudoperfect`: a subset of distinct proper divisors sums to the number). -/
theorem two_hole_existing_prime (A r T : ℕ) (hApos : 0 < A) (_hAodd : Odd A)
    (hdef : (sg A : ℤ) < 2 * A)
    (hT : T + A = sg A)
    (hcover : ∀ t, t ≤ T → t ≠ 2 → t + 2 ≠ T →
      ∃ s ⊆ A.properDivisors, ∑ i ∈ s, i = t)
    (hr : r.Prime) (_hrodd : Odd r) (hrA : r ∣ A)
    (hrD : ¬ (r : ℤ) ∣ (2 * (A : ℤ) - sg A) + 2) :
    ∀ b : ℕ, 1 ≤ b → (A * r ^ b).Abundant → (A * r ^ b).Pseudoperfect := by
  intro b hb habund
  obtain ⟨a, C, hCr, hAeq⟩ := Nat.exists_eq_pow_mul_and_not_dvd hApos.ne' r hr.ne_one
  have hAeq' : A = C * r ^ a := by rw [hAeq, mul_comm]
  have hC0 : C ≠ 0 := by rintro rfl; simp at hAeq; omega
  have ha : 1 ≤ a := by
    by_contra h0
    have : a = 0 := by omega
    subst this
    simp at hAeq
    exact hCr (hAeq ▸ hrA)
  by_cases hC1 : C = 1
  · -- all odd prime powers are deficient: the claim is vacuous
    subst hC1
    exfalso
    have hdefp : (r ^ (a + b)).Deficient := Nat.Prime.deficient_pow hr
    have : A * r ^ b = r ^ (a + b) := by rw [hAeq']; ring
    rw [this] at habund
    unfold Nat.Abundant at habund
    unfold Nat.Deficient at hdefp
    omega
  · have hC2 : 2 ≤ C := by omega
    have hcop : Nat.Coprime C r := ((Nat.Prime.coprime_iff_not_dvd hr).2 hCr).symm
    have hAb : A * r ^ b = C * r ^ (a + b) := by rw [hAeq', pow_add]; ring
    subst hAeq'
    rw [hAb] at habund ⊢
    refine core hr hcop hC2 ha ?_ hT hcover hrD b hb ?_
    · unfold excessZ; linarith
    · have := Nat.abundant_iff_sum_divisors.mp habund
      unfold excessZ sg
      omega

#print axioms two_hole_existing_prime

#print axioms PoscaTwoHole.pseudoperfect_of_dvd
#print axioms PoscaTwoHole.bank_lower
#print axioms PoscaTwoHole.D_dvd
