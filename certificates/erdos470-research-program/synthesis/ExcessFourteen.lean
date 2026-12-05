import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace ExcessFourteen

private theorem odd_finset_sum_ne_two (s : Finset ℕ) (hodd : ∀ x ∈ s, Odd x) :
    (∑ x ∈ s, x) ≠ 2 := by
  intro hsum
  have hsub : s ⊆ {1} := by
    intro x hx
    have hle := Finset.single_le_sum (f := fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hx
    rcases hodd x hx with ⟨k, hk⟩
    have : x = 1 := by omega
    simp [this]
  have hle : (∑ x ∈ s, x) ≤ ∑ x ∈ ({1} : Finset ℕ), x :=
    Finset.sum_le_sum_of_subset hsub
  simp at hle
  omega

/-- The distinct low odd divisors in the target family cannot sum to fourteen. -/
theorem low_odd_coins_sum_ne_fourteen (s : Finset ℕ)
    (hsub : s ⊆ ({1, 3, 5, 7} : Finset ℕ)) :
    (∑ x ∈ s, x) ≠ 14 := by
  intro hsum
  let a : Finset ℕ := {1, 3, 5, 7}
  have ht : (∑ d ∈ a \ s, d) = 2 := by
    have hs := Finset.sum_sdiff hsub (f := fun d : ℕ => d)
    change (∑ d ∈ a \ s, d) + (∑ d ∈ s, d) = ∑ d ∈ a, d at hs
    have ha : (∑ d ∈ a, d) = 16 := by norm_num [a]
    omega
  apply odd_finset_sum_ne_two (a \ s) ?_ ht
  intro x hx
  have hm := (Finset.mem_sdiff.mp hx).1
  change x ∈ ({1, 3, 5, 7} : Finset ℕ) at hm
  simp only [Finset.mem_insert, Finset.mem_singleton] at hm
  rcases hm with rfl | rfl | rfl | rfl <;> decide

/-- Exact excess fourteen is already a weirdness certificate under these divisibility exclusions. -/
theorem weird_of_odd_sum_divisors_eq_two_mul_add_fourteen {n : ℕ}
    (hodd : Odd n) (h9 : ¬ 9 ∣ n) (h11 : ¬ 11 ∣ n) (h13 : ¬ 13 ∣ n)
    (hsigma : (∑ d ∈ n.divisors, d) = 2 * n + 14) : n.Weird := by
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 14 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    have hrest : (∑ d ∈ n.properDivisors \ s, d) = 14 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ => d)
      omega
    apply low_odd_coins_sum_ne_fourteen (n.properDivisors \ s) ?_ hrest
    intro d hd
    have hle := Finset.single_le_sum (f := fun x : ℕ => x) (fun _ _ => Nat.zero_le _) hd
    have hdvd := (Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1).1
    rcases Odd.of_dvd_nat hodd hdvd with ⟨k, hk⟩
    have hcases : d = 1 ∨ d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 ∨ d = 11 ∨ d = 13 := by omega
    rcases hcases with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · simp
    · simp
    · simp
    · simp
    · exact (h9 hdvd).elim
    · exact (h11 hdvd).elim
    · exact (h13 hdvd).elim

/-- For the core containing 3 and 5 this is also the exact converse test. -/
theorem weird_iff_avoid_three_divisors_at_excess_fourteen {n : ℕ} (hn : 14 < n)
    (hodd : Odd n) (h3 : 3 ∣ n) (h5 : 5 ∣ n)
    (hsigma : (∑ d ∈ n.divisors, d) = 2 * n + 14) :
    n.Weird ↔ (¬ 9 ∣ n) ∧ (¬ 11 ∣ n) ∧ (¬ 13 ∣ n) := by
  refine ⟨?_, ?_⟩
  · intro hw
    have hproper : (∑ d ∈ n.properDivisors, d) = n + 14 := by
      have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
      omega
    have avoid (s : Finset ℕ) (hs : s ⊆ n.properDivisors) (ht : (∑ d ∈ s, d) = 14) :
        False := by
      apply hw.2
      refine ⟨by omega, n.properDivisors \ s, Finset.sdiff_subset, ?_⟩
      have h := Finset.sum_sdiff hs (f := fun d : ℕ => d)
      omega
    refine ⟨?_, ?_, ?_⟩
    · intro h9
      apply avoid {5, 9}
      · simp only [Finset.insert_subset_iff, Finset.singleton_subset_iff, Nat.mem_properDivisors]
        exact ⟨⟨h5, by omega⟩, ⟨h9, by omega⟩⟩
      · norm_num
    · intro h11
      apply avoid {3, 11}
      · simp only [Finset.insert_subset_iff, Finset.singleton_subset_iff, Nat.mem_properDivisors]
        exact ⟨⟨h3, by omega⟩, ⟨h11, by omega⟩⟩
      · norm_num
    · intro h13
      apply avoid {1, 13}
      · simp only [Finset.insert_subset_iff, Finset.singleton_subset_iff, Nat.mem_properDivisors]
        exact ⟨⟨one_dvd n, by omega⟩, ⟨h13, by omega⟩⟩
      · norm_num
  · rintro ⟨h9,h11,h13⟩
    exact weird_of_odd_sum_divisors_eq_two_mul_add_fourteen hodd h9 h11 h13 hsigma

#print axioms weird_iff_avoid_three_divisors_at_excess_fourteen
#print axioms weird_of_odd_sum_divisors_eq_two_mul_add_fourteen
end ExcessFourteen
