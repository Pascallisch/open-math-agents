import Std

namespace Erdos470.TypeA

/-- Holding the triple product fixed and lowering the two smaller coordinates
increases the product of the successor factors, after clearing denominators. -/
theorem successor_product_bound {l m z w t : Int}
    (hl : 0 ≤ l) (hm : 0 ≤ m) (hlz : l ≤ z) (hmw : m ≤ w)
    (hzt : z ≤ t) (hwt : w ≤ t) :
    l*m*((z+1)*(w+1)*(t+1)) ≤ (l+1)*(m+1)*(z*w*t+l*m) := by
  have hdiff : 0 ≤ z*t-l*m := Int.sub_nonneg.mpr (Int.mul_le_mul hlz (by omega) hm (by omega))
  have a : 0 ≤ (l+1)*(w-m)*(z*t-l*m) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) hdiff
  have b : 0 ≤ m*(w+1)*(z-l)*(t-l) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hm (by omega)) (by omega)) (by omega)
  apply Int.le_of_sub_nonneg
  have hid : (l+1)*(m+1)*(z*w*t+l*m)-l*m*((z+1)*(w+1)*(t+1)) =
      (l+1)*(w-m)*(z*t-l*m) + m*(w+1)*(z-l)*(t-l) := by grind
  rw [hid]
  exact Int.add_nonneg a b

/-- The integral numerator bound used to compute the maximum candidate tail
product; the counting program checks that its coefficient on the left is positive. -/
theorem tail_product_bound {l m z w t B C E : Int}
    (hl : 0 ≤ l) (hm : 0 ≤ m) (hlz : l ≤ z) (hmw : m ≤ w)
    (hzt : z ≤ t) (hwt : w ≤ t) (hC : 0 ≤ C)
    (heq : B*(z*w*t)+E = C*((z+1)*(w+1)*(t+1))) :
    (B*l*m-C*(l+1)*(m+1))*(z*w*t) ≤ l*m*(C*(l+1)*(m+1)-E) := by
  have hb := Int.mul_le_mul_of_nonneg_left (successor_product_bound hl hm hlz hmw hzt hwt) hC
  have key : B*(l*m)*(z*w*t)+(l*m)*E ≤ C*(l+1)*(m+1)*(z*w*t)+(l*m)*(C*(l+1)*(m+1)) := by
    calc B*(l*m)*(z*w*t)+(l*m)*E = (l*m)*(B*(z*w*t)+E) := by grind
      _ = (l*m)*(C*((z+1)*(w+1)*(t+1))) := by rw [heq]
      _ = C*(l*m*((z+1)*(w+1)*(t+1))) := by grind
      _ ≤ C*((l+1)*(m+1)*(z*w*t+l*m)) := hb
      _ = C*(l+1)*(m+1)*(z*w*t)+(l*m)*(C*(l+1)*(m+1)) := by grind
  have lhs : (B*l*m-C*(l+1)*(m+1))*(z*w*t) =
      B*(l*m)*(z*w*t)-C*(l+1)*(m+1)*(z*w*t) := by grind
  have rhs : l*m*(C*(l+1)*(m+1)-E) = (l*m)*(C*(l+1)*(m+1))-(l*m)*E := by grind
  rw [lhs,rhs]
  omega

/-- The product residue used in the census follows from the three odd tail coordinates. -/
theorem successor_product_modulus {z w t B C E : Int}
    (hz : ∃ a, z=2*a+1) (hw : ∃ a, w=2*a+1) (ht : ∃ a, t=2*a+1)
    (heq : B*(z*w*t)+E=C*((z+1)*(w+1)*(t+1))) : 8*C ∣ B*(z*w*t)+E := by
  rcases hz with ⟨a,ha⟩
  rcases hw with ⟨b,hb⟩
  rcases ht with ⟨c,hc⟩
  refine ⟨(a+1)*(b+1)*(c+1), ?_⟩
  rw [heq,ha,hb,hc]
  grind

#print axioms successor_product_modulus
#print axioms successor_product_bound
#print axioms tail_product_bound
end Erdos470.TypeA
