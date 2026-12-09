import Mathlib.NumberTheory.ArithmeticFunction.Misc
/-!
Erdős 470(i) ALT1 (card 25430e1107), Posca. Abstract forms of the two local obstructions.
Lemma M4: if 8 ∣ σ(A), A ≡ 1 (mod 4), and m = k² with k odd and gcd(A, m) = 1, then σ(A·m) ≠ 2·A·m − 6.
  (Instance: P = H_b · q^a · R^c with a, c even, k = q^(a/2) R^(c/2); 8 = σ(7) ∣ σ(H_b), H_b ≡ 1 mod 4.)
Lemma G: if a prime p ≥ 5 divides both A and σ(A), and gcd(A, m) = 1, then σ(A·m) ≠ 2·A·m − 6.
Natural-number subtraction is truncated; the proofs handle 2Am < 6 via σ(Am) > 0.
-/
open ArithmeticFunction
open scoped ArithmeticFunction.sigma

theorem lemmaM4 (A k : ℕ) (h8 : 8 ∣ σ 1 A) (hA : A % 4 = 1) (hk : k % 2 = 1)
    (hcop : Nat.Coprime A (k ^ 2)) : σ 1 (A * k ^ 2) ≠ 2 * (A * k ^ 2) - 6 := by
  intro h
  have hmul : σ 1 (A * k ^ 2) = σ 1 A * σ 1 (k ^ 2) :=
    isMultiplicative_sigma.map_mul_of_coprime hcop
  have h8' : 8 ∣ σ 1 (A * k ^ 2) := by rw [hmul]; exact Dvd.dvd.mul_right h8 _
  have hk4 : k ^ 2 % 4 = 1 := by
    have : k % 4 = 1 ∨ k % 4 = 3 := by omega
    rcases this with h1 | h1 <;> simp [Nat.pow_mod, h1]
  have hn : (A * k ^ 2) % 4 = 1 := by rw [Nat.mul_mod, hA, hk4]
  generalize A * k ^ 2 = n at *
  have hpos := sigma_pos 1 n (by omega)
  generalize σ 1 n = S at *
  omega

theorem lemmaG (A m p : ℕ) (hp : p.Prime) (h5 : 5 ≤ p) (hpA : p ∣ A) (hps : p ∣ σ 1 A)
    (hcop : Nat.Coprime A m) (hm : m ≠ 0) (hA0 : A ≠ 0) : σ 1 (A * m) ≠ 2 * (A * m) - 6 := by
  intro h
  have hmul : σ 1 (A * m) = σ 1 A * σ 1 m := isMultiplicative_sigma.map_mul_of_coprime hcop
  have h1 : p ∣ σ 1 (A * m) := by rw [hmul]; exact Dvd.dvd.mul_right hps _
  have h2 : p ∣ A * m := Dvd.dvd.mul_right hpA _
  have hpos := sigma_pos 1 (A * m) (Nat.mul_ne_zero hA0 hm)
  generalize A * m = n at *
  generalize σ 1 n = S at *
  have h6 : S + 6 = 2 * n := by omega
  have h3 : p ∣ 2 * n := Dvd.dvd.mul_left h2 2
  have h7 : p ∣ 6 := by
    rw [← h6] at h3
    exact (Nat.dvd_add_right h1).mp h3
  have := Nat.le_of_dvd (by norm_num) h7
  have h56 : p = 5 ∨ p = 6 := by omega
  rcases h56 with rfl | rfl
  · exact absurd h7 (by decide)
  · exact absurd hp (by decide)

/-- Concrete check: the pinned A0 data satisfy the hypotheses mod 8 / mod 4 (σ(7) = 8, A0 ≡ 1 mod 4 is checked numerically in local/lemma_M4.py). -/
example : σ 1 7 = 8 := by decide
