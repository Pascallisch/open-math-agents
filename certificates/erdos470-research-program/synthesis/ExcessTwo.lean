/-
This proves the excess-two implication using the actual Mathlib `Nat.Weird`
and `ArithmeticFunction.sigma` used by Erdős 470, not a substitute definition.
Checked with Lean 4.33.1 and the local Mathlib checkout.  `#print axioms` at
end reports only propext, Classical.choice, and Quot.sound.  No witness is
constructed here.
-/
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace ExcessTwo

/-- A finite set of odd naturals cannot have sum 2. -/
theorem odd_finset_sum_ne_two (s : Finset ℕ) (hodd : ∀ x ∈ s, Odd x) :
    (∑ x ∈ s, x) ≠ 2 := by
  intro hsum
  have hsub : s ⊆ {1} := by
    intro x hx
    have hle : x ≤ 2 := by
      have hh := Finset.single_le_sum (f := fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hx
      omega
    have ho := hodd x hx
    rcases ho with ⟨k, hk⟩
    have : x = 1 := by omega
    simp [this]
  have hle : (∑ x ∈ s, x) ≤ ∑ x ∈ ({1} : Finset ℕ), x := by
    exact Finset.sum_le_sum_of_subset hsub
  simp at hle
  omega

/-- An odd positive n whose divisor sum is 2n+2 is weird in Mathlib's definition. -/
theorem weird_of_odd_sum_divisors_eq_two_mul_add_two {n : ℕ} (_hn : 0 < n)
    (hodd : Odd n) (hsigma : (∑ d ∈ n.divisors, d) = 2 * n + 2) : n.Weird := by
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 2 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    have hrest : (∑ d ∈ n.properDivisors \ s, d) = 2 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ => d)
      omega
    apply odd_finset_sum_ne_two (n.properDivisors \ s) ?_ hrest
    intro d hd
    have hd' : d ∈ n.properDivisors := (Finset.mem_sdiff.mp hd).1
    exact Odd.of_dvd_nat hodd (Nat.mem_properDivisors.mp hd').1

/-- The same result stated with Mathlib's arithmetic-function sigma. -/
theorem weird_of_sigma_eq_two_mul_add_two {n : ℕ} (hn : 0 < n)
    (hodd : Odd n) (hsigma : ArithmeticFunction.sigma 1 n = 2 * n + 2) :
    n.Weird ∧ Odd n := by
  refine ⟨weird_of_odd_sum_divisors_eq_two_mul_add_two hn hodd ?_, hodd⟩
  simpa only [ArithmeticFunction.sigma_one_apply] using hsigma

#print axioms weird_of_sigma_eq_two_mul_add_two
end ExcessTwo
