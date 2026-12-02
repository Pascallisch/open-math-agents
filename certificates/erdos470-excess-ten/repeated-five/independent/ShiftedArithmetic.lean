import Std

namespace Erdos470.ShiftedCrt

/-- The cleared upper bound for the two remaining successor factors. It applies
with e=8 at a free limiting node and e=40 at a fixed-power node. -/
theorem successor_cap {A D e l p q : Int}
    (hl : 0 ≤ l) (hp : l ≤ p) (hq : l ≤ q) (hAD : 0 ≤ A+D)
    (he : e ≤ A*(p+q+1)-D*(p*q)) :
    (D*l-A)*((p+1)*(q+1)) ≤ ((A+D)*l-e)*(l+1) := by
  have h₁ : 0 ≤ (A+D)*((p-l)*(q-l)) :=
    Int.mul_nonneg hAD (Int.mul_nonneg (by omega) (by omega))
  have h₂ : 0 ≤ (l+1)*((A*(p+q+1)-D*(p*q))-e) :=
    Int.mul_nonneg (by omega) (by omega)
  have hid : ((A+D)*l-e)*(l+1)-(D*l-A)*((p+1)*(q+1)) =
      (A+D)*((p-l)*(q-l)) + (l+1)*((A*(p+q+1)-D*(p*q))-e) := by grind
  omega

/-- The shifted cofactor can be recovered from X and L. -/
theorem recover_cofactor {X u m L : Int}
    (hL : L=5*u-m) (hX : X*L=u+5) :
    m=(5*X-1)*L-25 ∧ 8*u=8*(X*L-5) := by
  constructor
  · calc m = 5*u-L := by omega
      _ = 5*(X*L-5)-L := by rw [hX]; grind
      _ = (5*X-1)*L-25 := by grind
  · rw [hX]; grind

/-- Odd final primes give the divisor-sum prefix congruence. -/
theorem divisor_sum_congruence {s X L p q : Int}
    (hp : ∃ u, p=2*u+1) (hq : ∃ u, q=2*u+1)
    (hs : s*((p+1)*(q+1))=8*(X*L-5)) : s ∣ 2*X*L-10 := by
  rcases hp with ⟨u,hu⟩
  rcases hq with ⟨v,hv⟩
  refine ⟨(u+1)*(v+1), ?_⟩
  have h4 : 4*(s*((u+1)*(v+1)))=4*(2*(X*L)-10) := by
    calc 4*(s*((u+1)*(v+1))) = s*((p+1)*(q+1)) := by rw [hu,hv]; grind
      _ = 8*(X*L-5) := hs
      _ = 4*(2*(X*L)-10) := by grind
  have hbase : 2*(X*L)-10=s*((u+1)*(v+1)) := by omega
  calc 2*X*L-10 = 2*(X*L)-10 := by grind
    _ = s*((u+1)*(v+1)) := hbase

#print axioms successor_cap
#print axioms recover_cofactor
#print axioms divisor_sum_congruence
end Erdos470.ShiftedCrt
