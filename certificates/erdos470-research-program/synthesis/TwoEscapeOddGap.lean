import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

namespace Erdos470.TwoEscapeOddGap

/-- The integer identity left by two squared exterior primes is impossible
    once their sum is at least 28. -/
theorem no_square_pair_identity (P D : ℤ) (hP : 28 ≤ P)
    (h : (24*P-9)*D = 15*P^2+40*P+20) : False := by
  let k : ℤ := 192*D - 120*P - 365
  have hk : (8*P-3)*k = 2375 := by
    dsimp [k]
    nlinarith only [h]
  have hleft : 221 ≤ 8*P-3 := by omega
  have hkpos : 1 ≤ k := by
    by_contra! hneg
    have hle : (8*P-3)*k ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)
    omega
  have hkmax : k ≤ 10 := by
    by_contra! hlarge
    have hlo : (221 : ℤ)*11 ≤ (8*P-3)*k := by
      exact mul_le_mul hleft (by omega) (by norm_num) (by omega)
    omega
  interval_cases k <;> omega

/-- Exact specialization of the normalized low-excess equation after K = 3.
    Here P is the sum of the exterior primes, H their product and D their
    squared difference. -/
theorem no_odd_low_specialization (a P H D : ℤ) (hP : 28 ≤ P)
    (hK : 2*a*(P-1) = 3*(H+1))
    (hdisc : 4*H = P^2-D)
    (he : let T := H*(P-1)+(P-1)^2+3*(P-1)+3
          a*(2*T-1)=3*(H^2+T)-2) : False := by
  let T := H*(P-1)+(P-1)^2+3*(P-1)+3
  change a*(2*T-1)=3*(H^2+T)-2 at he
  have hF : 3*(H+1)*(2*T-1)-2*(P-1)*(3*(H^2+T)-2)=0 := by
    nlinarith only [congrArg (fun z : ℤ => (2*T-1)*z) hK,
      congrArg (fun z : ℤ => 2*(P-1)*z) he]
  apply no_square_pair_identity P D hP
  dsimp [T] at hF
  nlinarith only [congrArg (fun z : ℤ => (24*P-9)*z) hdisc, hF]

end Erdos470.TwoEscapeOddGap
