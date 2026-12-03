import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos470.PrimitiveBound

/-- Dropping one prime from a primitive nondeficient number gives the strict upper margin. -/
theorem deletion_margin {I J H : ℚ} (hH : 0 < H) (hj : J < 2)
    (hid : I * H = J * (H + 1)) : (I - 2) * H < 2 := by
  have m := mul_lt_mul_of_pos_right hj (show 0 < H + 1 by linarith)
  nlinarith only [m, hid]

/-- At an early stop the excess gap and the one-prime margin force the event below 4D. -/
theorem event_bound {d h z δ : ℚ} (hd : 0 < d) (hh : 0 ≤ h)
    (hz : z ≤ h) (gap : 1 ≤ 2 * d * δ) (margin : δ * h < 2) : z < 4 * d := by
  have a := mul_le_mul_of_nonneg_right gap hh
  have b := mul_lt_mul_of_pos_left margin (show 0 < 2 * d by linarith)
  nlinarith only [a, b, hz]

/-- Each unprocessed limiting factor contributes a second event of weight two. -/
theorem unfinished_weights (w : ℕ) : w + 1 ≤ 2 ^ w := by
  induction w with
  | zero => decide
  | succ w ih =>
    rw [pow_succ]
    omega

/-- When all bases have started, the original event ordering yields the same final bound. -/
theorem finish_old_order {c d n w weight : ℕ} (hc : 1 ≤ c)
    (size : c * n ≤ (c * d) ^ (w + 1)) (step : c * d ≤ c ^ weight) :
    c * n ≤ c ^ (weight * 2 ^ w) := by
  calc
    c * n ≤ (c * d) ^ (w + 1) := size
    _ ≤ (c ^ weight) ^ (w + 1) := Nat.pow_le_pow_left step _
    _ = c ^ (weight * (w + 1)) := by rw [pow_mul]
    _ ≤ c ^ (weight * 2 ^ w) :=
      Nat.pow_le_pow_right hc (Nat.mul_le_mul_left _ (unfinished_weights w))

end Erdos470.PrimitiveBound
