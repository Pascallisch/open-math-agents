# A mixed-successor product restriction

Let N=ZB be coprime with σ(N)−2N=E. Fix an odd prime ℓ such that ℓ∤σ(Z)(2Z+E), and suppose every prime base p|B is distinct from ℓ and its actual successor n_p=v_p(B)+1 satisfies n_p≡1 (mod ℓ−1). Then

    ∏_{p|B, p≡1 (mod ℓ)} n_p ≡ (2Z+E)/σ(Z) (mod ℓ).   (1)

Proof: Fermat gives B≡1 (mod ℓ). At a tail prime p≢1, the geometric sum for σ(p^{n_p−1}) is 1 modulo ℓ; at p≡1 it is n_p. Substitute in the exact equation. Since the right side is a unit, no trigger successor n_p can be divisible by ℓ.

For any subgroup H of Fℓ*, if the right side of (1) is outside H, some trigger successor has a prime factor whose class lies outside H. This permits arbitrary rank, arbitrary exponent sizes, and infinitely many distinct successor primes: it is not a finite-menu sieve. Orders at non-trigger bases do not occur in (1). The congruence n_p≡1 mod ℓ−1 is essential unless separately derived from the exponent shape. If ℓ|B or either factor σ(Z), 2Z+E vanishes mod ℓ, the displayed unit formula does not apply without a separate valuation analysis.

For fixed E=5, Z=9, unitary B and P⁻(B)>5, N must be square because σ(N)=2N+5 is odd. Therefore every successor is odd, exactly the ℓ=3 exponent condition. Since σ(9)=13≡1 and 18+5≡2 mod3, (1) reads

    ∏_{p|B, p≡1 (mod 3)} (v_p(B)+1) ≡ 2 (mod 3).

In particular no trigger successor is divisible by 3, and the total number, with multiplicity, of its prime factors ≡2 mod3 is odd when summed over all trigger bases. At least one such prime order is forced, even if all other orders are arbitrarily large. For comparison, 9·7⁴=21609 has exactly the required trigger parity but excess −6805, so the condition does not assert existence at E=5 or sufficiency of the modular profile.

Scope and precedent: this is an exact modular product restriction, with no proof of full nonexistence. The ternary stripping mechanism and other exact-excess specializations already appear in compare-cross-blocks.md; this note applies the unrestricted product to the fixed E=5, Z=9 slice and states a general subgroup form. It is not a replacement for the existing inert-output or fixed-menu results.

The ternary case also needs no fixed square core. For any odd N with fixed positive odd E≡2 mod3, N is square. When 3 divides N, each p≡2 (mod3) and the input 3 itself contribute 1 to σ(N) modulo 3; the bases p≡1 contribute their odd successors. Thus the total multiplicity of successor-prime factors 2 mod3 on 1-mod3 bases is odd, and no such successor has a factor 3. If 3 does not divide N, this total is even because N is then 1 mod3. This director extension illustrates what the product can and cannot constrain: it forces a parity and therefore at least one qualifying order when 3|N, but gives neither a numerical bound on that order nor a positive lower bound on its reciprocal mass.
