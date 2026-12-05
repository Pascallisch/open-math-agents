# A square control at arbitrary local depth for an old divisor gap

Director, December 5. This is an obstruction to a proposed proof strategy, not an odd-weird witness or a solution.

## Statement

Take `Z=21609=3²·7⁴`, `S=σ(Z)=36413=13·2801`, and target `e₀=5`. The only divisors of Z at most 5 are 1 and 3, so 5 is a genuine old subset-sum hole. Put `L=2·3·5·7·13·2801`. For every integer `m≥1`, every prime floor `R`, and every `ε>0`, there is a nonempty square `B=∏p_i²` with all its distinct prime bases above R such that

* `gcd(B,Z)=1` and `gcd(ZB,σ(ZB))=1`;
* `0 < I(ZB)/2 − 1 < ε`, where `I(U)=σ(U)/U`;
* `E(ZB)≡5 mod L^m`, and `E(ZB)≡4 mod11` so the actual excess is **not** 5;
* deleting any complete tail prime-power block, or deleting a single factor 3 or 7, makes ZB deficient.

The ratios are normalized. The theorem does **not** assert `E(ZB)<P⁻(B)`, that ZB is strictly primitive under single tail-copy deletion, or that the constructed controls are weird or semiperfect. It shows that an old hole, output coprimality, approach to the abundance boundary, and arbitrarily deep exact-target congruences at 2, every old input and output prime, and 5, can all coexist. The genuine low-absolute-excess equation must still be used. The congruence guarding against equality at 11 is intentional, not a local failure at one of the primes being tested.

## Local seed

It suffices to construct for `m≥3`. Write `f(x)=x²+x+1`. Take an odd `k≥3` with `3^k≡(2Z+5)S⁻¹ mod 2^m`. The right side is 3 mod8. The order of 3 modulo `2^m` is `2^{m−2}` for `m≥3`, by `v₂(3^(2^j)−1)=j+2` for `j≥1`, proved by induction by factoring one difference of squares. The subgroup consists exactly of residues 1 or 3 mod8, and an exponent giving 3 mod8 is odd. Increase it by periods if necessary. Set every seed slot to 1 modulo `2^m`; its squared value is then 1 and its sigma factor is 3.

For odd primes use formal classes for k seed slots `x₁,...,x_k`. The desired congruence is `G(x)=S∏f(x_i)−2Z∏x_i²≡5`. The classes can be assigned independently for each prime power.

* At 3 and 5, set all slots except `x₁` to −1. The remaining polynomial at `x₁=−1` is `S−2Z=−6805≡5` modulo both primes. Its derivative at −1 is `4Z−S=50023`, a unit modulo both. Lift uniquely in the class −1 to modulus `3^m`, respectively `5^m`.
* At 7, set `x₃=1`, all other slots except `x₂` to −1, and start `x₂=1`. The polynomial is `3S f(x₂)−2Z x₂²`. At 1 it is 5 mod7 and its derivative is 5 mod7. Lift `x₂` to `7^m` in that class. The f residues at 7 are all 1 or 3.
* At each `r=13,2801`, set all but `x₁` to −1. Modulo r the requirement is `x₁²≡−5/(2Z)`. The squares of 6 and 115 give the respective roots. The derivative `−4Z x₁` is a unit mod r since r divides S and is coprime to `2Z x₁`. Lift the full polynomial, not just the square congruence, to `r^m`.
* At 11 set all slots to −1. The excess is then `S−2Z≡4 mod11`, not 5.

The assigned x classes are all units and are −1 mod3. CRT combines them. Take distinct actual primes in the k classes by Dirichlet, each sufficiently large that `Z∏p_i²` stays deficient, possible because `I(p²)=1+1/p+1/p²` approaches 1 and k is finite. The factor 2801 is prime by trial through 52. Numerical lifting is independently reproducible with the arithmetic replay.

## Abundance without changing the prescribed local data

Append successive prime-square blocks with primes in the class −1 modulo `11 L^m`, all greater than all of the seed primes. Their squared bases and f values are both 1 modulo this modulus. Thus they leave the entire local data unchanged. The reciprocal primes in this single reduced progression have divergent sum ([Williams, Mertens’ Theorem for Arithmetic Progressions, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), or Dirichlet's analytic divergence theorem). Their abundancy factors therefore eventually take the product above 2. Equality to 2 is impossible during the construction since the number is an odd square and has odd sigma. Stop at the first crossing. All primes have been chosen above an arbitrarily high floor; if the last one is p, the normalized overshoot is strictly less than `1/p+1/p²`. Taking that floor high gives the stated ε. The last p is the largest, so deleting any complete tail block loses at least its abundancy factor, and makes the number deficient. The floor can also ensure that the overshoot is smaller than the fixed relative abundance loss from deleting one copy of 3 or 7 from Z.

For output coprimality, no tail prime divides S or Z because the floor is chosen above both. Any prime r dividing `f(p)` either is 3 or obeys `r≡1 mod3`, since for `r≠3` the residue of p has order exactly 3. The choice `p≡−1 mod3` excludes r=3 and excludes every tail prime as an output prime. At 7 all seed and additional f values are 1 or 3 mod7. Finally `gcd(S,Z)=1`. This proves `gcd(ZB,σ(ZB))=1` at unrestricted tail rank. Larger prime floors force unbounded rank along such controls because any fixed number of factors would give a tail index tending to 1, which cannot correct the fixed deficiency of Z.

The exact equation neither follows from local depth plus relative abundance nor has been disproved by this construction. It needs a separate global argument about the small absolute integer excess.

The literature scout independently verified the local derivatives modulo 3,5,7,13,2801 (respectively 1,3,5,6,609), the 2-adic subgroup, progression divergence, the cutoff over full-block deletions, and every listed numerical replay depth. The exact scope excludes any claim about the size of the absolute excess.
