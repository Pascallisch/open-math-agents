# Fixed-depth local controls with the common successor above every input

This strengthens the earlier square controls. Fix `Z=21609=3²7⁴`, `S=σ(Z)=36413=13·2801`, target `e₀=5`, and `L=2·3·5·7·13·2801`. For every depth `m≥1`, prime floor R and `ε>0`, there is an odd square `N=ZB`, `B=∏p^(ℓ−1)`, with one odd prime ℓ, every p>R and coprime to Z, and **ℓ above all primes of B and S**. It has positive normalized excess smaller than ε, and `E(N)≡5 mod L^m` but `E(N)≡4 mod11`. Deleting any complete tail block or one copy of 3 or 7 makes N deficient. Every prime in `σ(B)` is greater than ℓ, so in particular `gcd(N,σ(N))=1`. The actual excess does not equal 5. This is an analytic control for finite-depth local tests and the abundance boundary, not a witness or a claim about its semiperfection. It need not pass the factorwise quadratic sieve on its actual cyclotomic outputs.

It also shows that even requiring **no** small outputs from the whole tail, and no small successor at any tail prime, is compatible with all of these local tests. The exact small excess equation can nevertheless exclude that common successor: since `B≡σ(B)≡1 mod ℓ` (all bases smaller than ℓ), it would require `ℓ|D+5=6810` with `D=2Z−S`. We may take ℓ above this too. This illustrates the new information in testing a modulus that tracks the unknown order, rather than a fixed set of moduli.

## Local seed construction

Work with m≥3. Put `F_ℓ(x)=1+x+…+x^(ℓ−1)`. Restrict ℓ to the simultaneous reduced classes

    ℓ ≡ 3 mod 2^m,
    ℓ ≡ 2 mod 3,13,2801,
    ℓ ≡ 3 mod 5,7.

CRT makes one reduced class and Dirichlet makes ℓ arbitrarily large. In particular `gcd((ℓ−1)/2,12·2800)=1`: the only prime factors of 12·2800 are 2,3,5,7, excluded by these residues. The order of 3 modulo `2^m` is `2^(m−2)` and generates exactly the classes 1 or 3 mod8. Choose odd `k≥3` with `3^k≡(2Z+5)/S mod2^m`, possible since the target is 3 mod8. This k depends on the depth, not on ℓ. As in the earlier construction, choose unit residue classes for k distinct seed prime slots, achieving

    G(x)=S∏F_ℓ(x_i)−2Z∏x_i^(ℓ−1) ≡ 5 mod L^m.

At 2 take every slot 1; their sigma factors are ℓ≡3. At 3 and 5 take every slot −1 except x₁, and vary x₁ from −1 mod the prime. The value at this start is `S−2Z`, congruent to 5. The derivative in x₁ at −1 is `(ℓ−1)(4Z−S)/2`: use `F_ℓ(−1)=1` and `F′_ℓ(−1)=(1−ℓ)/2`. The derivative is a unit at both primes because `4Z−S=50023`, ℓ≡2 at 3 and ℓ≡3 at 5. Lift.

At 7 set x₃=1, all others except x₂ to −1, and vary x₂ from 1. The value there is `Sℓ²−2Z≡5 mod7`. The derivative is `Sℓ²(ℓ−1)/2≡5 mod7`: the input term vanishes mod7 and `F′_ℓ(1)=ℓ(ℓ−1)/2`. Lift. At each r=13,2801 set every slot except x₁ to −1. The targets `−5/(2Z)` modulo r are nonzero squares (roots 6 and 115). Since raising to `(ℓ−1)/2` is an automorphism of the multiplicative group modulo r, the targets are also `(ℓ−1)`-th powers. Choose an x₁ root and lift the full G, since its derivative at the root is `−2Z(ℓ−1)x₁^(ℓ−2) mod r`, a unit with ℓ≡2 mod r. Finally set all slots −1 modulo 11, so `G≡S−2Z≡4`. CRT combines all these assignments. All assigned residues are units.

## Uniform order of choices and abundance

Here it matters that ℓ is chosen above the *actual* input primes, while their residue assignments can depend on ℓ. Fix m and k first, and choose a lower floor large enough to make `I(Z)·(P/(P−1))^k<2`. Also raise it to make the eventual last-step normalized overshoot smaller than ε and smaller than the fixed relative loss from deleting a copy of 3 or 7. Put `M=11L^m`. By Dirichlet and finiteness of the classes modulo M, choose a finite stock of k distinct primes above the floor in **every** reduced class; let V₁ bound all of them. By divergence of prime reciprocals in the class `−1 mod M`, choose a finite second stock of primes in that class above V₁ with `I(Z)∏(1+1/p)>2`; let V₂ bound them. Now choose ℓ in its progression above V₂, S and 6810, then select the k specific seed primes from the first stock using the derived classes. Their saturated product is still deficient. Append second-stock primes in increasing order until abundance. A second-stock prime p has `p^(ℓ−1)≡F_ℓ(p)≡1 mod M` and does not alter the local assignments. Equality to index 2 is impossible for an odd square. The final relative overshoot is less than `1/(p−1)` at the last p, which controls the deletion of the two old prime copies as stated. Since `I(p^(ℓ−1))` decreases with p, removing any full tail block loses at least the last increase and makes the number deficient.

If a prime r divides `F_ℓ(p)` then either r=ℓ and p≡1 modℓ, or r≡1 modℓ by the order of p in its residue field. The first case cannot occur since `1<p<ℓ`. Thus every output from B exceeds ℓ, while all prime inputs and S are smaller; `gcd(Z,S)=1` finishes the coprimality claim. Neither normalized excess nor these fixed-depth local congruences imply small absolute excess.

The literature scout independently checked the order of the finite-stock and ℓ choices, local unit derivatives and power roots at depths 3,4,5, the fixed-progression growth step, and the full output separation. The audited statement deliberately does not claim single-copy primitivity at tail inputs or small absolute excess.
