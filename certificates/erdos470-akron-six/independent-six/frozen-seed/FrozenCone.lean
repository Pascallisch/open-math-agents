import Std

namespace Erdos470.FrozenCone

/-- Extending a proper-divisor sublist by a prime-power block increases its
width by at least the numerical size of that block times the old width. -/
theorem lifted_width {T delta v s : Int}
    (hT : 0 ≤ T) (hdelta : 0 ≤ delta) (hv : 1 ≤ v) (hs : v ≤ s) :
    v*(T-delta) ≤ T*s-delta := by
  have h₁ := Int.mul_nonneg hT (show 0 ≤ s-v by omega)
  have h₂ := Int.mul_nonneg hdelta (show 0 ≤ v-1 by omega)
  have hid : T*s-delta-v*(T-delta)=T*(s-v)+delta*(v-1) := by grind
  omega

/-- Increasing a free exponent by one changes the list total from T to
rT+K while the numerical prefix is multiplied by its prime r. -/
theorem free_exponent_width {T r K delta : Int}
    (hr : 1 ≤ r) (hK : 0 ≤ K) (hd : 0 ≤ delta) :
    r*(T-delta) ≤ (r*T+K)-delta := by
  have h := Int.mul_nonneg (show 0 ≤ r-1 by omega) hd
  have hid : (r*T+K)-delta-r*(T-delta)=K+(r-1)*delta := by grind
  omega

/-- The fixed G bound therefore passes to the appended block. -/
theorem propagate {G T delta v s M g : Int}
    (hG : 0 ≤ G) (hT : 0 ≤ T) (hdelta : 0 ≤ delta) (hv : 1 ≤ v) (hs : v ≤ s)
    (hstart : 2*M*g ≤ G*(T-delta)) :
    2*(M*v)*g ≤ G*(T*s-delta) := by
  have hleft := Int.mul_le_mul_of_nonneg_left hstart (show 0 ≤ v by omega)
  have hright := Int.mul_le_mul_of_nonneg_left (lifted_width hT hdelta hv hs) hG
  calc 2*(M*v)*g = v*(2*M*g) := by grind
    _ ≤ v*(G*(T-delta)) := hleft
    _ = G*(v*(T-delta)) := by grind
    _ ≤ G*(T*s-delta) := hright

/-- Dividing a positive last-prefix deficit D by the fixed lower divisor G
is avoided in this cleared integer version of the last-prime bound. -/
theorem last_prime_fits {q D G B g C : Int}
    (hq : 0 ≤ q) (hg : 0 < g) (hG : 0 < G) (hDG : G ≤ D)
    (habundant : q*D < B) (hwidth : B*g ≤ G*C) : q*g < C := by
  have hbound : q*G < B := Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_left hDG hq) habundant
  have hscaled := Int.mul_lt_mul_of_pos_right hbound hg
  have hid : G*(q*g)=(q*G)*g := by grind
  apply Int.lt_of_mul_lt_mul_left (a := G) (h := Int.le_of_lt hG)
  omega

/-- Comparison of the full lifted list sum with the candidate's excess. -/
theorem upper_endpoint {A Sa t St L E : Int}
    (hA : 0 ≤ A) (hL : L ≤ A) (hdef : 1 ≤ 2*t-St)
    (hE : E=Sa*St-2*(A*t)) : E ≤ (Sa-A)*St-L := by
  have hgap := Int.mul_le_mul_of_nonneg_left hdef hA
  have hid : (Sa-A)*St-E=A*(2*t-St) := by rw [hE]; grind
  omega

#print axioms lifted_width
#print axioms free_exponent_width
#print axioms propagate
#print axioms last_prime_fits
#print axioms upper_endpoint
end Erdos470.FrozenCone
