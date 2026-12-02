import Init

namespace Erdos470Tail

private theorem product_mono {a b c d : Int} (ha : 0 ≤ a) (hab : a ≤ b)
    (hcd : c ≤ d) (hd : 0 ≤ d) : a*c ≤ b*d := by
  have h₁ := Int.mul_le_mul_of_nonneg_left hcd ha
  have h₂ := Int.mul_le_mul_of_nonneg_right hab hd
  omega

private theorem scale_one (k v : Int) (h : k ≤ v) : k*(v+1) ≤ (k+1)*v := by grind

/-- A product of four reciprocal abundancy factors decreases when its inputs increase. -/
theorem scale_four (k p q r s : Int) (hk : 0 ≤ k)
    (hp : k ≤ p) (hq : k ≤ q) (hr : k ≤ r) (hs : k ≤ s) :
    k^4*((p+1)*(q+1)*(r+1)*(s+1)) ≤ (k+1)^4*(p*q*r*s) := by
  have l₁ := Int.mul_nonneg hk (show 0 ≤ p+1 by omega)
  have l₂ := Int.mul_nonneg hk (show 0 ≤ q+1 by omega)
  have l₃ := Int.mul_nonneg hk (show 0 ≤ r+1 by omega)
  have u₂ := Int.mul_nonneg (show 0 ≤ k+1 by omega) (show 0 ≤ q by omega)
  have u₃ := Int.mul_nonneg (show 0 ≤ k+1 by omega) (show 0 ≤ r by omega)
  have u₄ := Int.mul_nonneg (show 0 ≤ k+1 by omega) (show 0 ≤ s by omega)
  have left := product_mono l₁ (scale_one k p hp) (scale_one k q hq) u₂
  have right := product_mono l₃ (scale_one k r hr) (scale_one k s hs) u₄
  have bound := product_mono (Int.mul_nonneg l₁ l₂) left right (Int.mul_nonneg u₃ u₄)
  grind

theorem first_prime_upper (p q r s : Int) (hp : 0 < p) (hpq : p ≤ q)
    (hqr : q ≤ r) (hrs : r ≤ s)
    (eqn : 16588800*((p+1)*(q+1)*(r+1)*(s+1)) = 16588957*(p*q*r*s)+1) :
    p < 500000 := by
  by_cases h : p < 500000
  · exact h
  · have four := scale_four 500000 p q r s (by decide) (by omega) (by omega) (by omega) (by omega)
    have lhs := Int.mul_le_mul_of_nonneg_left four (show (0:Int) ≤ 16588800 by decide)
    have t := Int.mul_pos (Int.mul_pos (Int.mul_pos hp (show 0 < q by omega))
                         (show 0 < r by omega)) (show 0 < s by omega)
    have c : (16588800:Int)*500001^4 < (16588957:Int)*500000^4 := by decide
    have rhs := Int.mul_lt_mul_of_pos_right c t
    have key : 16588800*((500000:Int)^4*((p+1)*(q+1)*(r+1)*(s+1))) =
        (16588957*(p*q*r*s)+1)*500000^4 := by
      calc
        _ = (16588800*((p+1)*(q+1)*(r+1)*(s+1)))*500000^4 := by grind
        _ = _ := by rw [eqn]
    grind

/-- The partner equation forces the linear coefficient 157p−A to be positive. -/
theorem first_prime_lower (p q r s : Int) (hp : 0 < p) (hq : 0 < q)
    (hr : 0 < r) (hs : 0 < s)
    (eqn : 16588800*((p+1)*(q+1)*(r+1)*(s+1)) = 16588957*(p*q*r*s)+1) :
    105661 < p := by
  let h := 16588800*(p+1)
  let g := 157*p-16588800
  let d := g*q-h
  have hh : 0 < h := Int.mul_pos (by decide) (show 0 < p+1 by omega)
  have hb := Int.mul_pos hh (show 0 < q+1 by omega)
  have big := Int.mul_le_mul_of_nonneg_right (show 1 ≤ h*(q+1) by omega)
       (show 0 ≤ r+s+1 by omega)
  simp at big
  have de : d*r*s = h*(q+1)*(r+s+1)-1 := by
    dsimp [d, g, h]
    grind
  have hd : 0 < d := by
    by_cases hpos : 0 < d
    · exact hpos
    · have prod₁ := Int.mul_le_mul_of_nonneg_right (show d ≤ 0 by omega) (show 0 ≤ r by omega)
      simp at prod₁
      have prod₂ := Int.mul_le_mul_of_nonneg_right prod₁ (show 0 ≤ s by omega)
      simp at prod₂
      omega
  have hg : 0 < g := by
    by_cases hpos : 0 < g
    · exact hpos
    · have prod₁ := Int.mul_le_mul_of_nonneg_right (show g ≤ 0 by omega) (show 0 ≤ q by omega)
      simp at prod₁
      dsimp [d] at hd
      omega
  dsimp [g] at hg
  omega

theorem second_cubic (h c q r s : Int) (hh : 0 < h) (hq : 0 < q)
    (hqr : q ≤ r) (hrs : r ≤ s)
    (eqn : h*(q+1)*(r+1)*(s+1) = c*q*r*s+1) :
    c*q^3 < h*(q+1)^3 := by
  have l := Int.mul_nonneg (show 0 ≤ q by omega) (show 0 ≤ r+1 by omega)
  have u := Int.mul_nonneg (show 0 ≤ q+1 by omega) (show 0 ≤ s by omega)
  have pair := product_mono l (scale_one q r hqr) (scale_one q s (by omega)) u
  have terms := Int.mul_pos hh (show 0 < q+1 by omega)
  have lhs := Int.mul_le_mul_of_nonneg_left pair (show 0 ≤ h*(q+1) by omega)
  have qs := Int.mul_pos hq hq
  have key : (c*q*r*s+1)*(q*q) =
      h*(q+1)*(q*(r+1)*(q*(s+1))) := by
    calc
      _ = (h*(q+1)*(r+1)*(s+1))*(q*q) := by rw [eqn]
      _ = _ := by grind
  by_cases ok : c*q^3 < h*(q+1)^3
  · exact ok
  · have rev := Int.mul_le_mul_of_nonneg_right (show h*(q+1)^3 ≤ c*q^3 by omega)
          (Int.mul_nonneg (show 0 ≤ r by omega) (show 0 ≤ s by omega))
    grind

theorem first_prime_minimum (p : Int) (hp : 105661 < p)
    (h₂ : p % 2 ≠ 0) (h₃ : p % 3 ≠ 0) (h₅ : p % 5 ≠ 0) : 105667 ≤ p := by
  by_cases large : 105667 ≤ p
  · exact large
  · have small : p = 105662 ∨ p = 105663 ∨ p = 105664 ∨ p = 105665 ∨ p = 105666 := by omega
    rcases small with eq | eq | eq | eq | eq
    · subst p; exact (h₂ (by decide)).elim
    · subst p; exact (h₃ (by decide)).elim
    · subst p; exact (h₂ (by decide)).elim
    · subst p; exact (h₅ (by decide)).elim
    · subst p; exact (h₂ (by decide)).elim

theorem successor_common_divisor (k a b p q r s : Int)
    (hb : k ∣ b) (hp : k ∣ (p+1))
    (eqn : a*(p+1)*(q+1)*(r+1)*(s+1) = b*p*q*r*s+1) : k ∣ 1 := by
  obtain ⟨u, hu⟩ := hb
  obtain ⟨v, hv⟩ := hp
  refine ⟨a*v*(q+1)*(r+1)*(s+1)-u*p*q*r*s, ?_⟩
  calc
    1 = a*(p+1)*(q+1)*(r+1)*(s+1)-b*p*q*r*s := by omega
    _ = _ := by rw [hu, hv]; grind

end Erdos470Tail

#print axioms Erdos470Tail.scale_four
#print axioms Erdos470Tail.first_prime_upper

#print axioms Erdos470Tail.first_prime_lower

#print axioms Erdos470Tail.second_cubic

#print axioms Erdos470Tail.first_prime_minimum
#print axioms Erdos470Tail.successor_common_divisor
