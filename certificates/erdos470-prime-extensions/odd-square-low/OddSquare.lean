import Std

namespace Erdos470.OddSquare

/-- The two forbidden square-prime residue classes for a divisor sum coprime to 7. -/
theorem seven :
  ∀ p : Fin 7, (p.val^2 + p.val + 1) % 7 = 0 ↔ p.val = 2 ∨ p.val = 4 := by decide

/-- A base congruent to one modulo three contributes exactly one factor of three. -/
theorem three :
  ∀ p : Fin 9, p.val % 3 = 1 → (p.val^2 + p.val + 1) % 9 = 3 := by decide

/-- Modulo four, exactly the 1 modulo 4 bases contribute a sign for a square. -/
theorem four :
  ∀ p : Fin 4, p.val % 2 = 1 → ((p.val^2 + p.val + 1) % 4 = 3 ↔ p.val = 1) := by decide

end Erdos470.OddSquare
