import Init

namespace Erdos470Tail

theorem tail_partner (b d r s : Int) (h : d*r*s = b*(r+s+1)-1) :
    (d*r-b)*s = b*(r+1)-1 := by
  calc
    (d*r-b)*s = d*r*s-b*s := by grind
    _ = b*(r+1)-1 := by rw [h]; grind

theorem tail_product (b d r s : Int) (h : d*r*s = b*(r+s+1)-1) :
    (d*r-b)*(d*s-b) = b*(b+d)-d := by
  calc
    (d*r-b)*(d*s-b) = d*(d*r*s) - d*b*(r+s) + b*b := by grind
    _ = b*(b+d)-d := by rw [h]; grind

/-- Cross-multiplied form of the decreasing ratio h*(q+1)/(g*q-h). -/
theorem q_ratio (h g lo hi : Int) (hh : 0 ≤ h) (hg : 0 ≤ g) (hle : lo ≤ hi) :
    h*(hi+1)*(g*lo-h) ≤ h*(lo+1)*(g*hi-h) := by
  have first := Int.mul_nonneg hh (show 0 ≤ g+h by omega)
  have inc := Int.mul_nonneg first (show 0 ≤ hi-lo by omega)
  have eqn : h*(lo+1)*(g*hi-h) =
      h*(hi+1)*(g*lo-h) + h*(g+h)*(hi-lo) := by grind
  omega

/-- The individual bounds on r and s before division by positive d. -/
theorem pointwise_envelope (b d r s : Int) (hb : 0 ≤ b) (hd : 0 < d)
    (hrs : r < s) (hx : 0 < d*r-b) (h : d*r*s = b*(r+s+1)-1) :
    d*r < 2*b+d ∧ d*s < b + b*(b+d) := by
  have fact := tail_product b d r s h
  have le := Int.mul_le_mul_of_nonneg_left (show r ≤ s by omega) (show 0 ≤ d by omega)
  have hy : 0 ≤ d*s-b := by omega
  constructor
  · by_cases hl : d*r-b < b+d
    · omega
    · have m1 := Int.mul_le_mul_of_nonneg_right (show b ≤ d*r-b by omega)
          (show 0 ≤ b+d by omega)
      have m2 := Int.mul_le_mul_of_nonneg_left (show b+d ≤ d*s-b by omega)
          (show 0 ≤ d*r-b by omega)
      omega
  · have fy := Int.mul_le_mul_of_nonneg_right (show 1 ≤ d*r-b by omega) hy
    simp at fy
    omega

/-- For x₀ ≤ x ≤ sqrt(K), x+K/x is decreasing after cross-multiplication. -/
theorem first_factor_dominates (x₀ x K : Int) (hp : 0 ≤ x) (hle : x₀ ≤ x)
    (hk : x*x ≤ K) : (K+x*x)*x₀ ≤ (K+x₀*x₀)*x := by
  have hi := Int.mul_le_mul_of_nonneg_left hle hp
  have diff := Int.mul_nonneg (show 0 ≤ x-x₀ by omega) (show 0 ≤ K-x*x₀ by omega)
  have eqn : (K+x₀*x₀)*x = (K+x*x)*x₀ + (x-x₀)*(K-x*x₀) := by grind
  omega

end Erdos470Tail

#print axioms Erdos470Tail.tail_partner
#print axioms Erdos470Tail.tail_product
#print axioms Erdos470Tail.q_ratio
#print axioms Erdos470Tail.pointwise_envelope
#print axioms Erdos470Tail.first_factor_dominates
