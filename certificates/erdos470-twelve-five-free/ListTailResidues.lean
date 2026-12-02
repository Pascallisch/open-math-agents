import Std

namespace Erdos470Scout.General

private theorem member_factor {xs : List Nat} {k : Nat} (h : k ∈ xs) : k ∣ xs.prod := by
  induction xs with
  | nil => simp at h
  | cons x xs ih =>
    simp only [List.mem_cons] at h
    rw [List.prod_cons]
    rcases h with rfl | h
    · exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_trans (ih h) (Nat.dvd_mul_left _ _)

private theorem one_product {xs : List Nat} {m : Nat} (hm : 1 < m)
    (h : ∀ x ∈ xs, x%m = 1) : xs.prod % m = 1 := by
  induction xs with
  | nil => exact Nat.mod_eq_of_lt hm
  | cons x xs ih =>
    rw [List.prod_cons, Nat.mul_mod, h x (by simp), ih (fun y hy => h y (by simp [hy]))]
    simpa using Nat.mod_eq_of_lt hm

private theorem powers_dvd {xs : List Nat} {b : Nat} (h : ∀ x ∈ xs, b ∣ x+1) :
    b^xs.length ∣ (xs.map Nat.succ).prod := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.length_cons, Nat.pow_succ, List.map_cons, List.prod_cons]
    rw [Nat.mul_comm (b^xs.length) b]
    exact Nat.mul_dvd_mul (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))

private theorem extra_dvd {xs : List Nat} {b c : Nat} (h : ∀ x ∈ xs, b ∣ x+1)
    (extra : ∃ x ∈ xs, b*c ∣ x+1) :
    (b^xs.length)*c ∣ (xs.map Nat.succ).prod := by
  induction xs with
  | nil => simp at extra
  | cons x xs ih =>
    have rest : ∀ y ∈ xs, b ∣ y+1 := fun y hy => h y (by simp [hy])
    have first := h x (by simp)
    obtain ⟨z, hz, hstrong⟩ := extra
    simp only [List.mem_cons] at hz
    simp only [List.length_cons, Nat.pow_succ, List.map_cons, List.prod_cons]
    rcases hz with rfl | hz
    · have hv := Nat.mul_dvd_mul hstrong (powers_dvd rest)
      simpa [Nat.mul_left_comm, Nat.mul_comm, Nat.mul_assoc] using hv
    · have hv := Nat.mul_dvd_mul first (ih rest ⟨z, hz, hstrong⟩)
      simpa [Nat.mul_left_comm, Nat.mul_comm, Nat.mul_assoc] using hv

private theorem clean_data {U V : Nat} (he : 16588800*V = 16588957*U+1) :
    U % 4 = 3 ∧ U % 3 = 2 ∧ (¬2 ∣ U) ∧ (¬3 ∣ U) := by
  have h := congrArg (· % 12) he
  change (16588800*V) % 12 = (16588957*U+1) % 12 at h
  rw [Nat.mul_mod, Nat.add_mod, Nat.mul_mod] at h
  simp only [show (16588800:Nat)%12=0 by decide, show (16588957:Nat)%12=1 by decide,
    Nat.zero_mul, Nat.mod_mod] at h
  omega

/-- For any number of fresh factors in the seven-prime-core equation, their
successor product is divisible by three and by a power of two one larger than the
number of factors. -/
theorem successor_powers {xs : List Nat}
    (he : 16588800*(xs.map Nat.succ).prod = 16588957*xs.prod+1) :
    3 ∣ (xs.map Nat.succ).prod ∧
    2^(xs.length + 1) ∣ (xs.map Nat.succ).prod := by
  obtain ⟨h4,h3,no2,no3⟩ := clean_data he
  have clean (x : Nat) (hx : x ∈ xs) : (¬ 2∣x) ∧ (¬ 3∣x) :=
    ⟨fun h => no2 (Nat.dvd_trans h (member_factor hx)), fun h => no3 (Nat.dvd_trans h (member_factor hx))⟩
  have base (x : Nat) (hx : x ∈ xs) : 2∣x+1 := by
    have hn := (clean x hx).1
    omega
  have pick3 : ∃ x ∈ xs, 3∣x+1 := by
    apply Classical.byContradiction
    intro h
    have prod1 := one_product (xs := xs) (m := 3) (by decide) (by
      intro x hx
      have hn := (clean x hx).2
      have hn3 : ¬ 3∣x+1 := fun h' => h ⟨x,hx,h'⟩
      omega)
    exact (by decide : (2:Nat) ≠ 1) (h3.symm.trans prod1)
  have pick4 : ∃ x ∈ xs, 4∣x+1 := by
    apply Classical.byContradiction
    intro h
    have prod1 := one_product (xs := xs) (m := 4) (by decide) (by
      intro x hx
      have hn := (clean x hx).1
      have hn4 : ¬ 4∣x+1 := fun h' => h ⟨x,hx,h'⟩
      omega)
    exact (by decide : (3:Nat) ≠ 1) (h4.symm.trans prod1)
  constructor
  · obtain ⟨x,hx,hd⟩ := pick3
    exact Nat.dvd_trans hd (member_factor (List.mem_map.mpr ⟨x,hx,rfl⟩))
  · exact extra_dvd base pick4

/-- A necessary sieve for every tail length k in the fixed-core excess-six
search. The multiplier grows by a factor of two per fresh prime. -/
theorem tail_product_sieve {xs : List Nat}
    (he : 16588800*(xs.map Nat.succ).prod = 16588957*xs.prod+1) :
    16588800 * (3*2^(xs.length+1)) ∣ 16588957 * xs.prod + 1 := by
  obtain ⟨h3, h2⟩ := successor_powers he
  have hcop : Nat.Coprime 3 (2^(xs.length+1)) :=
    Nat.Coprime.pow_right _ (by decide : Nat.Coprime 3 2)
  rw [← he]
  exact Nat.mul_dvd_mul (Nat.dvd_refl _) (hcop.mul_dvd_of_dvd_of_dvd h3 h2)

end Erdos470Scout.General

#print axioms Erdos470Scout.General.successor_powers

#print axioms Erdos470Scout.General.tail_product_sieve
