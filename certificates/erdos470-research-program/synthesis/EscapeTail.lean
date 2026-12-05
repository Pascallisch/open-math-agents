import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Prime.Basic

namespace Erdos470.EscapeTail

/-- Integer end of the all-exponent tail count once abundance and the
first failed row give the strict product inequality. -/
theorem at_least_fifty_three {H d t : ℤ} (hH : 906465 ≤ H)
    (hd : 210 ≤ d) (hsmall : 2*d+183 ≤ H)
    (hsize : d*(H-d-183) < 4*H*t) : 53 ≤ t := by
  by_contra hn
  have ht : t ≤ 52 := by omega
  have hm := mul_nonneg (show 0 ≤ d-210 by omega)
    (show 0 ≤ H-d-393 by omega)
  have hu := mul_nonneg (show 0 ≤ H by omega) (show 0 ≤ 52-t by omega)
  nlinarith

/-- A residue with no second lift inside the full divisor-sum range.
The hypotheses express the distances of the missing target u to each end. -/
theorem unique_lift {u r S k x : ℤ} (hr : 0 < r) (hlo : u < r)
    (hhi : S < u+r) (hx : 0 ≤ x) (hs : x ≤ S)
    (heq : x = u+k*r) : x = u := by
  by_cases hk : k = 0
  · simp [hk] at heq
    exact heq
  · by_cases hp : 0 < k
    · have hkr := mul_nonneg (show 0 ≤ k-1 by omega) (le_of_lt hr)
      nlinarith
    · have hkr := mul_nonneg (show 0 ≤ -k-1 by omega) (le_of_lt hr)
      nlinarith

end Erdos470.EscapeTail
