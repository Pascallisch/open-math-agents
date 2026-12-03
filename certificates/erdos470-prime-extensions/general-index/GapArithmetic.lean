import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos470.GeneralIndex

/-- A prime is absent from a product when it is absent from every factor. -/
theorem not_dvd_list {p : ℕ} (hp : Nat.Prime p) (xs : List ℕ)
    (h : ∀ x ∈ xs, ¬p ∣ x) : ¬p ∣ xs.prod := by
  induction xs with
  | nil => simpa using hp.not_dvd_one
  | cons a xs ih =>
    change ¬p ∣ a * xs.prod
    apply hp.not_dvd_mul (h a (by simp))
    apply ih
    intro x hx
    exact h x (by simp [hx])

/-- A largest unfinished prime separates a mixed rational approximation from two. -/
theorem unfinished_separation {p U h : ℕ} (hp : Nat.Prime p) (ho : 2 < p)
    (hu : p ∣ U) (hh : ¬p ∣ h) (xs : List ℕ)
    (hs : ∀ x ∈ xs, 0 < x ∧ x < p) : U ≠ 2 * h * xs.prod := by
  have h2 : ¬p ∣ 2 := fun hd => (Nat.not_lt_of_ge (Nat.le_of_dvd (by decide) hd)) ho
  have hn : ¬p ∣ xs.prod := by
    apply not_dvd_list hp
    intro x hx hd
    exact (Nat.not_lt_of_ge (Nat.le_of_dvd (hs x hx).1 hd)) (hs x hx).2
  intro heq
  exact hp.not_dvd_mul (hp.not_dvd_mul h2 hh) hn (heq ▸ hu)

/-- An event of weight a+1 multiplies the cumulative exponent by a+1. -/
theorem denominator_step {C D F z L a : ℕ}
    (hF : F ≤ D * z ^ a) (hz : z ≤ C * D) (hD : C * D ≤ C ^ L) :
    C * F ≤ C ^ (L * (a + 1)) := by
  calc
    C * F ≤ C * (D * z ^ a) := Nat.mul_le_mul_left _ hF
    _ ≤ C * (D * (C * D) ^ a) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hz _))
    _ = (C * D) ^ (a + 1) := by rw [pow_succ]; ring
    _ ≤ (C ^ L) ^ (a + 1) := Nat.pow_le_pow_left hD _
    _ = C ^ (L * (a + 1)) := by rw [pow_mul]

/-- Integer-cleared separation on the low side, using the relative error bound. -/
theorem below {D k z : ℚ} (hD : 1 ≤ D) (hk : 0 ≤ k) (hz : 5*k*D < z) :
    2*(2*D-1)*z ≤ (4*D-1)*(z-k) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hD) hk]

/-- The high side uses D>=2, automatic as soon as an odd prime is processed. -/
theorem above {D k z : ℚ} (hD : 2 ≤ D) (hk : 0 ≤ k) (hz : 5*k*D < z) :
    (4*D+1)*z ≤ 2*(2*D+1)*(z-k) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hD) hk]

/-- Multiplicativity at a perfect unitary divisor gives the exceptional excess. -/
theorem perfect_factor_excess {h t sigma_t E : ℤ}
    (hE : 2 * h * sigma_t = 2 * (h * t) + E) : E = 2*h*(sigma_t-t) := by
  linarith

end Erdos470.GeneralIndex
