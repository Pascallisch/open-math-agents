import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos470.PrimeBound

/-- Arithmetic core of the half-threshold theorem.
In the application m = p*h - 2*v, d = 2*p^a*v - S*u is the positive
determinant, and S is the geometric sum. Strict primitivity supplies the
approximation gap; reducedness and coprimality rule out m=0. -/
theorem determinant_cases (p v h S m d : ℤ)
    (hp : 0 < p) (hv : 3 ≤ v) (hh : 1 ≤ h) (hS : 0 < S)
    (hd : 1 ≤ d) (hclose : d*v < S)
    (hm : m = p*h-2*v) (hne : m ≠ 0)
    (hodd : m ≠ 2)
    (hdet : p*d = m*S+2*v) :
    (h = 1 ∧ m = 1 ∧ p = 2*v+1) ∨
    (m = -1 ∧ d = 1 ∧ 2*v = S+p) := by
  have hvpos : 0 < v := by omega
  have hvs : v < S := by nlinarith [mul_nonneg (show 0 ≤ d-1 by omega) hvpos.le]
  rcases lt_or_gt_of_ne hne with hn | hmpos
  · right
    have hprod : 0 < p*d := mul_pos hp (by omega)
    have hminus : m = -1 := by
      by_contra hc
      have hl : 0 ≤ -2-m := by omega
      nlinarith [mul_nonneg hl hS.le]
    rw [hminus] at hdet
    have hd1 : d = 1 := by
      by_contra hc
      have hl : 0 ≤ d-2 := by omega
      nlinarith [mul_nonneg hl hvpos.le]
    exact ⟨hminus, hd1, by rw [hd1] at hdet; linarith⟩
  · left
    have hmv : m*v < p := by
      by_contra hc
      have nonneg : 0 ≤ m*v-p := by omega
      have hx := mul_lt_mul_of_pos_left hclose hp
      have hy := congrArg (fun z : ℤ => z*v) hdet
      change (p*d)*v=(m*S+2*v)*v at hy
      nlinarith [mul_nonneg nonneg hS.le, sq_nonneg v]
    have hvp : v < p := by nlinarith [mul_nonneg (show 0 ≤ m-1 by omega) hvpos.le]
    have hh1 : h = 1 := by
      by_contra hc
      have h2 : 2 ≤ h := by omega
      have h3 : 2*(p-v) ≤ m := by nlinarith [mul_nonneg hp.le (sub_nonneg.mpr h2)]
      nlinarith [mul_nonneg (sub_nonneg.mpr h3) hvpos.le,
        mul_nonneg (show 0 ≤ v-1 by omega) (show 0 ≤ p-v-1 by omega)]
    subst h
    have hm1 : m = 1 := by
      by_contra hc
      have h3 : 3 ≤ m := by omega
      nlinarith [mul_nonneg (sub_nonneg.mpr h3) (show 0 ≤ v-1 by omega)]
    exact ⟨rfl, hm1, by linarith⟩

end Erdos470.PrimeBound
