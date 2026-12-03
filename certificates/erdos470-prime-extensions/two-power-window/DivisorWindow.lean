import Std

namespace Erdos470.DivisorWindow

def baseDivisors : List Nat := [1,3,7,9,21,27,49,63,81,147,189,441,567,1323]
def holes : List Nat := [2,5,6,14,15,18,23,26,42,45,54,126,135]
def subsetBits (ds : List Nat) : Nat :=
  ds.foldl (fun b d => Nat.lor b (b <<< d)) 1
def missingBits : Nat :=
  (holes ++ holes.map (fun h => 2928 - h)).foldl (fun b d => b + (1 <<< d)) 0

set_option maxRecDepth 10000 in
theorem exact_base_bits :
    subsetBits baseDivisors = (1 <<< 2929) - 1 - missingBits := by decide

theorem extend_interval (A : Nat → Prop) (L T d x : Nat)
    (hA : ∀ y, L ≤ y → y + L ≤ T → A y) (hd : d + 2*L ≤ T + 1)
    (hlo : L ≤ x) (hhi : x + L ≤ T + d) :
    A x ∨ ∃ y, A y ∧ x = y + d := by
  by_cases h : x + L ≤ T
  · exact Or.inl (hA x hlo h)
  · exact Or.inr ⟨x-d, hA (x-d) (by omega) (by omega), by omega⟩

theorem initial_width (M T : Nat) (hM : 3969 ≤ M) (hT : 2928*M ≤ 3969*T) :
    2*M + 813 ≤ 3*T := by omega

/-- M=189u. These weights cover the largest new entries in each extension. -/
theorem extension_bounds (u w : Nat) (hw : 126*u ≤ w) :
    (81*u ≤ w ∧ 189*u ≤ w+81*u) ∧
    (49*u ≤ w ∧ 147*u ≤ w+49*u ∧ 189*u ≤ w+49*u+147*u ∧
      441*u ≤ w+49*u+147*u+189*u) := by omega

/-- A failed prime-spacing test and eventual abundance imply a lower bound on rank. -/
theorem rank_from_gap (M u width δ p r : Nat) (hd : 0 < δ)
    (hgap : width*u < 3*p) (hab : δ*p < 2*(M*u)*r) :
    δ*width < 6*M*r := by
  have h : (δ*width)*u < (6*M*r)*u := calc
    (δ*width)*u = δ*(width*u) := by ac_rfl
    _ < δ*(3*p) := Nat.mul_lt_mul_of_pos_left hgap hd
    _ = 3*(δ*p) := by ac_rfl
    _ < 3*(2*(M*u)*r) := Nat.mul_lt_mul_of_pos_left hab (by decide)
    _ = (6*M*r)*u := by
      rw [show (6 : Nat) = 3*2 by decide]
      ac_rfl
  exact Nat.lt_of_mul_lt_mul_right h

end Erdos470.DivisorWindow
