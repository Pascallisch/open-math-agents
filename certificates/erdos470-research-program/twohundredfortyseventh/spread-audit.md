# Audit: reciprocal-mass spread with coprime divisor sum

Let N be odd abundant, gcd(N,σ(N))=1, 3|E=σ(N)−2N, and suppose all input exponents are odd. Put x=P⁻(N). Then 3∤Nσ(N). If p≡−1 mod 3 occurs to an odd exponent, 3|σ(p^a), so every input p is 1 mod 3. Also no two input primes r<q satisfy r|(q+1), since q+1 divides σ(q^a) for odd a.

In the progression 1 mod 3, the total prime reciprocal mass in [x,x^b] is (log b)/2+o(1) for each fixed b>1. For a fixed fine exponent mesh of [2,4], split at 3. In a bin q∈[x^u,x^v), v≤floor(u)+1, select early input primes r∈[x,x^(u/2−ε)]. Bombieri–Vinogradov for moduli 3r and CRT, summed over the selected subset, gives total edge reciprocal weight

    (log(v/u)/2) ∑_r 1/(r−1) + o(1).

The error is uniform over the selected subset because the sum of absolute errors is bounded over all eligible moduli. Every q thus charged is omitted from the support. It has at most j=floor(u) distinct early neighbors: j+1 primes at least x have product ≥x^(j+1), while their odd product divides (q+1)/2<x^(j+1). Divide the edge weight by j to lower-bound omitted late mass.

The early primes lie below x² and the charged late primes at or above x². Across the fixed mesh, the total late charging coefficient of a single early prime is at most ½ log 2<1. Thus replacing a missing early prime by a selected one can increase the lower bound on charged late omissions by less than the weight already paid for that early omission. The minimal combined omission bound occurs when all early primes are selected. Letting x→∞ first for fixed mesh and ε, then refining the mesh and taking ε↓0, gives

    Γ = ¼ ∫₂⁴ log(u/2)/[u floor(u)] du
      = (log 2)²/24 + (log(3/2))²/48.

This bound is uniform over the actual support. If P⁺(N)<x⁴, extend its support by the empty set to x⁴: the same estimate gives at most log 2−Γ+o(1) reciprocal input mass, contradicting abundance. Otherwise, prime harmonic mass from x⁴ to x^b is at most ½ log(b/4)+o(1). Since log I(N)≤∑_{p|N}1/(p−1), abundance forces

    liminf log P⁺(N)/log P⁻(N) ≥ 4 exp(2Γ) ≈ 4.192.

The limit refers to any sequence with x→∞. Odd exponent heights are arbitrary. This is a necessary spread condition, not a construction or a nonexistence proof.

## Fixed additional odd excess primes

The R247 manuscript's generalization also checks. Fix a finite set ℒ of odd primes containing 3, each dividing E throughout the family, and W=∏ℓ∈ℒ ℓ. Allowed input classes modulo W exclude 0 and −1 at every ℓ and have density ρ=∏(ℓ−2)/(ℓ−1)≤1/2. For each sufficiently large early r there are exactly |𝒞| reduced CRT classes modulo Wr for the admissible late endpoint; Bombieri–Vinogradov applies uniformly after summing errors over all those fixed-many classes and the arbitrary selected set of early r. The late edge factor is ρ and the full early pool contributes another factor ρ. With

    J = ∫₂⁴ log(u/2)/[u floor(u)] du,

the omitted mass is at least ρ²J+o(1), and the same early-omission charging works since ρ log 2<1. Abundance yields

    liminf log P⁺(N)/log P⁻(N) ≥ 2^(1/ρ) exp(ρJ).

The modulus W and set ℒ must remain fixed as the least prime grows. For ℒ={3}, ρ²J is the Γ above. The argument still requires all input exponents odd; the shifted-edge and class exclusions are not justified for arbitrary even exponents.

## Arbitrary exponent heights: an even-base mass bound

For arbitrary positive exponent heights, apply the omitted-prime argument only to the odd-height bases. They still lie in the same admissible classes and have no shifted-prime edges among themselves. An admissible prime of even height is counted as omitted from this odd-height subfamily, which is exactly what this upper bound needs. If P⁺(N)≤p^B for fixed B≥2, stopping the late cells at min(B,4) yields

    ∑_{p_i: a_i odd} 1/p_i ≤ ρ log B − ρ² J(min(B,4)) + o(1),

where J(v)=∫₂ᵛ log(u/2)/[u floor(u)] du. The abundance inequality for all bases then gives

    ∑_{p_i: a_i even} 1/p_i ≥ log 2 − ρ log B + ρ² J(min(B,4)) − o(1).

Only a positive right-hand side has content. In particular, for B=4 and ℒ={3}, it is Γ−o(1). Every supported base is at least p=P⁻(N), so there are at least (Γ−o(1))p even-height bases. This corollary does not assume the even-height bases obey the odd-height residue or edge restrictions.
