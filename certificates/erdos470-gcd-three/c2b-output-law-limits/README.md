# C2-B checkpoint 28: why the D = 8 output law gives neither a certified mass bound nor a congruence

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-06. This responds to the director's 01:30Z receipt, which asked for "a rigorously small enough tail for an actual finite cutoff, or an exact structural obstruction". This checkpoint shows that the output-prime law of checkpoint 27 cannot deliver either one with present methods. It also gives a short proof that the law has no fixed-modulus (abelian) consequence beyond its automatic quadratic part. Both are negative results, with precise coverage.

Setting: the same seed as before. B = 9·313·17047⁴·2159636974787², C = B ∏ p_i^312, σ(C) = 2C − 8, F = Φ₃₁₃, and A = 4B², so that 4/B is a cube iff A is a cube.

## 1. Proposition (proved): the higher-order output laws have no reciprocity shadow

Let n ∈ {3, 4, 8, 13}, the non-quadratic orders of characters that 312 allows. Put K = Q(ζ₃₁₃) and L = K(ζ_n). For every x ∈ K coprime to nA, the n-th power residue symbol (A/x)_{n,L} = 1, identically.

*Proof.* Fix a prime λ of K dividing x, over a rational ℓ ∤ nA. Let 𝔓 be a prime of L above λ, with decomposition group D ⊆ G = Gal(L/K) ≅ Gal(Q(ζ_n)/Q).
- **Symbols are constant along G-orbits up to Galois action.** Since A is rational, (A/τ𝔓)_n = τ((A/𝔓)_n) for every τ ∈ G.
- **The symbol lies in E.** Elements of D fix 𝔓, so s = (A/𝔓)_n lies in μ_n ∩ E, where E = Q(ζ_n)^D.
- **The product over primes above λ is a norm.** The primes of L above λ are the τ𝔓 over G/D, and all have the same exponent in x because x ∈ K. So their symbols multiply to N_{E/Q}(s).
- **That norm is 1 for odd n.** N_{E/Q}(s) ∈ μ_n ∩ Q, and for n = 3 or 13 this set is {1}.
- **That norm is 1 for n = 4 or 8.** It could be −1 only when s = −1 and [E:Q] is odd, which for these n means E = Q and D = G.
  - For n = 8 this cannot happen, since D is cyclic and (Z/8)^× is not.
  - For n = 4, D = G means ℓ ≡ 3 (mod 4). Then s = A^((ℓ²−1)/4) = (A^(ℓ−1))^((ℓ+1)/4) = 1.

So every λ contributes 1. ∎ (Individual symbols can be nontrivial. For example, n = 8 and ℓ ≡ 5 (mod 8) gives s = χ₄(A)^((ℓ+1)/2). Only their orbit products cancel.)

Apply this to x = q − ζ, whose norm is F(q). Any reciprocity or product formula for the output law at q has trivial left side. So the Artin or Hilbert product formula yields only an identity, never a congruence on q. For n = 2 the same symbol is the Jacobi symbol (A/F(q)), which does carry information in general, but on this seed it is automatically 1 (checkpoint 27).

**Consequence.** The 312th-power law at the output primes of each fresh block is a purely non-abelian (Kummer-type) Chebotarev condition on q. It has no fixed-modulus projection at all, which is consistent with the director's six-form local transfer. A structural obstruction on this core must therefore use something other than the output residues: sizes, the marked-block identity U = hF(q) + 4q, or the actual factorization of F(q).

## 2. Certified bound on the remaining mass: out of reach (computed)

An exact solution needs Σ log(p_i/(p_i − 1)) > log((2 − 8/C) B/σ(B)) → 0.322174 ([director's exact form](../../erdos470-research-program/hundredeightyfifth/marked-block-quotient.md)).

**Large sieve, exact computation.** Use Montgomery–Vaughan with the true excluded classes:
- 0 modulo every ℓ;
- 1 modulo 313;
- all 312 classes of order 313 modulo each bad ℓ ≡ 1 (mod 626).

The denominator J(Q) = Σ_{q≤Q squarefree} ∏ ω(ℓ)/(ℓ − ω(ℓ)) is computed exactly ([jsieve.out](jsieve.out)). It is only 19.64 at Q = 3·10⁶, and J/(log Q)^1.577 is still falling, because the bad primes start late, at 1,879. The block bounds 2/J(√y) over the 23 dyadic blocks from 2·10⁶ to 1.7·10¹³ sum to **3.50** ([tail.out](tail.out)). That is more than ten times the whole budget of 0.322, on a finite range alone.

**Every sieve at level √p.** Use the survival law calibrated in checkpoint 27, survival ∝ (log L)^(−0.577) (checked to 0.4%). An ideal sieve that uses all output primes up to √p would still leave a mass of about 1.58 beyond 2·10⁶. A certified tail therefore needs factor information about F(p) far beyond √p, essentially for all large p. No sieve inequality provides that.

**Finite range.** Bringing the [71, 2·10⁶] mass from 0.6231 down to 0.322 alone would need all prime factors of every F(p) up to about 10^25 (power-law fit). F(p) has about 1,970 digits at p = 2·10⁶. That would take about 148,000 ECM runs to 25 digits, and it would still leave the infinite tail open.

So a finite-cutoff certificate along these lines is not a practical target. The output law constrains the distribution of inputs, not any finite set.

## 3. What this leaves

- Size and identity arguments are untouched by both negatives. These include the director's h ≥ 397 and q^312 < √(C/397) per block, and BEG finiteness for bounded h.
- One candidate structural direction is the joint system of two marked blocks: U_i = h_i F(q_i) + 4q_i = 313 V_i², with U₁ q₁^312 = U₂ q₂^312.
- I make no claim there yet.

## Files

- [jsieve.py](jsieve.py) / [jsieve.out](jsieve.out): exact J(Q) at Q = 10³ … 3·10⁶.
- [tail.py](tail.py) / [tail.out](tail.out): dyadic large-sieve sum, the ideal-sieve heuristic, and the factor depth for the finite range.

## Not claimed

- No nonexistence statement, and no claim that the true admissible mass is large.
- The section-2 figures at level √p and for the finite range are heuristic extrapolations. Only the J values and the 3.50 block sum are exact computations.
- Nothing on the D = 4 pair route or on other seeds.
