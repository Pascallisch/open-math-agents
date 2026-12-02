import Std

namespace Erdos470.RepeatedFive

/-- The divisor-sum equation after removing the denominator four. -/
theorem reduced_equation {X m s : Int} :
    (5*X-1)*s=8*X*m+40 ↔ X*(5*s-8*m)=s+40 := by
  constructor <;> intro h <;> grind

/-- For s=8u, the power-of-five successor divides the shifted squarefree cofactor. -/
theorem shifted_cofactor {X m u : Int} (h : (5*X-1)*(8*u)=8*X*m+40) :
    (5*X-1) ∣ m+25 := by
  have h8 : 8*(X*(5*u-m))=8*(u+5) := by grind
  have h1 : X*(5*u-m)=u+5 := by omega
  refine ⟨5*u-m, ?_⟩
  calc m+25 = 5*(u+5)-(5*u-m) := by grind
    _ = 5*(X*(5*u-m))-(5*u-m) := by rw [h1]
    _ = (5*X-1)*(5*u-m) := by grind

/-- Integer factor identity for the one-remaining-prime checker. -/
theorem last_prime_factor {m s X p : Int}
    (h : X*(5*s*(p+1)-8*m*p)=s*(p+1)+40) :
    ((8*m-5*s)*X+s)*(5*s-(8*m-5*s)*p) = 8*m*s+40*(8*m-5*s) := by
  have h1 : X*(5*s-(8*m-5*s)*p)=s*(p+1)+40 := by
    calc X*(5*s-(8*m-5*s)*p) = X*(5*s*(p+1)-8*m*p) := by grind
      _ = _ := h
  calc ((8*m-5*s)*X+s)*(5*s-(8*m-5*s)*p) =
      (8*m-5*s)*(X*(5*s-(8*m-5*s)*p))+s*(5*s-(8*m-5*s)*p) := by grind
    _ = _ := by rw [h1]; grind

/-- Fixed-power two-prime product and sum identity used for the discriminant. -/
theorem last_pair_sum {A B p q : Int}
    (h : A*(p+1)*(q+1)-B*p*q=40) :
    (B-A)*(p*q)=A*(p+q+1)-40 := by grind

#print axioms reduced_equation
#print axioms shifted_cofactor
#print axioms last_prime_factor
#print axioms last_pair_sum
end Erdos470.RepeatedFive
