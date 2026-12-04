# At least thirteen cofactor primes on the excess-30 cancellation curve

Consider a possible odd weird N=A u(u+4) with u and u+4 prime, A=2u+7 and σ(A)=2A−8, coprime to the two exterior primes. For u>5 the necessary conditions in [the square-cofactor computation](cores.md) give exactly two factors of 3 in A, and exclude primes 5,7,13,17,29 as well as simultaneous 11 and 19. Since σ(9)=13, A≡4 modulo 13. Checking u=3,5 directly gives no example.

Write A=ρ z², absorbing the even part of the Euler-prime power in z. Then ρ≡1 modulo four, ρ+1 divides σ(A) and ρ is a nonzero square modulo 13. At any odd prime ℓ|(ρ+1), the equation ρz²≡4 modulo ℓ forces z²≡−4. All such primes are therefore 1 modulo 4. Also 3 cannot divide σ(A)=2A−8, forcing ρ≡1 modulo 3. If 5 divided σ(A) then A≡4 modulo 5 and (A+1)/2=u+4 would be divisible by 5. Thus ρ cannot be −1 modulo 5. A direct trial of primes gives 313 and 337 as the first two permitted by these conditions. These are necessary values only.

Suppose for contradiction that A has at most twelve distinct prime divisors. With no ordinary prime apart from 3 and ρ, its abundancy is at most (13/9)(313/312), too small for 2−8/A; with at least one more it has size A≥9·313·11². Apart from 3 and ρ there are at most ten further primes. If 11 is absent, saturate the ten smallest remaining allowed bases. If 11 is present, omit 19; the ten greatest possible saturated factors then correspond to

    11, 23, 31, 37, 41, 43, 47, 53, 59, 61.

Using the next permitted Euler prime or replacing any of these ten ordinary bases by a larger one puts the saturated index below 2−8/(9·313·11²). The three exact comparisons are in the [director's replay](core-review.txt). Having fewer bases can only reduce these upper estimates. The sole support left has Euler prime 313 and all ten displayed bases.

Here 313 is a nonsquare modulo 7. If 7 divided σ(A), then A≡4 modulo 7, impossible because A=313z². Both σ(11²) and σ(23²) are divisible by 7. These two ordinary primes must therefore occur to powers at least four. At those fourth powers, the other eight ordinary primes at exponent two, and 313 at exponent one, the index is already at least

    373482713356693031456855138618186490 / 186740050515103080680121654519389329 > 2,

contrary to deficiency. Thus A has at least thirteen distinct prime divisors, and N at least fifteen. This conclusion concerns the stated curve.

The literature scout found the Euler-prime restrictions and the one-support contradiction. Team Existence independently developed the cofactor rank and representation envelopes. The director checked the deductions and recomputed all the rational upper and lower bounds by a separate [calculation](core-review.py). Dot's referee review is pending.
