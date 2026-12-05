# Independent audit: large-prime generator argument

Fix a prime ℓ>529 and h(z)=Φ₂₃(z). On z∈Fℓ* with h(z)≠0, the pairs (z²²,h(z)) generate H=(Fℓ*)²²×Fℓ*. If not, a nontrivial character of H annihilates them; extend it to the ambient product and take a primitive multiplicative character ρ of Fℓ*. For some exponents a,b mod ℓ−1, it forces

    ρ(z^(22a)h(z)^b)=1

at all at least ℓ−23 allowed inputs. If b≠0, h is separable since ℓ≠23; each of its 22 nonzero simple roots occurs with multiplicity b not divisible by ℓ−1, so the polynomial is not an (ℓ−1)-st power. The standard multiplicative character sum estimate has magnitude at most 22√ℓ because there are at most 23 distinct roots. But ℓ−23>22√ℓ exactly when ℓ>529. If b=0, nontriviality on H means 22a≠0 mod ℓ−1, so the sum over all nonzero z vanishes; removal of at most 22 zeros of h cannot leave ℓ−23 terms equal to 1. Thus no annihilator exists.

For the local equation Ky−U₀x=23, where x is a 22nd power and y a nonzero unit, K≠0 allows any x∈(Fℓ*)²² except the at most two values satisfying U₀x=−23 or +23. The group of 22nd powers has size at least (ℓ−1)/22≥24, so a choice exists. If U₀=0 both exclusions disappear. The equation supplies y and the next tuner at −1 has derivative

    −11Ky+22U₀x = 11(U₀x−23) ≠ 0 mod ℓ.

If K=0, the equation instead forces x=−23/U₀, and U₀ is necessarily nonzero; the derivative is −506, nonzero for ℓ>529. For this specific seed K=3Bxyz, and the only primes above 529 dividing K are the three already certified outputs. All have gcd(22,ℓ−1)=2, do not divide square U₀, and split −23, so −23/U₀ is a square and hence a 22nd power. Independent modular check:

    ℓ=1461606049, 2369005216117379957623141, 1137409090021:
    gcd(22,ℓ−1)=2, (−23/ℓ)=1, U₀≠0 mod ℓ.

This audit addresses the large-prime argument. It does not independently replay the finite local certificates through 529 or all-prime CRT bookkeeping.

**Attribution.** This exact group-generation mechanism and threshold are already established in `../nonexistence/power-seed-suppliers.md`, lines 40–44, for general exponent L and ℓ>(L+2)²; L=22 gives 529. The earlier note also develops higher-precision lifting and generator-count bounds. The specific K-divisor check is an application to this seed. `../existence/cancellation-E18-thirteen-construction.md` contains the earlier L=12 instance. No novelty claim for the group proof is warranted.
