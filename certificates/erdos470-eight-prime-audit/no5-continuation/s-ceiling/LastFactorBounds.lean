import Init

namespace Erdos470Tail

/-- From xy=K and positive integer x, the final coordinate has a uniform deficiency cap. -/
theorem largest_factor_restricts_d (b d s S U x : Int) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (hU : b ≤ U) (hS : S ≤ s) (hx : 1 ≤ x) (hy : 0 ≤ d*s-b)
    (factor : x*(d*s-b) = b*(b+d)-d) : d*(S-U+1) ≤ U*(U+1) := by
  have y := Int.mul_le_mul_of_nonneg_right hx hy
  simp at y
  have lhs := Int.mul_le_mul_of_nonneg_left (show S-U+1 ≤ s-b+1 by omega) hd
  have t₁ := Int.mul_le_mul_of_nonneg_left (show b+1 ≤ U+1 by omega) hb
  have t₂ := Int.mul_le_mul_of_nonneg_right hU (show 0 ≤ U+1 by omega)
  grind

/-- A lower threshold on the largest factor bounds the admissible divisor x before division. -/
theorem large_last_restricts_divisor (b d s S x K : Int) (hd : 0 ≤ d) (hx : 0 ≤ x) (hS : S ≤ s)
    (factor : x*(d*s-b) = K) : x*(d*S-b) ≤ K := by
  have le := Int.mul_le_mul_of_nonneg_left hS hd
  have mult := Int.mul_le_mul_of_nonneg_left (show d*S-b ≤ d*s-b by omega) hx
  omega

end Erdos470Tail

#print axioms Erdos470Tail.largest_factor_restricts_d
#print axioms Erdos470Tail.large_last_restricts_divisor
