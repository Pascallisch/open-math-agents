import Std

namespace Erdos470.RepeatedTerminal

/-- Algebra behind the exact geometric-sum test for a deficient cofactor. -/
theorem geometric_identity (h s d q Q G E : Int) (deficiency : d=2*h-s)
    (geometric : Q=1+(q-1)*G) (sigma : E=s*(G+Q)-2*h*Q) :
    d+E=(2*h-d*q)*G := by
  grind

/-- When E < dq and the last prime repeats, q is the Euclidean quotient. -/
theorem unique_quotient (h d q G E K : Int) (hp : 1 ≤ q) (kp : 0 < K)
    (repeats : q+1 ≤ G) (id : d+E=K*G) (decomp : 2*h=d*q+K) (small : E<d*q) :
    d*q < 2*h ∧ 2*h < d*(q+1) := by
  by_cases bad : d ≤ K
  · have h₁ := Int.mul_le_mul_of_nonneg_left repeats (by omega : 0 ≤ K)
    have h₂ := Int.mul_le_mul_of_nonneg_right bad (by omega : 0 ≤ q+1)
    grind
  · grind

end Erdos470.RepeatedTerminal
