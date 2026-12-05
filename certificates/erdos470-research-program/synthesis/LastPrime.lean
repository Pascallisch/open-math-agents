import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Erdos470.LastPrime

/-- Sum of the first n nonnegative powers of q. -/
def geom (q : ℤ) : ℕ → ℤ
  | 0 => 0
  | n+1 => geom q n + q^n

theorem telescope (q : ℤ) (k : ℕ) :
    geom q k * (q-1) = q^k - 1 := by
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    simp only [geom, pow_succ]
    rw [add_mul, ih]
    ring

/-- A deficient first attachment and an abundant later attachment squeeze
    the last prime into an open interval of length one after scaling. -/
theorem repeated_interval (h s q : ℤ) (j : ℕ)
    (hs : 0 < s) (hq : 1 < q)
    (hfirst : s*(q+1) < 2*h*q)
    (hlast : 2*h*q^j < s*geom q (j+1)) :
    s < (2*h-s)*q ∧ (2*h-s)*q < 2*h := by
  constructor
  · nlinarith
  · have hprod : 0 < (s*geom q (j+1) - 2*h*q^j)*(q-1) :=
      mul_pos (by linarith) (by linarith)
    have hid : (2*h-(2*h-s)*q)*q^j-s =
        (s*geom q (j+1)-2*h*q^j)*(q-1) := by
      have ht := telescope q (j+1)
      rw [pow_succ] at ht
      calc
        _ = s*(q^j*q-1) - 2*h*q^j*(q-1) := by ring
        _ = _ := by rw [← ht]; ring
    have hpower : 0 < q^j := pow_pos (by omega) j
    by_contra hn
    have hnp : (2*h-(2*h-s)*q)*q^j ≤ 0 :=
      mul_nonpos_of_nonpos_of_nonneg (by linarith) hpower.le
    linarith

/-- The strict endpoints admit at most one integer, including when an endpoint
    would otherwise have been an admissible rounded value. -/
theorem interval_unique (h s q t : ℤ) (hd : 0 < 2*h-s)
    (hq : s < (2*h-s)*q ∧ (2*h-s)*q < 2*h)
    (ht : s < (2*h-s)*t ∧ (2*h-s)*t < 2*h) : q=t := by
  rcases hq with ⟨hq1,hq2⟩
  rcases ht with ⟨ht1,ht2⟩
  by_contra hn
  rcases lt_or_gt_of_ne hn with h | h
  · have hx := mul_nonneg hd.le (show 0 ≤ t-q-1 by omega)
    nlinarith
  · have hx := mul_nonneg hd.le (show 0 ≤ q-t-1 by omega)
    nlinarith

#print axioms repeated_interval
#print axioms interval_unique

end Erdos470.LastPrime
