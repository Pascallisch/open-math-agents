import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace DominantEight

private theorem menu {m : ℕ} (hm : 0 < m)
    (cert : ∀ x : Fin m, ((x.val+3)*x.val+1) % m ≠ 0) (a : ℕ) :
    ¬ m ∣ (a+3)*a+1 := by
  have ha : a % m < m := Nat.mod_lt _ hm
  have h := cert ⟨a % m, ha⟩
  intro hd
  have hz := Nat.dvd_iff_mod_eq_zero.mp hd
  change ((a % m + 3) * (a % m) + 1) % m ≠ 0 at h
  apply h
  simpa only [Nat.add_mod, Nat.mul_mod, Nat.mod_mod] using hz

private theorem weird_eight {n : ℕ} (ho : Odd n) (h3 : ¬ 3 ∣ n) (h7 : ¬ 7 ∣ n)
    (hsig : ArithmeticFunction.sigma 1 n = 2*n+8) : n.Weird := by
  rw [ArithmeticFunction.sigma_one_apply] at hsig
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 8 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    have hrest : (∑ d ∈ n.properDivisors \ s, d) = 8 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ ↦ d)
      omega
    have hsub : n.properDivisors \ s ⊆ ({1,5} : Finset ℕ) := by
      intro d hd
      have hle := Finset.single_le_sum (f := fun d : ℕ ↦ d) (fun _ _ ↦ Nat.zero_le _) hd
      have hdvd := (Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1).1
      obtain ⟨j, hj⟩ := Odd.of_dvd_nat ho hdvd
      have : d = 1 ∨ d = 3 ∨ d = 5 ∨ d = 7 := by omega
      rcases this with rfl | rfl | rfl | rfl
      · simp
      · exact (h3 hdvd).elim
      · simp
      · exact (h7 hdvd).elim
    have hle : (∑ d ∈ n.properDivisors \ s, d) ≤ ∑ d ∈ ({1,5} : Finset ℕ), d :=
      Finset.sum_le_sum_of_subset hsub
    norm_num at hle
    omega

/-- Write p=a+3 and H=p(p−3)+1. A single exact divisor sum certifies odd weirdness. -/
theorem odd_weird_of_quadratic_sigma (a : ℕ) (hp : (a+3).Prime) (h7 : 7 < a+3)
    (eqn : ArithmeticFunction.sigma 1 ((a+3)*a+1) = 2*(a+1)^2) :
    Odd ((a+3)^2*((a+3)*a+1)) ∧ ((a+3)^2*((a+3)*a+1)).Weird := by
  have op := hp.odd_of_ne_two (by omega)
  have oa : Even a := by obtain ⟨i, hi⟩ := op; exact ⟨i-1, by omega⟩
  have oh : Odd ((a+3)*a+1) := by
    obtain ⟨i, hi⟩ := oa
    exact ⟨(a+3)*i, by rw [hi]; ring⟩
  have hodd : Odd ((a+3)^2*((a+3)*a+1)) := (op.pow).mul oh
  have cop : Nat.Coprime (a+3) ((a+3)*a+1) := by simp
  have p3 : ¬ 3 ∣ (a+3) := fun d ↦ by
    have eq := (Nat.prime_dvd_prime_iff_eq (by decide : Nat.Prime 3) hp).mp d
    omega
  have p7 : ¬ 7 ∣ (a+3) := fun d ↦ by
    have eq := (Nat.prime_dvd_prime_iff_eq (by decide : Nat.Prime 7) hp).mp d
    omega
  have nondiv (l : ℕ) (hl : l.Prime) (h1 : ¬ l ∣ a+3) (h2 : ¬ l ∣ (a+3)*a+1) :
      ¬ l ∣ (a+3)^2*((a+3)*a+1) := by
    intro hd
    rcases hl.dvd_mul.mp hd with h | h
    · exact h1 (hl.dvd_of_dvd_pow h)
    · exact h2 h
  refine ⟨hodd, weird_eight hodd
    (nondiv 3 (by decide) p3 (menu (by decide) (by decide) a))
    (nondiv 7 (by decide) p7 (menu (by decide) (by decide) a)) ?_⟩
  rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime (cop.pow_left 2),
    ArithmeticFunction.sigma_one_apply_prime_pow hp, eqn]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero, pow_one]
  ring

#print axioms odd_weird_of_quadratic_sigma
end DominantEight
