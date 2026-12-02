import Init

namespace Erdos470Tail

/-- The last two factors give an explicit upper estimate for their product. -/
theorem balanced_product (b d H r s : Int) (hb : 0 ≤ b) (hr : H ≤ r) (hs : H ≤ s)
  (eqn : d*r*s = b*(r+s+1)-1) : (d*H-b)*(r*s) ≤ b*H*(H+1)-H := by
  have both := Int.mul_nonneg (show 0 ≤ r-H by omega) (show 0 ≤ s-H by omega)
  have weighted := Int.mul_nonneg hb both
  have id : b*H*(H+1)-H-(d*H-b)*(r*s) = b*((r-H)*(s-H)) := by
    calc
      _ = b*((r-H)*(s-H)) + H*(b*(r+s+1)-1-d*r*s) := by grind
      _ = _ := by rw [eqn]; grind
  omega

/-- Under the stated linear q threshold, the product lies below the odd-product modulus. -/
theorem high_q_unique_interval (h g q r s : Int) (hh : 0 < h) (hq : 0 < q)
  (hr : q < r) (hs : q < s) (cut : 8*h+2 ≤ (4*g-1)*q)
  (eqn : (g*q-h)*r*s = h*(q+1)*(r+s+1)-1) : 0 < r*s ∧ r*s < 4*(h*(q+1)) := by
  let H := q+1
  let b := h*(q+1)
  let d := g*q-h
  have hH : 0 < H := by dsimp [H]; omega
  have hb : 0 < b := Int.mul_pos hh hH
  have linear : q+2 ≤ 4*(g*q-2*h) := by grind
  have factor := Int.mul_le_mul_of_nonneg_left linear (show 0 ≤ q+1 by omega)
  have sign : 0 < H*(H+1) := Int.mul_pos hH (by omega)
  have threshold : H*(H+1) ≤ 4*(d*H-b) := by
    dsimp [H,d,b]
    grind
  have hF : 0 ≤ d*H-b := by omega
  have hG := Int.mul_le_mul_of_nonneg_left threshold (show 0 ≤ b by omega)
  have estimate := balanced_product b d H r s (by omega)
    (by dsimp [H]; omega) (by dsimp [H]; omega) eqn
  constructor
  · exact Int.mul_pos (by omega) (by omega)
  · change r*s < 4*b
    by_cases done : r*s < 4*b
    · exact done
    · have reverse := Int.mul_le_mul_of_nonneg_left (show 4*b ≤ r*s by omega) hF
      grind

/-- Even successors force the product of the last two factors into a single residue when an inverse exists. -/
theorem odd_product_congruence (b d r s i j : Int) (hr : r=2*i+1) (hs : s=2*j+1)
  (eqn : d*r*s = b*(r+s+1)-1) : 4*b ∣ (b+d)*(r*s)+1 := by
  refine ⟨(i+1)*(j+1),?_⟩
  calc
    _ = b*((r+1)*(s+1)) := by grind
    _ = _ := by rw [hr,hs]; grind

end Erdos470Tail

#print axioms Erdos470Tail.balanced_product
#print axioms Erdos470Tail.high_q_unique_interval
#print axioms Erdos470Tail.odd_product_congruence
