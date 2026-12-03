import Std

namespace Erdos470.DeficientCofactor

/-- The natural numbers encode the integer and divisor sum of each of three coprime blocks.
The last block has abundancy at most the seed's and the preceding prefix is deficient. -/
theorem deficient_tail (m sm u su v sv : Nat)
    (hv : 0 < v) (hprev : sm * su < 2 * m * u)
    (hcompare : m * sv ≤ sm * v) : su * sv < 2 * (u * v) := by
  apply Nat.lt_of_mul_lt_mul_left (a := m)
  calc
    m * (su * sv) = su * (m * sv) := by ac_rfl
    _ ≤ su * (sm * v) := Nat.mul_le_mul_left su hcompare
    _ = (sm * su) * v := by ac_rfl
    _ < (2 * m * u) * v := Nat.mul_lt_mul_of_pos_right hprev hv
    _ = m * (2 * (u * v)) := by ac_rfl

/-- If p ≤ q-1, then the upper ratio q/(q-1) is at most (p+1)/p.
Here a=q-1. -/
theorem ordered_ratios (p a : Nat) (h : p ≤ a) :
    (a + 1) * p ≤ (p + 1) * a := by
  simp only [Nat.add_mul, Nat.one_mul]
  rw [Nat.mul_comm a p]
  omega

/-- The summed proper-divisor layers reach at least E+L when the cofactor is deficient.
T is the sum of the proper divisors of the seed and E is the positive excess of the full integer. -/
theorem upper_margin (m t st total excess margin : Nat)
    (hdef : st < 2 * t) (hm : margin ≤ m)
    (hexcess : excess + 2 * (m * t) = (m + total) * st) :
    excess + margin ≤ total * st := by
  have hmul := Nat.mul_le_mul_left m (Nat.succ_le_of_lt hdef)
  rw [Nat.mul_succ] at hmul
  have halign : m * (2 * t) = 2 * (m * t) := by ac_rfl
  rw [halign] at hmul
  rw [Nat.add_mul] at hexcess
  omega

#print axioms deficient_tail
#print axioms ordered_ratios
#print axioms upper_margin

end Erdos470.DeficientCofactor
