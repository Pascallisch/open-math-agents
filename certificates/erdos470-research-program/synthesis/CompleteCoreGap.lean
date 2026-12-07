import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace CompleteCoreGap

/-- Without the full divisor, a subset is bounded by the proper-divisor total. -/
theorem subset_gap {k : ℕ} (hk : 0 < k) {s : Finset ℕ} (hs : s ⊆ k.divisors) :
    (∑ d ∈ s, d) ≤ ∑ d ∈ k.properDivisors, d ∨ k ≤ ∑ d ∈ s, d := by
  by_cases hks : k ∈ s
  · exact Or.inr (Finset.single_le_sum (f := fun d : ℕ => d) (fun _ _ ↦ Nat.zero_le _) hks)
  · left
    apply Finset.sum_le_sum_of_subset
    intro d hd
    have hdvd := (Nat.mem_divisors.mp (hs hd)).1
    have hdle := Nat.le_of_dvd hk hdvd
    have hne : d ≠ k := fun he ↦ hks (he ▸ hd)
    exact Nat.mem_properDivisors.mpr ⟨hdvd, lt_of_le_of_ne hdle hne⟩

/-- Full coverage at a common step of the integer and its divisor sum forces
the step to equal the deficiency. -/
theorem scale_eq_deficiency {k h : ℕ} (hk : 0 < k) (hh : 0 < h)
    (hd : (∑ d ∈ k.divisors, d) < 2 * k)
    (hkdiv : h ∣ k) (hsdiv : h ∣ ∑ d ∈ k.divisors, d)
    (cover : ∀ t ≤ (∑ d ∈ k.divisors, d), h ∣ t →
      ∃ s : Finset ℕ, s ⊆ k.divisors ∧ (∑ d ∈ s, d) = t) :
    h = 2 * k - (∑ d ∈ k.divisors, d) := by
  have hsum := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := k)
  have hkstep := Nat.le_of_dvd hk hkdiv
  have hddiv : h ∣ 2 * k - (∑ d ∈ k.divisors, d) :=
    Nat.dvd_sub (dvd_mul_of_dvd_right hkdiv 2) hsdiv
  have hlow := Nat.le_of_dvd (Nat.sub_pos_of_lt hd) hddiv
  obtain ⟨s, hs, ht⟩ := cover (k - h) (by omega) (Nat.dvd_sub hkdiv (dvd_refl h))
  rcases subset_gap hk hs with hleft | hright <;> omega

/-- The only permitted small divisors in the 315 construction cannot sum to 942. -/
theorem sparse_menu_misses {s : Finset ℕ}
    (menu : ∀ d ∈ s, d ∣ 315 ∨ d = 317 ∨ d = 631) :
    (∑ d ∈ s, d) ≠ 942 := by
  intro htarget
  let a := s.filter (fun d ↦ d ∣ 315)
  have hsub : a ⊆ s := Finset.filter_subset _ _
  have hcore : a ⊆ (315 : ℕ).divisors := by
    intro d hd
    exact Nat.mem_divisors.mpr ⟨(Finset.mem_filter.mp hd).2, by decide⟩
  have hsmall : s \ a ⊆ ({317, 631} : Finset ℕ) := by
    intro d hd
    obtain ⟨hs, hna⟩ := Finset.mem_sdiff.mp hd
    rcases menu d hs with hc | h317 | h631
    · exact (hna (Finset.mem_filter.mpr ⟨hs, hc⟩)).elim
    · simp [h317]
    · simp [h631]
  have choices : ∀ b ∈ ({317, 631} : Finset ℕ).powerset,
      (∑ d ∈ b, d) = 0 ∨ (∑ d ∈ b, d) = 317 ∨
      (∑ d ∈ b, d) = 631 ∨ (∑ d ∈ b, d) = 948 := by decide
  have hall : (∑ d ∈ (315 : ℕ).divisors, d) = 624 := by decide
  have hproper := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := 315)
  have hle : (∑ d ∈ a, d) ≤ ∑ d ∈ (315 : ℕ).divisors, d :=
    Finset.sum_le_sum_of_subset hcore
  have hsplit := Finset.sum_sdiff hsub (f := fun d : ℕ ↦ d)
  have hgap := subset_gap (k := 315) (by decide) hcore
  rcases choices _ (Finset.mem_powerset.mpr hsmall) with h | h | h | h <;> omega

/-- The non-semiperfection certificate at actual excess 942, using Mathlib's weird predicate.
The assumptions expose the entire finite-divisor condition needed from the prime support. -/
theorem weird_of_excess_942_menu {n : ℕ}
    (hsigma : (∑ d ∈ n.divisors, d) = 2*n+942)
    (menu : ∀ d ∈ n.properDivisors, d ≤ 942 → d ∣ 315 ∨ d = 317 ∨ d = 631) :
    n.Weird := by
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 942 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    have hrest : (∑ d ∈ n.properDivisors \ s, d) = 942 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ ↦ d)
      omega
    apply sparse_menu_misses (s := n.properDivisors \ s) ?_ hrest
    intro d hd
    have hle := Finset.single_le_sum (f := fun d : ℕ ↦ d) (fun _ _ ↦ Nat.zero_le _) hd
    exact menu d (Finset.mem_sdiff.mp hd).1 (by omega)

/-- A solution of the exact equation with the prescribed small prime support
produces an odd weird number, with no bound on the remaining primes or exponents. -/
theorem odd_weird_of_exact_equation {q : ℕ} (oddq : Odd q) (cop : Nat.Coprime 315 q)
    (support : ∀ p : ℕ, p.Prime → p ∣ q → p ≤ 942 → p = 317 ∨ p = 631)
    (eqn : 104 * ArithmeticFunction.sigma 1 q = 105*q + 157) :
    Odd (315*q) ∧ (315*q).Weird := by
  have ho : Odd (315*q) := Odd.mul (by decide : Odd (315 : ℕ)) oddq
  refine ⟨ho, weird_of_excess_942_menu ?_ ?_⟩
  · rw [← ArithmeticFunction.sigma_one_apply,
      ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime cop]
    have hs : ArithmeticFunction.sigma 1 315 = 624 := by
      rw [ArithmeticFunction.sigma_one_apply]
      decide
    rw [hs]
    omega
  · intro d hd hmax
    have hdvd := (Nat.mem_properDivisors.mp hd).1
    have hodd := Odd.of_dvd_nat ho hdvd
    obtain ⟨a, b, ha, hb, hab⟩ := exists_dvd_and_dvd_of_dvd_mul hdvd
    by_cases hb1 : b = 1
    · left
      simpa [hab, hb1] using ha
    · obtain ⟨p, hp, hpb⟩ := Nat.exists_prime_and_dvd hb1
      have hpd : p ∣ d := hab ▸ dvd_mul_of_dvd_right hpb a
      have hdpos : 0 < d := Nat.pos_of_mem_properDivisors hd
      have hpmax := Nat.le_of_dvd hdpos hpd
      have hchoices := support p hp (dvd_trans hpb hb) (by omega)
      obtain ⟨j, hj⟩ := hodd
      obtain ⟨v, hv⟩ := hpd
      rcases hchoices with rfl | rfl <;> omega

#print axioms odd_weird_of_exact_equation
#print axioms scale_eq_deficiency
#print axioms weird_of_excess_942_menu
end CompleteCoreGap
