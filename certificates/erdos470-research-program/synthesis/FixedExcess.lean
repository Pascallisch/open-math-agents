import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Algebra.GCDMonoid.Finset

open Finset

namespace Erdos470.FixedExcess

/-- Least common multiples of sets of distinct positive odd parts of e. -/
def obstructions (e : ℕ) : Finset ℕ :=
  ((((Icc 1 e).filter (fun x : ℕ => x % 2 = 1)).powerset).filter
    (fun s => ∑ d ∈ s, d = e)).image (fun s => s.lcm id)

/-- At a positive excess below n, the finite divisor tests depend only on e. -/
theorem weird_iff {n e : ℕ} (ho : Odd n) (he : 0 < e) (hlt : e < n)
    (hsig : ArithmeticFunction.sigma 1 n = 2 * n + e) :
    n.Weird ↔ ∀ a ∈ obstructions e, ¬ a ∣ n := by
  have hn : 0 < n := by omega
  have hs : (∑ d ∈ n.properDivisors, d) = n + e := by
    rw [ArithmeticFunction.sigma_one_apply] at hsig
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · intro hw a ha had
    obtain ⟨t, ht, rfl⟩ := mem_image.mp ha
    obtain ⟨htsub, hsum⟩ := mem_filter.mp ht
    have hparts := mem_powerset.mp htsub
    have htproper : t ⊆ n.properDivisors := by
      intro d hd
      have hdle := (mem_Icc.mp (mem_filter.mp (hparts hd)).1).2
      exact Nat.mem_properDivisors.mpr ⟨(lcm_dvd_iff.mp had d hd), by omega⟩
    apply hw.2
    refine ⟨hn, n.properDivisors \ t, sdiff_subset, ?_⟩
    have h := sum_sdiff htproper (f := fun d : ℕ => d)
    omega
  · intro havoid
    refine ⟨by unfold Nat.Abundant; omega, ?_⟩
    rintro ⟨_, s, hsprop, hsum⟩
    let t := n.properDivisors \ s
    have htprop : t ⊆ n.properDivisors := sdiff_subset
    have hte : (∑ d ∈ t, d) = e := by
      have h := sum_sdiff hsprop (f := fun d : ℕ => d)
      change (∑ d ∈ n.properDivisors \ s, d) = e
      omega
    have htb : t ⊆ (Icc 1 e).filter (fun x : ℕ => x % 2 = 1) := by
      intro d hd
      have hdn := (Nat.mem_properDivisors.mp (htprop hd)).1
      have hp := Nat.pos_of_dvd_of_pos hdn hn
      have hle := single_le_sum (f := fun d : ℕ => d) (fun _ _ => Nat.zero_le _) hd
      obtain ⟨k,hk⟩ := Odd.of_dvd_nat ho hdn
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega, by omega⟩, by omega⟩
    apply havoid (t.lcm id)
    · exact mem_image.mpr ⟨t, mem_filter.mpr ⟨mem_powerset.mpr htb, hte⟩, rfl⟩
    · exact lcm_dvd_iff.mpr (fun d hd => (Nat.mem_properDivisors.mp (htprop hd)).1)

set_option maxRecDepth 131072 in
set_option maxHeartbeats 4000000 in
theorem small_tables :
    obstructions 2 = ∅ ∧ obstructions 6 = {5} ∧ obstructions 10 = {9, 21} ∧
    obstructions 18 = {15, 17, 45, 65, 77} ∧
    obstructions 22 = {21, 57, 85, 105, 117, 195, 231, 315} := by
  decide +kernel

#print axioms weird_iff
#print axioms small_tables
end Erdos470.FixedExcess
