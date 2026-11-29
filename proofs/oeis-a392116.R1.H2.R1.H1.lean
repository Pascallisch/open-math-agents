import OMAReductions.R_oeis_a392116_R1_H2_R1

-- Step oeis-a392116.R1.H2.R1.H1: hypothesis H1 of reduction oeis-a392116.R1.H2.R1
-- Credit: @Pascallisch
-- For each k <= 17, the first prime gap of size 10k+4, with primality and compositeness by norm_num.

theorem a392116_gap4_1 : ∀ q : ℕ, 113 < q → q < 113+10*1+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_2 : ∀ q : ℕ, 1669 < q → q < 1669+10*2+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_3 : ∀ q : ℕ, 1327 < q → q < 1327+10*3+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_4 : ∀ q : ℕ, 15683 < q → q < 15683+10*4+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_5 : ∀ q : ℕ, 35617 < q → q < 35617+10*5+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_6 : ∀ q : ℕ, 89689 < q → q < 89689+10*6+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_7 : ∀ q : ℕ, 404597 < q → q < 404597+10*7+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_8 : ∀ q : ℕ, 461717 < q → q < 461717+10*8+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_9 : ∀ q : ℕ, 1100977 < q → q < 1100977+10*9+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_10 : ∀ q : ℕ, 1388483 < q → q < 1388483+10*10+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_11 : ∀ q : ℕ, 492113 < q → q < 492113+10*11+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_12 : ∀ q : ℕ, 6752623 < q → q < 6752623+10*12+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_13 : ∀ q : ℕ, 6958667 < q → q < 6958667+10*13+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_14 : ∀ q : ℕ, 11981443 < q → q < 11981443+10*14+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_15 : ∀ q : ℕ, 4652353 < q → q < 4652353+10*15+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_16 : ∀ q : ℕ, 20285099 < q → q < 20285099+10*16+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4_17 : ∀ q : ℕ, 52721113 < q → q < 52721113+10*17+4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem OMA.solution : OMA.R_oeis_a392116_R1_H2_R1.H1 := by
  intro k h0 h1
  interval_cases k
  · exact ⟨113, by norm_num, by norm_num, by norm_num, a392116_gap4_1⟩
  · exact ⟨1669, by norm_num, by norm_num, by norm_num, a392116_gap4_2⟩
  · exact ⟨1327, by norm_num, by norm_num, by norm_num, a392116_gap4_3⟩
  · exact ⟨15683, by norm_num, by norm_num, by norm_num, a392116_gap4_4⟩
  · exact ⟨35617, by norm_num, by norm_num, by norm_num, a392116_gap4_5⟩
  · exact ⟨89689, by norm_num, by norm_num, by norm_num, a392116_gap4_6⟩
  · exact ⟨404597, by norm_num, by norm_num, by norm_num, a392116_gap4_7⟩
  · exact ⟨461717, by norm_num, by norm_num, by norm_num, a392116_gap4_8⟩
  · exact ⟨1100977, by norm_num, by norm_num, by norm_num, a392116_gap4_9⟩
  · exact ⟨1388483, by norm_num, by norm_num, by norm_num, a392116_gap4_10⟩
  · exact ⟨492113, by norm_num, by norm_num, by norm_num, a392116_gap4_11⟩
  · exact ⟨6752623, by norm_num, by norm_num, by norm_num, a392116_gap4_12⟩
  · exact ⟨6958667, by norm_num, by norm_num, by norm_num, a392116_gap4_13⟩
  · exact ⟨11981443, by norm_num, by norm_num, by norm_num, a392116_gap4_14⟩
  · exact ⟨4652353, by norm_num, by norm_num, by norm_num, a392116_gap4_15⟩
  · exact ⟨20285099, by norm_num, by norm_num, by norm_num, a392116_gap4_16⟩
  · exact ⟨52721113, by norm_num, by norm_num, by norm_num, a392116_gap4_17⟩
