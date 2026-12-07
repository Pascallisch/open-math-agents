import Mathlib.Tactic.Ring

namespace TwoSquareWeightedShift

/-- The exact integral quotient for the (2,2) profile. Set B = Dp-l and u = Bp²-Lq. -/
theorem positive_remainder (D l p q : ℤ) :
    let B := D*p - l
    let s := l + D
    let L := l*p + s
    let u := B*p^2 - L*q
    l^3*u + s^2*(D*s+l^2) =
      L*(D*((l*p)^2-s*(l*p)+s^2)-l^2*(l*p-s)-l^3*q) := by
  dsimp
  ring

/-- The same u is computed from the true positive shift. -/
theorem square_shift (D l p q : ℤ) :
    let B := D*p - l
    let A := B-D
    let L := l*(p+1)+D
    let u := B*p^2 - L*q
    let C := A*(p^2+p+1)*(q^2+q+1)-B*p^2*q^2
    C = u*(q+1)-L ∧ u*q^2 = A*(p^2+p+1)+C*(q-1) := by
  dsimp
  constructor <;> ring

end TwoSquareWeightedShift
