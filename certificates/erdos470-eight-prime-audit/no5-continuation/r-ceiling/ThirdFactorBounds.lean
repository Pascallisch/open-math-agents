import Init

namespace Erdos470Tail

/-- Combine the established d*r < 2*b+d bound with the hypothesized large r. -/
theorem large_third_forces_q (g h q r R : Int) (hd : 0 ≤ g*q-h) (hr : R ≤ r)
    (upper : (g*q-h)*r < 2*(h*(q+1))+(g*q-h)) :
    ((R-1)*g-2*h)*q < (R+1)*h := by
  have step := Int.mul_le_mul_of_nonneg_left hr hd
  grind

end Erdos470Tail

#print axioms Erdos470Tail.large_third_forces_q
