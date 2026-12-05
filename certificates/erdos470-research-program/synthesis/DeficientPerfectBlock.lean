import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Prime.Basic

namespace Erdos470.DeficientPerfectBlock

/-- Integer boundary following the large-block estimate. H is the complementary
factor, d its deficiency, and S its divisor sum. -/
theorem boundary {H q d S : ℤ} (hq : 0 < q) (hd : 3 ≤ d)
    (hs : S = 2*H-d) (hlarge : 2*H < 3*q)
    (hupper : d*q-S ≤ 4) :
    d=3 ∧ 2*H=3*q-1 ∧ S=3*q-4 := by
  have hm := mul_nonneg (show 0 ≤ d-3 by omega) (le_of_lt hq)
  have hd3 : d=3 := by nlinarith
  subst d
  constructor
  · rfl
  constructor <;> omega

/-- Once the exponent is two and d=3, divisibility of the deficiency forces
the prospective prime to equal 9. -/
theorem impossible_endpoint {H q : ℕ} (hp : Nat.Prime q)
    (bound : 2*H+1=3*q) (divides : q+4 ∣ H) : False := by
  have hpos : 0 < H := by have := hp.two_le; omega
  obtain ⟨j,hj⟩ := divides
  have hjpos : 0 < j := by
    by_contra! hh
    have hz : j=0 := by omega
    simp [hz] at hj
    omega
  have hjone : j=1 := by
    by_contra! hn
    have low : 2 ≤ j := by omega
    have hh := Nat.mul_le_mul_left (q+4) low
    omega
  simp [hjone] at hj
  have hnine : q=9 := by omega
  subst q
  exact (by decide : ¬ Nat.Prime 9) hp

#print axioms boundary
#print axioms impossible_endpoint
end Erdos470.DeficientPerfectBlock
