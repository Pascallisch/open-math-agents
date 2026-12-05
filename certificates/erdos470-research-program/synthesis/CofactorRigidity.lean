import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Ring.Parity

namespace Erdos470.CofactorRigidity

/-- Distinct odd bases across the open repeated-base interval need a shift
strictly exceeding the deficiency. The two interval bounds are the inputs. -/
theorem shift_gt_deficiency {d p q e : ℤ}
    (hd : 0 < d) (he : 0 < e) (hp : Odd p) (hq : Odd q)
    (lo : d*p+e < d*q) (hi : d*q < d*p+e+d) : d < e := by
  have hpq : p < q := by
    by_contra! h
    have := mul_le_mul_of_nonneg_left h hd.le
    omega
  have hgap : p+2 ≤ q := by
    obtain ⟨a,ha⟩ := hp
    obtain ⟨b,hb⟩ := hq
    omega
  have hbound := mul_le_mul_of_nonneg_left hgap hd.le
  linarith [show d*(p+2) = d*p+2*d by ring]

/-- A singleton and repeated odd base cannot coexist at excess two. -/
theorem no_collision_two {d p q : ℤ} (hd : 0 < d) (hp : Odd p) (hq : Odd q)
    (lo : d*p+2 < d*q) (hi : d*q < d*p+2+d) : False := by
  have hs := shift_gt_deficiency hd (by decide : (0:ℤ)<2) hp hq lo hi
  have h1 : d=1 := by omega
  subst d
  simp only [one_mul] at lo hi
  omega

#print axioms no_collision_two
end Erdos470.CofactorRigidity
