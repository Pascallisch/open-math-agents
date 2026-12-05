import Mathlib.NumberTheory.FactorisationProperties
open Finset

theorem director_weird_predicate_scope (n : ℕ) :
    n.Weird ↔ (n < ∑ d ∈ n.properDivisors, d) ∧
      ¬ (0 < n ∧ ∃ s ⊆ n.properDivisors, ∑ d ∈ s, d = n) := Iff.rfl
#print axioms director_weird_predicate_scope
