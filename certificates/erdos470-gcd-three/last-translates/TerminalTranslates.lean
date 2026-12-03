import Std

namespace Erdos470.TerminalTranslates

/-- Three translates of one interval fill the target interval at the last prime. -/
theorem cover (B : Nat → Prop) (L A h p x : Nat)
    (hold : ∀ y, L ≤ y → y + L ≤ A → B y)
    (hfirst : p + 2*L ≤ A+1) (hsecond : h + 2*L ≤ p+A+1)
    (hx : L ≤ x) (hy : x+L ≤ h+A) :
    B x ∨ (∃ y, B y ∧ x = p+y) ∨ (∃ y, B y ∧ x = h+y) := by
  by_cases a : x+L ≤ A
  · exact Or.inl (hold x hx a)
  · by_cases b : x+L ≤ p+A
    · exact Or.inr (Or.inl ⟨x-p, hold (x-p) (by omega) (by omega), by omega⟩)
    · exact Or.inr (Or.inr ⟨x-h, hold (x-h) (by omega) (by omega), by omega⟩)

/-- At deficiency six these numerical hypotheses imply both overlap conditions. -/
theorem six_bounds (h p A : Nat) (ha : A+6=h)
    (hlo : 442605462614 < 26*p) (hhi : 3*p < h) :
    p + 2*3326515 ≤ A+1 ∧ h + 2*3326515 ≤ p+A+1 := by omega

end Erdos470.TerminalTranslates
