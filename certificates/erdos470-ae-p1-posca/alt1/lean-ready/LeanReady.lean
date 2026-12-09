import Mathlib.NumberTheory.ArithmeticFunction.Misc
open ArithmeticFunction
open scoped ArithmeticFunction.sigma
-- readiness smoke test: σ API loads, evaluates, and multiplicativity applies
example : σ 1 3 = 4 := by decide
theorem sigma_mul_coprime_test : σ 1 (3 * 5) = σ 1 3 * σ 1 5 :=
  isMultiplicative_sigma.map_mul_of_coprime (by decide)
