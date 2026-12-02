import Std

/- Exact integer arithmetic for a twelve-prime search for Erdős 470(i).
   This file depends only on the Lean standard library. -/
namespace Erdos470Scout

private theorem five_dvd {a b c d e A B C D E : Nat}
    (ha : a ∣ A) (hb : b ∣ B) (hc : c ∣ C) (hd : d ∣ D) (he : e ∣ E) :
    a*b*c*d*e ∣ A*B*C*D*E :=
  Nat.mul_dvd_mul (Nat.mul_dvd_mul (Nat.mul_dvd_mul (Nat.mul_dvd_mul ha hb) hc) hd) he

private theorem one_residue {m x y : Nat} (hm : 1 < m) (hx : x % m = 1) (hy : y % m = 1) :
    (x*y) % m = 1 := by
  rw [Nat.mul_mod, hx, hy]
  simpa using Nat.mod_eq_of_lt hm

private theorem all_one {m a b c d e : Nat} (hm : 1 < m) (ha : a % m = 1)
    (hb : b % m = 1) (hc : c % m = 1) (hd : d % m = 1) (he : e % m = 1) :
    (a*b*c*d*e) % m = 1 :=
  one_residue hm (one_residue hm (one_residue hm (one_residue hm ha hb) hc) hd) he

private theorem oneFour {x : Nat} (hx : ¬2 ∣ x) (h : x % 4 ≠ 3) : x % 4 = 1 := by omega
private theorem oneThree {x : Nat} (hx : ¬3 ∣ x) (h : x % 3 ≠ 2) : x % 3 = 1 := by omega

private theorem succTwo {x : Nat} (hx : ¬2 ∣ x) : 2 ∣ x+1 := by omega
private theorem succThree {x : Nat} (hx : x%3 = 2) : 3 ∣ x+1 := by omega
private theorem succFour {x : Nat} (hx : x%4 = 3) : 4 ∣ x+1 := by omega

private theorem combined {x : Nat} (ha : 3 ∣ x) (hb : 64 ∣ x) : 192 ∣ x := by omega

private theorem input_mod {U V : Nat} (he : 16588800*V = 16588957*U+1) :
    U % 4 = 3 ∧ U % 3 = 2 ∧ (¬2 ∣ U) ∧ (¬3 ∣ U) := by
  have h := congrArg (· % 12) he
  change (16588800*V) % 12 = (16588957*U+1) % 12 at h
  rw [Nat.mul_mod, Nat.add_mod, Nat.mul_mod] at h
  simp only [show (16588800:Nat)%12=0 by decide, show (16588957:Nat)%12=1 by decide,
    Nat.zero_mul, Nat.mod_mod] at h
  omega

private theorem output_mod {U k : Nat} (he : 3185049600*k = 16588957*U + 1) :
    U % 3185049600 = 3123026507 := by
  have h := congrArg (62023093 * ·) he.symm
  omega

/-- The equation forces both the claimed product residue and the factor 192 in
the product of successors. This holds even without assuming that the five
parameters are primes. -/
theorem five_tail_residue {a b c d e : Nat}
    (heq : 16588800 * ((a+1)*(b+1)*(c+1)*(d+1)*(e+1)) = 16588957*(a*b*c*d*e) + 1) :
    192 ∣ (a+1)*(b+1)*(c+1)*(d+1)*(e+1) ∧
    (a*b*c*d*e) % 3185049600 = 3123026507 := by
  obtain ⟨hm4, hm3, no2, no3⟩ := input_mod heq
  have clean (x : Nat) (hx : x ∣ a*b*c*d*e) : (¬ 2 ∣ x) ∧ (¬ 3 ∣ x) :=
    ⟨fun h => no2 (Nat.dvd_trans h hx), fun h => no3 (Nat.dvd_trans h hx)⟩

  have ha := clean a (by simpa using five_dvd (Nat.dvd_refl a) (Nat.one_dvd b) (Nat.one_dvd c) (Nat.one_dvd d) (Nat.one_dvd e))
  have hb := clean b (by simpa using five_dvd (Nat.one_dvd a) (Nat.dvd_refl b) (Nat.one_dvd c) (Nat.one_dvd d) (Nat.one_dvd e))
  have hc := clean c (by simpa using five_dvd (Nat.one_dvd a) (Nat.one_dvd b) (Nat.dvd_refl c) (Nat.one_dvd d) (Nat.one_dvd e))
  have hd := clean d (by simpa using five_dvd (Nat.one_dvd a) (Nat.one_dvd b) (Nat.one_dvd c) (Nat.dvd_refl d) (Nat.one_dvd e))
  have he := clean e (by simpa using five_dvd (Nat.one_dvd a) (Nat.one_dvd b) (Nat.one_dvd c) (Nat.one_dvd d) (Nat.dvd_refl e))
  have four : a % 4 = 3 ∨ b % 4 = 3 ∨ c % 4 = 3 ∨ d % 4 = 3 ∨ e % 4 = 3 := by
    apply Classical.byContradiction
    intro hn
    simp only [not_or] at hn
    have h := all_one (m := 4) (by decide) (oneFour ha.1 hn.1) (oneFour hb.1 hn.2.1) (oneFour hc.1 hn.2.2.1) (oneFour hd.1 hn.2.2.2.1) (oneFour he.1 hn.2.2.2.2)
    exact (by decide : (3 : Nat) ≠ 1) (hm4.symm.trans h)
  have three : a % 3 = 2 ∨ b % 3 = 2 ∨ c % 3 = 2 ∨ d % 3 = 2 ∨ e % 3 = 2 := by
    apply Classical.byContradiction
    intro hn
    simp only [not_or] at hn
    have h := all_one (m := 3) (by decide) (oneThree ha.2 hn.1) (oneThree hb.2 hn.2.1) (oneThree hc.2 hn.2.2.1) (oneThree hd.2 hn.2.2.2.1) (oneThree he.2 hn.2.2.2.2)
    exact (by decide : (2 : Nat) ≠ 1) (hm3.symm.trans h)
  have h64 : 64 ∣ (a+1)*(b+1)*(c+1)*(d+1)*(e+1) := by
    rcases four with h | h | h | h | h
    · exact five_dvd (succFour h) (succTwo hb.1) (succTwo hc.1) (succTwo hd.1) (succTwo he.1)
    · exact five_dvd (succTwo ha.1) (succFour h) (succTwo hc.1) (succTwo hd.1) (succTwo he.1)
    · exact five_dvd (succTwo ha.1) (succTwo hb.1) (succFour h) (succTwo hd.1) (succTwo he.1)
    · exact five_dvd (succTwo ha.1) (succTwo hb.1) (succTwo hc.1) (succFour h) (succTwo he.1)
    · exact five_dvd (succTwo ha.1) (succTwo hb.1) (succTwo hc.1) (succTwo hd.1) (succFour h)
  have h3 : 3 ∣ (a+1)*(b+1)*(c+1)*(d+1)*(e+1) := by
    rcases three with h | h | h | h | h
    · exact five_dvd (succThree h) (Nat.one_dvd (b+1)) (Nat.one_dvd (c+1)) (Nat.one_dvd (d+1)) (Nat.one_dvd (e+1))
    · exact five_dvd (Nat.one_dvd (a+1)) (succThree h) (Nat.one_dvd (c+1)) (Nat.one_dvd (d+1)) (Nat.one_dvd (e+1))
    · exact five_dvd (Nat.one_dvd (a+1)) (Nat.one_dvd (b+1)) (succThree h) (Nat.one_dvd (d+1)) (Nat.one_dvd (e+1))
    · exact five_dvd (Nat.one_dvd (a+1)) (Nat.one_dvd (b+1)) (Nat.one_dvd (c+1)) (succThree h) (Nat.one_dvd (e+1))
    · exact five_dvd (Nat.one_dvd (a+1)) (Nat.one_dvd (b+1)) (Nat.one_dvd (c+1)) (Nat.one_dvd (d+1)) (succThree h)
  have h192 : 192 ∣ (a+1)*(b+1)*(c+1)*(d+1)*(e+1) := combined h3 h64
  refine ⟨h192, ?_⟩
  obtain ⟨k, hk⟩ := h192
  rw [hk] at heq
  rw [← Nat.mul_assoc] at heq
  exact output_mod (k := k) heq

end Erdos470Scout

#print axioms Erdos470Scout.five_tail_residue
