import Std

namespace EvenTerminal

/-- Sum of q^i for 0 ≤ i < n, over integers. -/
def geom (q : Int) : Nat → Int
  | 0 => 0
  | n + 1 => geom q n + q ^ n

/-- Exact finite geometric concatenation, without division or invertibility. -/
theorem geom_add (q : Int) (n m : Nat) :
    geom q (n + m) = geom q n + q ^ n * geom q m := by
  induction m with
  | zero => simp [geom]
  | succ m ih =>
      simp [geom, ih, Int.pow_add, Int.mul_add, Int.add_assoc]

/-- The candidate cofactor in the even-exponent parametrization. -/
def terminal (q z e : Int) (j : Nat) : Int :=
  z * geom q (2 * j + 1) - e * q

/-- Exact difference identity for every two indices in increasing order. -/
theorem terminal_difference (q z e : Int) (j d : Nat) :
    terminal q z e (j + d) =
      terminal q z e j + z * q ^ (2 * j + 1) * geom q (2 * d) := by
  have hexp : 2 * (j + d) + 1 = (2 * j + 1) + 2 * d := by omega
  simp only [terminal, hexp, geom_add, Int.mul_add, Int.mul_assoc]
  omega

/-- Even geometric blocks are a multiple of q+1. -/
theorem geom_even (q : Int) (d : Nat) :
    geom q (2 * d) = (q + 1) * geom (q ^ 2) d := by
  induction d with
  | zero => simp [geom]
  | succ d ih =>
      have hd : 2 * (d + 1) = 2 * d + 2 := by omega
      rw [hd, geom_add, ih]
      simp [geom, Int.pow_mul, Int.pow_one, Int.mul_add, Int.add_mul,
        Int.mul_comm, Int.add_comm]

/-- Exact even-terminal difference, factored by q+1. -/
theorem terminal_difference_factored (q z e : Int) (j d : Nat) :
    terminal q z e (j + d) = terminal q z e j +
      (q + 1) * (z * q ^ (2 * j + 1) * geom (q ^ 2) d) := by
  rw [terminal_difference, geom_even]
  simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]

/-- Every even-exponent cofactor has the same residue as z−eq modulo q+1. -/
theorem terminal_fixed_residue (q z e : Int) (j : Nat) :
    ∃ k : Int, terminal q z e j = (z - e * q) + (q + 1) * k := by
  refine ⟨z * q * geom (q ^ 2) j, ?_⟩
  have h := terminal_difference_factored q z e 0 j
  simpa [terminal, geom, Int.pow_one, Int.mul_assoc] using h

/-- The entire family stays at residue 6 modulo 9 under the stated inputs. -/
theorem terminal_six_mod_nine (q z e r s : Int) (j : Nat)
    (hq : q + 1 = 9 * r) (hz : z - e * q = 6 + 9 * s) :
    ∃ k : Int, terminal q z e j = 6 + 9 * k := by
  obtain ⟨t, ht⟩ := terminal_fixed_residue q z e j
  refine ⟨s + r * t, ?_⟩
  rw [ht, hq, hz]
  simp [Int.mul_add, Int.mul_assoc, Int.add_assoc]

/-- The explicit excess-two residue family has cofactor residue 6 mod 9. -/
theorem excess_two_family (q z r s : Int) (j : Nat)
    (hq : q = 9 * r - 1) (hz : z = 14 + 18 * s) :
    ∃ k : Int, terminal q z 1 j = 6 + 9 * k := by
  have hq' : q + 1 = 9 * r := by omega
  have hz' : z - 1 * q = 6 + 9 * (1 + 2 * s - r) := by omega
  exact terminal_six_mod_nine q z 1 r (1 + 2 * s - r) j hq' hz'

end EvenTerminal

#print axioms EvenTerminal.geom_add
#print axioms EvenTerminal.terminal_difference_factored
#print axioms EvenTerminal.terminal_fixed_residue
#print axioms EvenTerminal.terminal_six_mod_nine
#print axioms EvenTerminal.excess_two_family
