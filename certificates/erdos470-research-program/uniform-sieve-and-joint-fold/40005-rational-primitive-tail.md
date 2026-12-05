# Rational primitive structure of the 40005 high-gap tail

Put X=40005 and R=2X/σ(X)=13335/13312. Suppose U is odd, q=P⁻(U), and

    m=13312σ(U)−13335U,      13312<m<q/6.

These inequalities imply q>79872=σ(X), gcd(X,U)=1 and E(XU)=6m∈(σ(X),q). Every proper divisor of XU below q divides X, and all such divisors together sum to σ(X)<E; hence XU is weird. The previously checked saturation inequality implies that U has at least 139 distinct prime bases. Strict primitivity follows automatically: in every one-prime deletion of XU, at least one other fresh tail prime >E remains, so the divisor sum of the fully deleted cofactor is >E; the deletion identity makes the immediate divisor deficient. Thus this one exact rational-index problem already includes the weirdness and primitivity requirements.

More strongly, U itself is strictly primitive at the rational abundance level R:

    I(U)>R,    I(A)<R for every proper divisor A|U.

For any odd A, Φ(A)=13312σ(A)−13335A cannot vanish, because gcd(13312,13335)=1 and 13312 cannot divide A. If a proper A had Φ(A)>0, then Φ(A)≥1 and index monotonicity gives

    m = 13312 U(I(U)−R)
      ≥ (U/A) Φ(A) ≥ q > m,

contradiction. This works for compound prime powers and arbitrary rank; the rational-level primitive concept and fixed-rank finiteness have earlier Dickson/Shapiro antecedents and are not claimed as new. It converts the high-gap problem to a first crossing of the exact level 13335/13312, but it does not bound the number of tail bases.

For a repeated exact block r^a||U, write A=U/r^a, Δ=13335A−13312σ(A)>0 and β=13312σ(A). The preceding first power is still below R, while saturation is above R, so

    β/Δ < r < 1+β/Δ.

Hence there is at most one integer candidate r for that cofactor. The exact deletion identity is

    m = r Φ(U/r)+β,     r | β−m,

and all remaining prime bases are >6m. These are genuine simultaneous constraints but have not yielded an unrestricted-rank contradiction; the least-prime, gcd and 3-adic conditions are recorded in `40005-high-gap-excess.md`.

The strict lower endpoint is essential. The actual primitive semiperfect control U=577 satisfies

    13312σ(577)−13335·577=41,   6·41=246<577,

and gcd(U,σ(U))=1. Its completion XU=23082885 is strictly primitive, but its excess 246 lies below σ(X), and is represented as 127+105+9+5. Thus the exact normalized equality, rational-level primitivity and E<q do not by themselves rule out a completion. The remaining demand m>13312 is what makes the excess lie in the actual old-divisor gap. This reduction is not a proof of existence or nonexistence.
