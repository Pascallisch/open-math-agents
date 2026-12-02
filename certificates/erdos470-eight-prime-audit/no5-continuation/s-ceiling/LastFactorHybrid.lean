import Init

namespace Erdos470Tail

private def P (a b c t : Int) : Int := a*t^2+b*t+c

/-- An upward quadratic at an interior integer is at most one endpoint value. -/
theorem quadratic_endpoint_max (a b c L q H : Int)
    (ha : 0 ≤ a) (hl : L ≤ q) (hu : q ≤ H) :
    P a b c q ≤ P a b c L ∨ P a b c q ≤ P a b c H := by
  unfold P
  by_cases hs : a*(q+L)+b ≤ 0
  · left
    have ht := Int.mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ q-L by omega) hs
    grind
  · right
    have m := Int.mul_nonneg ha (show 0 ≤ H-L by omega)
    have slope : 0 ≤ a*(H+q)+b := by grind
    have ht := Int.mul_nonneg (show 0 ≤ H-q by omega) slope
    grind

/-- The test excluding a candidate x is quadratic in the second factor q. -/
theorem divisor_threshold_quadratic (h g q x S : Int) :
    let b := h*(q+1)
    let d := g*q-h
    b*(b+d)-d-x*(d*S-b) =
      P (h*(h+g)) (h*(h+g)-g-x*(g*S-h)) (h+x*h*(S+1)) q := by
  unfold P
  grind

/-- Fixing x gives a product identity for the two remaining variables q,r. -/
theorem small_divisor_identity (h g q r x : Int) (hx : x=(g*q-h)*r-h*(q+1)) :
    (g*q-h)*(g*r-h) = h*(h+g)+g*x := by
  rw [hx]
  grind

end Erdos470Tail

#print axioms Erdos470Tail.quadratic_endpoint_max
#print axioms Erdos470Tail.divisor_threshold_quadratic
#print axioms Erdos470Tail.small_divisor_identity
