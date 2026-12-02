import Std

namespace Erdos470.PrimeSum

/-- Four odd remaining coordinates provide the fixed-per-x product modulus. -/
theorem fixed_modulus {C A E y z w t : Int}
    (hy : ∃ a, y = 2*a+1) (hz : ∃ a, z = 2*a+1)
    (hw : ∃ a, w = 2*a+1) (ht : ∃ a, t = 2*a+1)
    (hs : C*y*z*(w*t)+E = A*((y+1)*(z+1)*(w+1)*(t+1))) :
    16*A ∣ C*y*z*(w*t)+E := by
  rcases hy with ⟨i,hi⟩
  rcases hz with ⟨j,hj⟩
  rcases hw with ⟨p,hp⟩
  rcases ht with ⟨q,hq⟩
  refine ⟨(i+1)*(j+1)*(p+1)*(q+1), ?_⟩
  rw [hs,hi,hj,hp,hq]
  grind

/-- The y+1 and z+1 divisibility checks of the native verifier. -/
theorem two_successor_tests {M C R x y z d k : Int} (hz : z = x+y+d)
    (hy : y+1 ∣ C*y*z*R + (M+x+y+k))
    (hz1 : z+1 ∣ C*y*z*R + (M+x+y+k)) :
    (y+1 ∣ C*(x+d-1)*R - (M+x+k-1)) ∧
    (z+1 ∣ C*(x+d+1)*R + (M+k-d-1)) := by
  rcases hy with ⟨a,ha⟩
  rcases hz1 with ⟨b,hb⟩
  constructor
  · refine ⟨C*R*(z-1)+1-a, ?_⟩
    calc C*(x+d-1)*R-(M+x+k-1) = (y+1)*(C*R*(z-1)+1) - (C*y*z*R+(M+x+y+k)) := by rw [hz]; grind
      _ = (y+1)*(C*R*(z-1)+1-a) := by rw [ha]; grind
  · refine ⟨b-(C*R*(y-1)+1), ?_⟩
    calc C*(x+d+1)*R+(M+k-d-1) = (C*y*z*R+(M+x+y+k)) - (z+1)*(C*R*(y-1)+1) := by rw [hz]; grind
      _ = (z+1)*(b-(C*R*(y-1)+1)) := by rw [hb]; grind

/-- The pair-product floor follows solely from positivity and the exact excess. -/
theorem geometric_floor {A D E w t : Int} (ha : 0 < A) (hw : 0 < w)
    (ht : 0 < t) (he : E < A) (hd : D*(w*t)+E = A*(w+t+1)) :
    4*A*A < D*D*(w*t) := by
  have hsum : 0 < A*(w+t) := Int.mul_pos ha (by omega)
  have lhs : D*(w*t) = A*(w+t)+(A-E) := by
    have : A*(w+t+1)=A*(w+t)+A := by grind
    omega
  have hpos : 0 < (D*(w*t)-A*(w+t))*(D*(w*t)+A*(w+t)) :=
    Int.mul_pos (by omega) (by omega)
  have sq : 0 ≤ (w-t)*(w-t) := by
    have h : (w-t)*(w-t) = (w-t)^2 := by grind
    rw [h]
    exact Int.sq_nonneg _
  have hsq : 0 ≤ (A*A)*((w-t)*(w-t)) :=
    Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt ha) (Int.le_of_lt ha)) sq
  have ident : (D*D*(w*t)-4*A*A)*(w*t) =
      (D*(w*t)-A*(w+t))*(D*(w*t)+A*(w+t)) + (A*A)*((w-t)*(w-t)) := by grind
  have total : 0 < (D*D*(w*t)-4*A*A)*(w*t) := by rw [ident]; omega
  by_cases good : 4*A*A < D*D*(w*t)
  · exact good
  · have nonpos : D*D*(w*t)-4*A*A ≤ 0 := by omega
    have contra := Int.mul_nonpos_of_nonpos_of_nonneg nonpos (Int.le_of_lt (Int.mul_pos hw ht))
    omega

/-- This shard's first two-successor hit fails the exact integral sum test. -/
theorem first_product_rejected :
    let M : Int := 815634435
    let x : Int := 840322051
    let y : Int := 861596027
    let z : Int := 1701918079
    let A := (2*M-6)*(x+1)*(y+1)*(z+1)
    let D := 2*M*x*y*z-A
    ¬ A ∣ D*6569041610689900261+2517552510 := by decide

#print axioms fixed_modulus
#print axioms two_successor_tests
#print axioms geometric_floor
#print axioms first_product_rejected
end Erdos470.PrimeSum
