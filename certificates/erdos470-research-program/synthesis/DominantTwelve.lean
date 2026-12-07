import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace DominantTwelve

def core (a : ℕ) : ℕ := (a+5)*a+1

private theorem no_eleven (a : ℕ) : ¬ 11 ∣ core a := by
  have cert : ∀ x : Fin 11, ((x.val+5)*x.val+1) % 11 ≠ 0 := by decide
  have h := cert ⟨a % 11, Nat.mod_lt _ (by decide)⟩
  intro hd
  apply h
  have hz := Nat.dvd_iff_mod_eq_zero.mp hd
  simp only [core, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] at hz ⊢
  exact hz

private theorem exact_three (a : ℕ) (h : 3 ∣ core a) : ¬ 9 ∣ core a := by
  have cert : ∀ x : Fin 9, ((x.val+5)*x.val+1) % 3 = 0 →
      ((x.val+5)*x.val+1) % 9 ≠ 0 := by decide
  have h3 := Nat.dvd_iff_mod_eq_zero.mp h
  intro hd
  have h9 := Nat.dvd_iff_mod_eq_zero.mp hd
  have hc := cert ⟨a % 9, Nat.mod_lt _ (by decide)⟩
  have hmod : (a % 9) % 3 = a % 3 := Nat.mod_mod_of_dvd a (by decide : 3 ∣ 9)
  have h3' : (((a % 9)+5)*(a % 9)+1) % 3 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, hmod, Nat.mod_mod] using h3
  have h9' : (((a % 9)+5)*(a % 9)+1) % 9 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] using h9
  exact hc h3' h9'

private theorem exact_seven (a : ℕ) (h : 7 ∣ core a) : ¬ 49 ∣ core a := by
  have cert : ∀ x : Fin 49, ((x.val+5)*x.val+1) % 7 = 0 →
      ((x.val+5)*x.val+1) % 49 ≠ 0 := by decide
  have h7 := Nat.dvd_iff_mod_eq_zero.mp h
  intro hd
  have h49 := Nat.dvd_iff_mod_eq_zero.mp hd
  have hc := cert ⟨a % 49, Nat.mod_lt _ (by decide)⟩
  have hmod : (a % 49) % 7 = a % 7 := Nat.mod_mod_of_dvd a (by decide : 7 ∣ 49)
  have h7' : (((a % 49)+5)*(a % 49)+1) % 7 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, hmod, Nat.mod_mod] using h7
  have h49' : (((a % 49)+5)*(a % 49)+1) % 49 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] using h49
  exact hc h7' h49'

private theorem four_dvd_sigma_of_exact {l h : ℕ} (hl : l.Prime) (h4 : 4 ∣ l+1)
    (hd : l ∣ h) (hn : ¬ l^2 ∣ h) : 4 ∣ ArithmeticFunction.sigma 1 h := by
  obtain ⟨k, hk⟩ := hd
  have hnk : ¬ l ∣ k := by
    intro hdiv
    obtain ⟨z, hz⟩ := hdiv
    apply hn
    rw [hk, hz]
    exact ⟨z, by ring⟩
  have cop : Nat.Coprime l k := hl.coprime_iff_not_dvd.mpr hnk
  have hs : ArithmeticFunction.sigma 1 l = l+1 := by
    conv_lhs => rw [← pow_one l, ArithmeticFunction.sigma_one_apply_prime_pow hl]
    simp
  rw [hk, ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime cop, hs]
  exact dvd_mul_of_dvd_left h4 _

private theorem no_core_prime (a : ℕ) (oa : Even a) (l : ℕ) (hl : l.Prime)
    (h4 : 4 ∣ l+1) (hx : l ∣ core a → ¬ l^2 ∣ core a)
    (eqn : ArithmeticFunction.sigma 1 (core a) = 2*((a+4)*a+1)) : ¬ l ∣ core a := by
  intro hd
  have hsig := four_dvd_sigma_of_exact hl h4 hd (hx hd)
  rw [eqn] at hsig
  have hod : Odd ((a+4)*a+1) := by
    obtain ⟨i, hi⟩ := oa
    exact ⟨(a+4)*i, by rw [hi]; ring⟩
  obtain ⟨i, hi⟩ := hod
  rw [hi] at hsig
  omega

private theorem weird_twelve {n : ℕ} (ho : Odd n) (h3 : ¬ 3 ∣ n)
    (h7 : ¬ 7 ∣ n) (h11 : ¬ 11 ∣ n)
    (hsig : ArithmeticFunction.sigma 1 n = 2*n+12) : n.Weird := by
  rw [ArithmeticFunction.sigma_one_apply] at hsig
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 12 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    let z := n.properDivisors \ s
    have hrest : (∑ d ∈ z, d) = 12 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ ↦ d)
      dsimp [z]
      omega
    have hsub : z ⊆ ({1,5,9} : Finset ℕ) := by
      intro d hd
      have hle := Finset.single_le_sum (f := fun d : ℕ ↦ d) (fun _ _ ↦ Nat.zero_le _) hd
      have hdvd := (Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1).1
      obtain ⟨j, hj⟩ := Odd.of_dvd_nat ho hdvd
      have : d = 1 ∨ d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 ∨ d = 11 := by omega
      rcases this with rfl | rfl | rfl | rfl | rfl | rfl
      · simp
      · exact (h3 hdvd).elim
      · simp
      · exact (h7 hdvd).elim
      · simp
      · exact (h11 hdvd).elim
    by_cases h9 : 9 ∈ z
    · have hs9 := Finset.sum_erase_add z (fun d : ℕ ↦ d) h9
      have sub : z.erase 9 ⊆ ({1,5} : Finset ℕ) := by
        intro d hd
        have hd' := hsub (Finset.mem_erase.mp hd).2
        have hne := (Finset.mem_erase.mp hd).1
        simp only [Finset.mem_insert, Finset.mem_singleton] at hd' ⊢
        omega
      by_cases h5 : 5 ∈ z.erase 9
      · have hv := Finset.single_le_sum (f := fun d : ℕ ↦ d) (fun _ _ ↦ Nat.zero_le _) h5
        omega
      · have sub1 : z.erase 9 ⊆ ({1} : Finset ℕ) := by
          intro d hd
          have hd' := sub hd
          simp only [Finset.mem_insert, Finset.mem_singleton] at hd'
          simp only [Finset.mem_singleton]
          have hn : d ≠ 5 := by intro he; subst d; contradiction
          omega
        have hv := Finset.sum_le_sum_of_subset (f := fun d : ℕ ↦ d) sub1
        norm_num at hv
        omega
    · have sub : z ⊆ ({1,5} : Finset ℕ) := by
        intro d hd
        have hd' := hsub hd
        simp only [Finset.mem_insert, Finset.mem_singleton] at hd' ⊢
        have hn : d ≠ 9 := by intro he; subst d; contradiction
        omega
      have hv := Finset.sum_le_sum_of_subset (f := fun d : ℕ ↦ d) sub
      norm_num at hv
      omega

/-- A prime satisfying the exact dominant E12 core equation certifies an odd weird number. -/
theorem odd_weird_of_dominant_twelve (a : ℕ) (hp : (a+5).Prime) (hbig : 12 < a+5)
    (eqn : ArithmeticFunction.sigma 1 (core a) = 2*((a+4)*a+1)) :
    Odd ((a+5)^2*core a) ∧ ((a+5)^2*core a).Weird := by
  have op := hp.odd_of_ne_two (by omega)
  have oa : Even a := by obtain ⟨i, hi⟩ := op; exact ⟨i-2, by omega⟩
  have oh : Odd (core a) := by
    obtain ⟨i, hi⟩ := oa
    exact ⟨(a+5)*i, by rw [core, hi]; ring⟩
  have hodd : Odd ((a+5)^2*core a) := (op.pow).mul oh
  have cop : Nat.Coprime (a+5) (core a) := by simp [core]
  have pn (l : ℕ) (hl : l.Prime) (hsmall : l ≤ 12) : ¬ l ∣ a+5 := fun d ↦ by
    have eq := (Nat.prime_dvd_prime_iff_eq hl hp).mp d
    omega
  have nondiv (l : ℕ) (hl : l.Prime) (h1 : ¬ l ∣ a+5) (h2 : ¬ l ∣ core a) :
      ¬ l ∣ (a+5)^2*core a := by
    intro hd
    rcases hl.dvd_mul.mp hd with h | h
    · exact h1 (hl.dvd_of_dvd_pow h)
    · exact h2 h
  refine ⟨hodd, weird_twelve hodd
    (nondiv 3 (by decide) (pn 3 (by decide) (by decide)) (no_core_prime a oa 3 (by decide) (by decide) (exact_three a) eqn))
    (nondiv 7 (by decide) (pn 7 (by decide) (by decide)) (no_core_prime a oa 7 (by decide) (by decide) (exact_seven a) eqn))
    (nondiv 11 (by decide) (pn 11 (by decide) (by decide)) (no_eleven a)) ?_⟩
  rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime (cop.pow_left 2),
    ArithmeticFunction.sigma_one_apply_prime_pow hp, eqn]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero, pow_one]
  simp only [core]
  ring

#print axioms odd_weird_of_dominant_twelve
end DominantTwelve
