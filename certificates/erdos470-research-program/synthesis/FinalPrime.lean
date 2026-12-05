import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Linarith

namespace Erdos470.FinalPrime

/-- Arithmetic obstruction to a third power at a primitive last crossing.
The deletion formula bounds the power on the left strictly below the core sum. -/
theorem exponent_at_most_two {q a S : ℕ} (hq : 0 < q)
    (hlarge : S < q^2) (hdeletion : q^(a-1) < S) : a ≤ 2 := by
  by_contra h
  have hx : 2 ≤ a-1 := by omega
  have hpow : q^2 ≤ q^(a-1) :=
    pow_le_pow_right₀ (show 1 ≤ q by omega) hx
  omega

/-- The only possible squared last block lies in this unique width-one
interval. Stated for two possible primes so that no division lemma is needed. -/
theorem unique_squared_last_base {q r D S δ ε : ℤ}
    (hδ : 0 < δ) (hδD : δ < D) (hε : 0 < ε) (hεD : ε < D)
    (hqd : q*D = S+δ) (hrd : r*D = S+ε) : q = r := by
  by_contra h
  rcases lt_or_gt_of_ne h with hqr | hrq
  · have hmul := mul_nonneg (show 0 ≤ r-q-1 by omega) (show 0 ≤ D by omega)
    nlinarith
  · have hmul := mul_nonneg (show 0 ≤ q-r-1 by omega) (show 0 ≤ D by omega)
    nlinarith

end Erdos470.FinalPrime
