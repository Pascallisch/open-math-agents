import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open Finset

namespace DominantSixteen

def core (a : ℕ) : ℕ := (a+7)*a+1
def output (a : ℕ) : ℕ := (a+6)*a+1

private theorem output_no_three (a : ℕ) : ¬ 3 ∣ output a := by
  have cert : ∀ x : Fin 3, ((x.val+6)*x.val+1) % 3 ≠ 0 := by decide
  have h := cert ⟨a % 3, Nat.mod_lt _ (by decide)⟩
  intro hd
  apply h
  have hz := Nat.dvd_iff_mod_eq_zero.mp hd
  simp only [output, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] at hz ⊢
  exact hz

private theorem output_no_thirteen (a : ℕ) : ¬ 13 ∣ output a := by
  have cert : ∀ x : Fin 13, ((x.val+6)*x.val+1) % 13 ≠ 0 := by decide
  have h := cert ⟨a % 13, Nat.mod_lt _ (by decide)⟩
  intro hd
  apply h
  have hz := Nat.dvd_iff_mod_eq_zero.mp hd
  simp only [output, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] at hz ⊢
  exact hz

private theorem exact_five (a : ℕ) (h : 5 ∣ core a) : ¬ 25 ∣ core a := by
  have cert : ∀ x : Fin 25, ((x.val+7)*x.val+1) % 5 = 0 →
      ((x.val+7)*x.val+1) % 25 ≠ 0 := by decide
  have h5 := Nat.dvd_iff_mod_eq_zero.mp h
  intro hd
  have h25 := Nat.dvd_iff_mod_eq_zero.mp hd
  have hc := cert ⟨a % 25, Nat.mod_lt _ (by decide)⟩
  have hmod : (a % 25) % 5 = a % 5 := Nat.mod_mod_of_dvd a (by decide : 5 ∣ 25)
  have h5' : (((a % 25)+7)*(a % 25)+1) % 5 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, hmod, Nat.mod_mod] using h5
  have h25' : (((a % 25)+7)*(a % 25)+1) % 25 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] using h25
  exact hc h5' h25'

private theorem exact_three (a : ℕ) (h : 3 ∣ core a) : 9 ∣ core a ∧ ¬ 27 ∣ core a := by
  have cert : ∀ x : Fin 27, ((x.val+7)*x.val+1) % 3 = 0 →
      ((x.val+7)*x.val+1) % 9 = 0 ∧ ((x.val+7)*x.val+1) % 27 ≠ 0 := by decide
  have h3 := Nat.dvd_iff_mod_eq_zero.mp h
  have hc := cert ⟨a % 27, Nat.mod_lt _ (by decide)⟩
  have hm3 : (a % 27) % 3 = a % 3 := Nat.mod_mod_of_dvd a (by decide : 3 ∣ 27)
  have hm9 : (a % 27) % 9 = a % 9 := Nat.mod_mod_of_dvd a (by decide : 9 ∣ 27)
  have h3' : (((a % 27)+7)*(a % 27)+1) % 3 = 0 := by
    simpa only [core, Nat.add_mod, Nat.mul_mod, hm3, Nat.mod_mod] using h3
  obtain ⟨h9, h27⟩ := hc h3'
  constructor
  · apply Nat.dvd_iff_mod_eq_zero.mpr
    simpa only [core, Nat.add_mod, Nat.mul_mod, hm9, Nat.mod_mod] using h9
  · intro hd
    apply h27
    have hz := Nat.dvd_iff_mod_eq_zero.mp hd
    simpa only [core, Nat.add_mod, Nat.mul_mod, Nat.mod_mod] using hz

private theorem three_dvd_sigma_five {h : ℕ} (hd : 5 ∣ h) (hn : ¬ 25 ∣ h) :
    3 ∣ ArithmeticFunction.sigma 1 h := by
  obtain ⟨k, hk⟩ := hd
  have hnk : ¬ 5 ∣ k := by
    intro hdiv
    obtain ⟨z, hz⟩ := hdiv
    apply hn
    rw [hk, hz]
    exact ⟨z, by ring⟩
  have cop : Nat.Coprime 5 k := (by decide : Nat.Prime 5).coprime_iff_not_dvd.mpr hnk
  have hs : ArithmeticFunction.sigma 1 5 = 6 := by
    conv_lhs => rw [← pow_one (5 : ℕ), ArithmeticFunction.sigma_one_apply_prime_pow (by decide)]
    norm_num
  rw [hk, ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime cop, hs]
  exact dvd_mul_of_dvd_left (by decide : 3 ∣ 6) _

private theorem thirteen_dvd_sigma_nine {h : ℕ} (hd : 9 ∣ h) (hn : ¬ 27 ∣ h) :
    13 ∣ ArithmeticFunction.sigma 1 h := by
  obtain ⟨k, hk⟩ := hd
  have hnk : ¬ 3 ∣ k := by
    intro hdiv
    obtain ⟨z, hz⟩ := hdiv
    apply hn
    rw [hk, hz]
    exact ⟨z, by ring⟩
  have cop3 : Nat.Coprime 3 k := (by decide : Nat.Prime 3).coprime_iff_not_dvd.mpr hnk
  have cop : Nat.Coprime 9 k := by simpa using cop3.pow_left 2
  have hs : ArithmeticFunction.sigma 1 9 = 13 := by
    conv_lhs => rw [show (9 : ℕ) = 3^2 by norm_num, ArithmeticFunction.sigma_one_apply_prime_pow (by decide)]
    norm_num [Finset.sum_range_succ]
  rw [hk, ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime cop, hs]
  exact dvd_mul_right 13 _

private theorem no_three_core (a : ℕ)
    (eqn : ArithmeticFunction.sigma 1 (core a) = 2*output a) : ¬ 3 ∣ core a := by
  intro hd
  obtain ⟨h9,h27⟩ := exact_three a hd
  have ht := thirteen_dvd_sigma_nine h9 h27
  rw [eqn] at ht
  rcases (by decide : Nat.Prime 13).dvd_mul.mp ht with h | h
  · norm_num at h
  · exact output_no_thirteen a h

private theorem no_five_core (a : ℕ)
    (eqn : ArithmeticFunction.sigma 1 (core a) = 2*output a) : ¬ 5 ∣ core a := by
  intro hd
  have ht := three_dvd_sigma_five hd (exact_five a hd)
  rw [eqn] at ht
  rcases (by decide : Nat.Prime 3).dvd_mul.mp ht with h | h
  · norm_num at h
  · exact output_no_three a h

private theorem weird_sixteen {n : ℕ} (ho : Odd n) (h3 : ¬ 3 ∣ n) (h5 : ¬ 5 ∣ n)
    (hsig : ArithmeticFunction.sigma 1 n = 2*n+16) : n.Weird := by
  rw [ArithmeticFunction.sigma_one_apply] at hsig
  have hproper : (∑ d ∈ n.properDivisors, d) = n + 16 := by
    have h := Nat.sum_divisors_eq_sum_properDivisors_add_self (n := n)
    omega
  constructor
  · unfold Nat.Abundant
    omega
  · rintro ⟨_, s, hs, hsum⟩
    let z := n.properDivisors \ s
    have hrest : (∑ d ∈ z, d) = 16 := by
      have h := Finset.sum_sdiff hs (f := fun d : ℕ ↦ d)
      dsimp [z]
      omega
    have hsub : z ⊆ ({1,7,11,13} : Finset ℕ) := by
      intro d hd
      have hle := Finset.single_le_sum (f := fun d : ℕ ↦ d) (fun _ _ ↦ Nat.zero_le _) hd
      have hdvd := (Nat.mem_properDivisors.mp (Finset.mem_sdiff.mp hd).1).1
      obtain ⟨j, hj⟩ := Odd.of_dvd_nat ho hdvd
      have hposs : d = 1 ∨ d = 3 ∨ d = 5 ∨ d = 7 ∨ d = 9 ∨ d = 11 ∨ d = 13 ∨ d = 15 := by omega
      rcases hposs with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
      · simp
      · exact (h3 hdvd).elim
      · exact (h5 hdvd).elim
      · simp
      · exact (h3 (dvd_trans (by decide : 3 ∣ 9) hdvd)).elim
      · simp
      · simp
      · exact (h3 (dvd_trans (by decide : 3 ∣ 15) hdvd)).elim
    have cert : ∀ s ∈ ({1,7,11,13} : Finset ℕ).powerset,
        (∑ d ∈ s, d) ≠ 16 := by decide
    exact cert z (Finset.mem_powerset.mpr hsub) hrest

/-- A prime satisfying the exact dominant E16 core equation certifies an odd weird number. -/
theorem odd_weird_of_dominant_sixteen (a : ℕ) (hp : (a+7).Prime) (hbig : 16 < a+7)
    (eqn : ArithmeticFunction.sigma 1 (core a) = 2*output a) :
    Odd ((a+7)^2*core a) ∧ ((a+7)^2*core a).Weird := by
  have op := hp.odd_of_ne_two (by omega)
  have oa : Even a := by obtain ⟨i, hi⟩ := op; exact ⟨i-3, by omega⟩
  have oh : Odd (core a) := by
    obtain ⟨i, hi⟩ := oa
    exact ⟨(a+7)*i, by rw [core, hi]; ring⟩
  have hodd : Odd ((a+7)^2*core a) := (op.pow).mul oh
  have cop : Nat.Coprime (a+7) (core a) := by simp [core]
  have pn (l : ℕ) (hl : l.Prime) (hsmall : l ≤ 16) : ¬ l ∣ a+7 := fun d ↦ by
    have eq := (Nat.prime_dvd_prime_iff_eq hl hp).mp d
    omega
  have nondiv (l : ℕ) (hl : l.Prime) (h1 : ¬ l ∣ a+7) (h2 : ¬ l ∣ core a) :
      ¬ l ∣ (a+7)^2*core a := by
    intro hd
    rcases hl.dvd_mul.mp hd with h | h
    · exact h1 (hl.dvd_of_dvd_pow h)
    · exact h2 h
  refine ⟨hodd, weird_sixteen hodd
    (nondiv 3 (by decide) (pn 3 (by decide) (by decide)) (no_three_core a eqn))
    (nondiv 5 (by decide) (pn 5 (by decide) (by decide)) (no_five_core a eqn)) ?_⟩
  rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime (cop.pow_left 2),
    ArithmeticFunction.sigma_one_apply_prime_pow hp, eqn]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero, pow_one]
  simp only [core, output]
  ring

#print axioms odd_weird_of_dominant_sixteen
end DominantSixteen
