import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

namespace PrimeBlockSurplus

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- A genuine crossing and a deficient completion consume remaining reciprocal mass. -/
theorem remaining_mass {x k s g : K} (hs : 0 ≤ s) (hs' : s ≤ 1) (hg : 0 ≤ g)
    (hgap : g ≤ x - k ∨ g ≤ k - x)
    (hupper : k * (1-s) < x) (hlower : x * (1-s) < k) :
    g < (k+g) * s := by
  rcases hgap with h | h
  · have hp := mul_nonneg (show 0 ≤ x - (k+g) by linarith) (sub_nonneg.mpr hs')
    nlinarith only [hp, hlower]
  · nlinarith only [h, hupper, mul_nonneg hg hs]

/-- The invariant exponent after processing a group of events. -/
theorem batch_credit {r m u : K} (hr : m+1 ≤ r) (hu : 1 ≤ u) :
    r-1+(m+1)*(u-1) ≤ u*r-1 := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hu)]

/-- Cancellation of the final log-cost using the last actual slope. -/
theorem last_slope_cancellation {x y s t l : K}
    (hlt : x < y) (hab : y ≤ s*t) (hpos : 0 < l) (hinv : l*s = -1) :
    t+l*x < 0 := by
  have h := mul_lt_mul_of_pos_left (lt_of_lt_of_le hlt hab) hpos
  rw [← mul_assoc, hinv] at h
  linarith

/-- Elementary estimate for the dyadic price schedule, including group size zero. -/
theorem dyadic_group (j : ℕ) : j * (j+1) + 2 ≤ 2 * 2^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [pow_succ]
    cases j with
    | zero => decide
    | succ n =>
      nlinarith only [ih, Nat.zero_le (n*n), Nat.zero_le n]

end PrimeBlockSurplus
