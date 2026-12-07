import Mathlib.Tactic.Ring

namespace ActualExcessCrossing

/-- The divisor-sum geometry is (q-1)F=qP-1, with P=q^a and F=σ(P). -/
theorem multiplier (q H S F P E : ℤ)
    (geom : (q - 1) * F = q * P - 1) (excess : E = S * F - 2 * H * P) :
    q * S - 2 * (q - 1) * H = 2 * H - q * (2 * H - S) ∧
    (q * S - 2 * (q - 1) * H) * P = S + (q - 1) * E ∧
    (q * S - 2 * (q - 1) * H) * F = 2 * H + q * E := by
  refine ⟨by ring, ?_, ?_⟩
  · rw [excess]
    calc
      _ = S * (q * P - 1) - 2 * (q - 1) * H * P + S := by ring
      _ = S * ((q - 1) * F) - 2 * (q - 1) * H * P + S := by rw [geom]
      _ = _ := by ring
  · rw [excess]
    calc
      _ = q * S * F - 2 * H * ((q - 1) * F) := by ring
      _ = q * S * F - 2 * H * (q * P - 1) := by rw [geom]
      _ = _ := by ring

/-- P and R denote two complete prime powers. C denotes the actual scaled excess. -/
theorem pair_numerator (A B C p q P R : ℤ)
    (exact_shift : A * (p * P - 1) * (q * R - 1) -
        B * P * R * (p - 1) * (q - 1) = C * (p - 1) * (q - 1)) :
    (A * p * q - B * (p - 1) * (q - 1)) * P * R =
        A * (p * P + q * R - 1) + C * (p - 1) * (q - 1) := by
  calc
    _ = (A * (p * P - 1) * (q * R - 1) - B * P * R * (p - 1) * (q - 1)) +
        A * (p * P + q * R - 1) := by ring
    _ = _ := by rw [exact_shift]; ring

/-- The cubic obstruction compares two integers equal modulo p³. -/
theorem cubic_congruence (D L J A p q : ℤ) :
    (D ^ 2 - L * J) * p ^ 3 =
      (D ^ 2 * p ^ 3 - A * L * q) - L * (J * p ^ 3 - A * q) := by ring

end ActualExcessCrossing
