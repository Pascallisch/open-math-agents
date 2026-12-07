import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

namespace PrimeBlockCrossing

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Sum of successive differences of prefix totals, with an ordered weight per block. -/
def weightedDifferences (s T : ℕ → K) : ℕ → K
  | 0 => s 0 * T 0
  | n + 1 => weightedDifferences s T n + s (n + 1) * (T (n + 1) - T n)

/-- Abel's prefix bound, including the deficit allowed by a shifted reference. -/
theorem prefix_bound (s T : ℕ → K) (c : K)
    (hs : ∀ i, s i ≤ s (i + 1)) (hT : ∀ i, -c ≤ T i) (n : ℕ) :
    weightedDifferences s T n ≤ s n * T n + c * (s n - s 0) := by
  induction n with
  | zero => simp [weightedDifferences]
  | succ n ih =>
    have hstep := mul_nonneg (sub_nonneg.mpr (hs n))
      (show 0 ≤ T n + c by linarith [hT n])
    simp only [weightedDifferences]
    nlinarith only [ih, hstep]

theorem nonpositive_slopes (s T : ℕ → K) (c : K)
    (hs : ∀ i, s i ≤ s (i + 1)) (hT : ∀ i, -c ≤ T i)
    (hn : ∀ i, s i ≤ 0) (n : ℕ) :
    weightedDifferences s T n ≤ -c * s 0 := by
  have hlast := mul_nonpos_of_nonpos_of_nonneg (hn n)
    (show 0 ≤ T n + c by linarith [hT n])
  nlinarith only [prefix_bound s T c hs hT n, hlast]

/-- The shifted comparison has room at every prime p ≥ 5. -/
theorem shifted_threshold (p : K) (hp : 5 ≤ p) : p ^ 3 < 2 * (p - 1) ^ 3 := by
  have h := sub_nonneg.mpr hp
  nlinarith only [h, sq_nonneg (p-5), mul_nonneg (sq_nonneg (p-5)) h]

end PrimeBlockCrossing
