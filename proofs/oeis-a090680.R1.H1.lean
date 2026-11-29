import OMAReductions.R_oeis_a090680_R1

open OMA.S_oeis_a090680

-- For each 2 ≤ n ≤ 100 there is a prime p with n < p ≤ n + 10 such that no divisor d of n
-- with n ≤ d * d satisfies d ≤ p - n; hence A033677 n > p - n.
set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
private theorem table : ∀ n : Fin 101, 2 ≤ n.val →
    ∃ p : Fin 111, p.val.Prime ∧ n.val < p.val ∧ p.val ≤ n.val + 10 ∧
      ∀ d : Fin 11, d.val ≤ p.val - n.val → ¬ (d.val ∣ n.val ∧ n.val ≤ d.val * d.val) := by
  decide +kernel

theorem OMA.solution : OMA.R_oeis_a090680_R1.H1 := by
  intro n h2 h100
  obtain ⟨p, hp, hlt, hle, hno⟩ := table ⟨n, by omega⟩ h2
  dsimp only at hlt hle hno
  refine ⟨p.val, hp, hlt, ?_⟩
  have hne : ({d : ℕ | d ∣ n ∧ n ≤ d * d} : Set ℕ).Nonempty :=
    ⟨n, dvd_rfl, Nat.le_mul_self n⟩
  have hmem := Nat.sInf_mem hne
  by_contra! hc
  have hA : A033677 n ≤ p.val - n := by omega
  have h11 : A033677 n < 11 := by omega
  exact hno ⟨A033677 n, h11⟩ hA hmem
