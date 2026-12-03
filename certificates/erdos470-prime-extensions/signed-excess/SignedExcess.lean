import Std

namespace Erdos470.SignedExcess

/-- The width bound converts a failed spacing test into a small deficiency. -/
theorem small_deficiency (d w M r : Int) (width : 2*M ≤ 3*w) (wpos : 0 ≤ w)
    (rc : 0 ≤ r) (failure : d*w < 6*M*r) : d < 9*r := by
  by_cases h : 9*r ≤ d
  · have h₁ := Int.mul_le_mul_of_nonneg_right h wpos
    have h₂ := Int.mul_le_mul_of_nonneg_left width (by omega : 0 ≤ 3*r)
    grind
  · omega

/-- The exact factor-product equation for two prime powers, with signed excess. -/
theorem axes (C X Y S E : Int) (hyp : C*X*Y=3*S*X+7*S*Y-S+12*E) :
    (C*X-7*S)*(C*Y-3*S)=21*S*S-C*(S-12*E) := by
  grind

/-- The product identity used by the independent last-prime elimination. -/
theorem terminal (t h s D q z E : Int) (coef : D=t*s-2*(t-1)*h)
    (hyp : z*(D*q+t*s)=s*(q+1)+(t-1)*E) :
    (s-D*z)*(D*q+t*s)=(t-1)*(2*h*s-D*E) := by
  grind

end Erdos470.SignedExcess
