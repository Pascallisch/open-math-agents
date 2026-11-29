import OMAReductions.R_Erdos11_erdos_11_variants_not_four_dvd_R1_H2_R1

-- Step Erdos11.erdos_11.variants.not_four_dvd.R1.H2.R1.H1: hypothesis H1 of reduction Erdos11.erdos_11.variants.not_four_dvd.R1.H2.R1
-- Credit: @Pascallisch
-- H1 := ∀ n : ℕ, n % 4 = 2 → n ≤ 1000 →     ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l
-- Finite check: an explicit squarefree k and power 2^l for each n = 2 mod 4 up to 1000.

theorem OMA.solution : OMA.R_Erdos11_erdos_11_variants_not_four_dvd_R1_H2_R1.H1 := by
  intro n h4 hn
  interval_cases n
  · omega
  · omega
  · exact ⟨1, 0, squarefree_one, by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 2, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 3, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 3, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨34, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨22, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨26, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨30, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨66, 4, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨22, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨26, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨30, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨34, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨38, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨42, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨46, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨82, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨86, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨58, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨62, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨82, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨22, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨26, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨30, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨34, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨38, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨42, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨46, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨114, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨118, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨58, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨62, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨66, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨70, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨74, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨78, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨82, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨86, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨154, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨94, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨194, 5, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨102, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨106, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨110, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨114, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨118, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨122, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨190, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨146, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨22, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨26, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨30, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨34, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨38, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨42, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨46, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨178, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨182, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨58, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨62, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨66, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨70, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨74, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨78, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨82, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨86, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨218, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨94, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨226, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨102, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨106, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨110, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨114, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨118, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨122, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨254, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨130, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨134, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨138, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨142, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨146, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨278, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨154, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨158, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨290, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨166, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨170, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨174, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨178, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨182, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨186, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨190, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨194, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨326, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨202, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨206, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨210, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨214, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨218, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨222, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨226, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨230, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨362, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨238, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨370, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨246, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨442, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨254, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨2, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨6, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨10, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨14, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨274, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨22, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨26, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨30, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨34, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨38, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨42, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨46, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨434, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨310, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨58, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨62, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨66, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨70, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨74, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨78, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨82, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨86, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨346, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨94, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨354, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨102, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨106, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨110, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨114, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨118, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨122, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨382, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨130, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨134, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨138, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨142, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨146, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨406, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨154, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨158, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨418, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨166, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨170, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨174, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨178, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨182, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨186, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨190, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨194, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨454, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨202, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨206, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨210, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨214, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨218, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨222, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨226, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨230, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨618, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨238, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨498, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨246, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨506, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨254, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨258, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨262, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨266, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨526, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨274, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨278, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨282, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨286, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨290, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨678, 7, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨298, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨302, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨562, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨310, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨314, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨318, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨322, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨326, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨330, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨334, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨786, 6, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨598, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨346, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨606, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨354, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨358, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨362, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨366, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨370, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨374, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨634, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨382, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨386, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨390, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨394, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨398, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨402, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨406, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨410, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨670, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨418, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨422, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨426, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨430, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨434, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨438, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨442, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨446, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨706, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨454, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨458, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨462, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨466, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨470, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨474, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨478, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨482, 9, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
  · omega
  · exact ⟨742, 8, by simp [Nat.squarefree_iff_nodup_primeFactorsList], by norm_num⟩
  · omega
  · omega
