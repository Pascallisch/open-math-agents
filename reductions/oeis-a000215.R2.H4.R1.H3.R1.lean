import OMAReductions.R_oeis_a000215_R2_H4_R1

namespace OMA.R_oeis_a000215_R2_H4_R1_H3_R1

/-- In the family with 2-adic valuation four and one odd prime, only 241 can remain. -/
def H1 : Prop :=
  ∀ p k : ℕ, p.Prime → p ≠ 2 → 0 < k →
    let x := 16 * p ^ k
    x ^ 4 - 1 ∣ 2 ^ x - 1 → p = 241 ∧ k % 4 = 1

/-- The family with 2-adic valuation five and one odd prime is excluded. -/
def H2 : Prop :=
  ∀ p k : ℕ, p.Prime → p ≠ 2 → 0 < k →
    let x := 32 * p ^ k
    ¬ (x ^ 4 - 1 ∣ 2 ^ x - 1)

/-- The surviving one-prime family with 2-adic valuation four. -/
def H3 : Prop :=
  ∀ k : ℕ, 0 < k → k % 4 = 1 →
    let x := 16 * 241 ^ k
    ¬ (x - 1).Prime →
    (∀ m : ℕ, m ∣ x ^ 2 + 1 → m < 2 ^ (m.primeFactors.lcm fun q => x.gcd (q - 1))) →
    ¬ (x ^ 4 - 1 ∣ 2 ^ x - 1)

/-- All other multiples of sixteen under the inherited restrictions. -/
def H4 : Prop :=
  ∀ x : ℕ, 4 < x → 16 ∣ x → ¬ (x - 1).Prime →
    (¬ ∃ s : ℕ, x = 2 ^ s) →
    (∀ p k : ℕ, p.Prime → p ≠ 2 → 0 < k →
      x ≠ 16 * p ^ k ∧ x ≠ 32 * p ^ k) →
    (∀ m : ℕ, m ∣ x ^ 2 + 1 → m < 2 ^ (m.primeFactors.lcm fun q => x.gcd (q - 1))) →
    ¬ (x ^ 4 - 1 ∣ 2 ^ x - 1)

theorem main : H1 → H2 → H3 → H4 → OMA.R_oeis_a000215_R2_H4_R1.H3 := by
  classical
  intro h1 h2 h3 h4 x hx hd hn hpow _h16 _h32 hm h
  by_cases h16 : ∃ p k : ℕ, p.Prime ∧ p ≠ 2 ∧ 0 < k ∧ x = 16 * p ^ k
  · obtain ⟨p, k, hp, hp2, hk, rfl⟩ := h16
    obtain ⟨rfl, hk4⟩ := h1 p k hp hp2 hk h
    exact h3 k hk hk4 hn hm h
  by_cases h32 : ∃ p k : ℕ, p.Prime ∧ p ≠ 2 ∧ 0 < k ∧ x = 32 * p ^ k
  · obtain ⟨p, k, hp, hp2, hk, rfl⟩ := h32
    exact h2 p k hp hp2 hk h
  exact h4 x hx hd hn hpow
    (fun p k hp hp2 hk => ⟨fun e => h16 ⟨p, k, hp, hp2, hk, e⟩,
      fun e => h32 ⟨p, k, hp, hp2, hk, e⟩⟩) hm h

end OMA.R_oeis_a000215_R2_H4_R1_H3_R1
