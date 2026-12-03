import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos470.OddIndexGap

/-- The telescoping-product induction step, with nonnegative index factors. -/
theorem perturb_step {a b x y t eta m k : ℚ}
    (ha : 0 ≤ a) (hat : a ≤ t) (ht : 0 ≤ t)
    (he : 0 ≤ eta) (hy : 0 ≤ y) (hym : y ≤ m)
    (hab : |a - b| ≤ eta) (hi : t * |x - y| ≤ k * m * eta) :
    t * |a * x - b * y| ≤ (k + 1) * (t * m) * eta := by
  have htri : |a * x - b * y| ≤ a * |x - y| + |a - b| * y := by
    calc
      |a * x - b * y| = |a * (x - y) + (a - b) * y| := by congr 1; ring
      _ ≤ |a * (x - y)| + |(a - b) * y| := abs_add_le _ _
      _ = _ := by rw [abs_mul, abs_mul, abs_of_nonneg ha, abs_of_nonneg hy]
  have hbound : a * (t * |x - y|) ≤ t * (k * m * eta) :=
    mul_le_mul hat hi (mul_nonneg ht (abs_nonneg _)) ht
  have herr : |a - b| * y ≤ eta * m := mul_le_mul hab hym hy he
  calc
    t * |a*x-b*y| ≤ t * (a * |x-y| + |a-b| * y) := mul_le_mul_of_nonneg_left htri ht
    _ = a * (t * |x-y|) + t * (|a-b| * y) := by ring
    _ ≤ t * (k * m * eta) + t * (eta * m) :=
      add_le_add hbound (mul_le_mul_of_nonneg_left herr ht)
    _ = _ := by ring

/-- Multiplying a denominator by at most C times itself doubles the exponent bound. -/
theorem denominator_step {C D F j : ℕ} (h : F ≤ C * D * D) (hD : C * D ≤ C ^ (2^j)) :
    C * F ≤ C ^ (2^(j+1)) := by
  calc
    C * F ≤ C * (C * D * D) := Nat.mul_le_mul_left _ h
    _ = (C * D)^2 := by ring
    _ ≤ (C ^ (2^j))^2 := Nat.pow_le_pow_left hD _
    _ = C ^ (2^(j+1)) := by rw [← pow_mul, pow_succ 2 j]

theorem square_separation (m d : ℕ) : 2*m+1 ≠ 2*d := by omega

theorem squarefree_separation (m d : ℕ) : 4*m ≠ 2*(2*d+1) := by omega

end Erdos470.OddIndexGap
