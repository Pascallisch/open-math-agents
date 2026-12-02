import Std

namespace Erdos470Scout

/-- Removing the chosen occurrences from a pool gives a sublist whose sum is the remainder. -/
theorem complement_sublist {chosen pool : List Nat} (h : chosen.Sublist pool) :
    ∃ rest : List Nat, rest.Sublist pool ∧ rest.sum + chosen.sum = pool.sum := by
  induction h with
  | slnil => exact ⟨[], .slnil, rfl⟩
  | cons a h ih =>
    obtain ⟨rest, hr, he⟩ := ih
    refine ⟨a :: rest, hr.cons_cons a, ?_⟩
    simp only [List.sum_cons]
    omega
  | cons_cons a h ih =>
    obtain ⟨rest, hr, he⟩ := ih
    refine ⟨rest, hr.cons a, ?_⟩
    simp only [List.sum_cons]
    omega

/-- The sum of a subset of the proper divisors can equal n iff another subset sums to its excess. -/
theorem target_iff_excess {pool : List Nat} {n e : Nat} (htotal : pool.sum = n + e) :
    (∃ s : List Nat, s.Sublist pool ∧ s.sum = n) ↔
      ∃ s : List Nat, s.Sublist pool ∧ s.sum = e := by
  constructor <;> rintro ⟨s, hs, he⟩ <;>
    obtain ⟨rest, hr, hsum⟩ := complement_sublist hs <;>
    exact ⟨rest, hr, by omega⟩

#print axioms target_iff_excess

/-- A duplicate-free list of odd naturals cannot sum to two. -/
theorem odd_nodup_sum_ne_two {s : List Nat} (hnd : s.Nodup)
    (hodd : ∀ x ∈ s, x % 2 = 1) : s.sum ≠ 2 := by
  intro hsum
  cases s with
  | nil => simp at hsum
  | cons a t =>
    have ha := hodd a (by simp)
    cases t with
    | nil => simp at hsum; omega
    | cons b t =>
      have hb := hodd b (by simp)
      have hab : a ≠ b := by
        intro he
        exact (List.nodup_cons.mp hnd).1 (by simp [he])
      simp only [List.sum_cons] at hsum
      omega

/-- If the sum of the distinct odd proper divisors is n + 2, they cannot represent n. -/
theorem excess_two_obstruction {pool : List Nat} {n : Nat} (htotal : pool.sum = n + 2)
    (hnd : pool.Nodup) (hodd : ∀ x ∈ pool, x % 2 = 1) :
    ¬ ∃ s : List Nat, s.Sublist pool ∧ s.sum = n := by
  intro hn
  obtain ⟨s, hs, hsum⟩ := (target_iff_excess htotal).mp hn
  exact odd_nodup_sum_ne_two (List.Nodup.sublist hs hnd) (fun x hx => hodd x (hs.subset hx)) hsum

#print axioms excess_two_obstruction

/-- Distinct entries at most six that can only be one or three cannot sum to six. -/
theorem nodup_sum_ne_six {s : List Nat} (hnd : s.Nodup)
    (hsmall : ∀ x ∈ s, x ≤ 6 → x = 1 ∨ x = 3) : s.sum ≠ 6 := by
  intro hsum
  match s with
  | [] => simp at hsum
  | [a] =>
    simp at hsum
    have := hsmall a (by simp) (by omega)
    omega
  | [a, b] =>
    simp at hsum
    have := hsmall a (by simp) (by omega)
    have := hsmall b (by simp) (by omega)
    simp at hnd
    omega
  | a :: b :: c :: t =>
    simp only [List.sum_cons] at hsum
    have := hsmall a (by simp) (by omega)
    have := hsmall b (by simp) (by omega)
    have := hsmall c (by simp) (by omega)
    simp only [List.nodup_cons, List.mem_cons, not_or] at hnd
    omega

/-- At excess six, distinct proper divisors with only one and three possible below seven cannot represent n. -/
theorem excess_six_obstruction {pool : List Nat} {n : Nat} (htotal : pool.sum = n + 6)
    (hnd : pool.Nodup) (hsmall : ∀ x ∈ pool, x ≤ 6 → x = 1 ∨ x = 3) :
    ¬ ∃ s : List Nat, s.Sublist pool ∧ s.sum = n := by
  intro hn
  obtain ⟨s, hs, hsum⟩ := (target_iff_excess htotal).mp hn
  exact nodup_sum_ne_six (List.Nodup.sublist hs hnd) (fun x hx => hsmall x (hs.subset hx)) hsum

#print axioms excess_six_obstruction

end Erdos470Scout
