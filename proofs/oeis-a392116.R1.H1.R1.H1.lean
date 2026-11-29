import OMAReductions.R_oeis_a392116_R1_H1_R1

-- Step oeis-a392116.R1.H1.R1.H1: hypothesis H1 of reduction oeis-a392116.R1.H1.R1
-- Credit: @Pascallisch
-- For each k <= 18, the first prime gap of size 10k, with primality and compositeness by norm_num.

theorem a392116_gap1 : ∀ q : ℕ, 139 < q → q < 139+10*1 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap2 : ∀ q : ℕ, 887 < q → q < 887+10*2 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap3 : ∀ q : ℕ, 4297 < q → q < 4297+10*3 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap4 : ∀ q : ℕ, 19333 < q → q < 19333+10*4 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap5 : ∀ q : ℕ, 31907 < q → q < 31907+10*5 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap6 : ∀ q : ℕ, 43331 < q → q < 43331+10*6 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap7 : ∀ q : ℕ, 173359 < q → q < 173359+10*7 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap8 : ∀ q : ℕ, 542603 < q → q < 542603+10*8 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap9 : ∀ q : ℕ, 404851 < q → q < 404851+10*9 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap10 : ∀ q : ℕ, 396733 < q → q < 396733+10*10 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap11 : ∀ q : ℕ, 1468277 < q → q < 1468277+10*11 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap12 : ∀ q : ℕ, 1895359 < q → q < 1895359+10*12 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap13 : ∀ q : ℕ, 5518687 < q → q < 5518687+10*13 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap14 : ∀ q : ℕ, 7621259 < q → q < 7621259+10*14 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap15 : ∀ q : ℕ, 13626257 < q → q < 13626257+10*15 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap16 : ∀ q : ℕ, 33803689 < q → q < 33803689+10*16 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap17 : ∀ q : ℕ, 27915737 < q → q < 27915737+10*17 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem a392116_gap18 : ∀ q : ℕ, 17051707 < q → q < 17051707+10*18 → ¬ q.Prime := by
  intro q h1 h2
  interval_cases q <;> norm_num

theorem OMA.solution : OMA.R_oeis_a392116_R1_H1_R1.H1 := by
  intro k h0 h1
  interval_cases k
  · exact ⟨139, by norm_num, by norm_num, a392116_gap1⟩
  · exact ⟨887, by norm_num, by norm_num, a392116_gap2⟩
  · exact ⟨4297, by norm_num, by norm_num, a392116_gap3⟩
  · exact ⟨19333, by norm_num, by norm_num, a392116_gap4⟩
  · exact ⟨31907, by norm_num, by norm_num, a392116_gap5⟩
  · exact ⟨43331, by norm_num, by norm_num, a392116_gap6⟩
  · exact ⟨173359, by norm_num, by norm_num, a392116_gap7⟩
  · exact ⟨542603, by norm_num, by norm_num, a392116_gap8⟩
  · exact ⟨404851, by norm_num, by norm_num, a392116_gap9⟩
  · exact ⟨396733, by norm_num, by norm_num, a392116_gap10⟩
  · exact ⟨1468277, by norm_num, by norm_num, a392116_gap11⟩
  · exact ⟨1895359, by norm_num, by norm_num, a392116_gap12⟩
  · exact ⟨5518687, by norm_num, by norm_num, a392116_gap13⟩
  · exact ⟨7621259, by norm_num, by norm_num, a392116_gap14⟩
  · exact ⟨13626257, by norm_num, by norm_num, a392116_gap15⟩
  · exact ⟨33803689, by norm_num, by norm_num, a392116_gap16⟩
  · exact ⟨27915737, by norm_num, by norm_num, a392116_gap17⟩
  · exact ⟨17051707, by norm_num, by norm_num, a392116_gap18⟩
