import Std

namespace Erdos470.TwoPrimePowers

/-- Clearing the two geometric denominators in either order. -/
theorem two_equations (m s p q z Q E D J : Int)
    (coef : D=p*s-2*(p-1)*m) (jcoef : J=2*(p-1)*m+D*q)
    (eqn : (p-1)*(q-1)*E=s*(p*z-1)*(q*Q-1)-2*m*z*Q*(p-1)*(q-1)) :
    (J*z-s*q)*Q=s*(p*z-1)+(p-1)*(q-1)*E ∧
    (J*Q-p*s)*z=s*(q*Q-1)+(p-1)*(q-1)*E := by
  constructor <;> grind

/-- Both remaining prime-power indices give a finite bound on the smaller base. -/
theorem first_prime_bound (m s p : Int) (hm : 0<m) (hp : 0<p)
    (index : 2*m*(p-1)^2<s*p^2) : (2*m-s)*p < 4*m := by
  by_cases bad : 4*m ≤ (2*m-s)*p
  · have lower := Int.mul_le_mul_of_nonneg_right bad (by omega : 0 ≤ p)
    grind
  · omega

end Erdos470.TwoPrimePowers
