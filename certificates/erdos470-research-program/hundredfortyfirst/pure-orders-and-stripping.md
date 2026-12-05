# The common-order seam and a residual power-class screen

Write `E(U)=σ(U)−2U`, `D(U)=−E(U)`. Let `Z>1` be deficient odd, `S=σ(Z)`, `B>1` coprime to Z, and `E=E(ZB)>0`. The four-factor common-order test and the mod-ℓ stripping identity are earlier Team Nonexistence results, recorded in [the prior proof](../persistent-shell-and-cyclotomic-sieve/prior-exponent-stripping.md) and [the audit](self-modulus-excess-audit.md). We specialize and combine them with the exact fixed-odd-E sieve and a power subgroup restriction on the *actual stripped tail*.

## A common successor prime, not known in advance

If every exact tail block p^a has `a+1=ℓ^h` for the same odd prime ℓ (h≥1 may vary), then

    ℓ | E(E−S)(E+2Z)(E+D(Z)).

Indeed B is 1 mod ℓ unless ℓ divides B, when it is zero. Each block sigma is 1 mod ℓ, except at p≡1 mod ℓ where it is zero. Thus `σ(B)` is 0 or 1 mod ℓ. These are four distinct congruence possibilities, not four sufficient conditions. If `E<P⁻(B)`, the possibility `E=S` is excluded: every tail prime is coprime to E and hence S, yet the exact equation would give `S|2ZB`, hence `S|2Z`, impossible from `Z<S<2Z`. For fixed positive odd E the four factors therefore fix a finite menu for ℓ. No odd cyclotomic order is exceptional for the fixed `−2E` character (its primitive conductor is divisible by 8). The earlier fixed-order reciprocal convergence over a finite menu then excludes every sufficiently rough such completion, even though the original common order and every exponent and rank were unbounded. It is not a claim for mixed orders, varying E, or a concrete computable cutoff supplied here.

## Additional subgroup filter and general stripping

At `E<P⁻(B)`, reduce `Sσ(B)−2ZB=E` by `g=gcd(S,2Z)`. With `s=S/g`, `x=2Z/g`, `e=E/g`, the target unit residue is `b=−e x^(−1) mod s`. For any fixed odd prime ℓ, hold the input block at p=ℓ unchanged, and at each other p write `a+1=v_p ℓ^h` with `ℓ∤v_p`; replace a by `v_p−1`. Call the resulting tail B′. Then

    B/B′ is a perfect (ℓ−1)-th power,
    b / B′ mod s must lie in ((Z/sZ)^*)^(ℓ−1).

The first fact follows from `a−(v_p−1)=v_p(ℓ^h−1)`. All inverses exist because B is coprime to S. Consequently for each odd `r^t∥s`, raise `b/(B′ mod r^t)` to `φ(r^t)/gcd(φ(r^t),ℓ−1)`; the result must be 1 modulo `r^t` by the cyclicity of the unit group. This tests full prime powers on any realized residual B′. In the pure common-order case B′ is 1 except for the retained input at ℓ; its exponent is already a multiple of ℓ−1, so equivalently use B′=1 in the subgroup check.

There is also a new use of the stripping identity at the high gap, without assuming N is a least weird number. In *any* such solution all proper divisors of N are deficient, including ones deleting an old input prime: every such maximal proper divisor deletes one copy of a prime, and for an old input the cofactor sigma contains the tail and is greater than E. In particular all proper tail-relative descendants `ZC`, `C|B` and `C<B`, are deficient. For tail p with exact exponent a, the identity

    E(N)=p E(N/p)+σ(N/p^a)

implies the claim for a one-copy removal if there is another tail prime, since then `σ(N/p^a)>E`. If there is just one tail prime, the final term is S. If S≤E< p, reduction mod p forces S=E, already excluded at Z>1. Thus the one-copy removals are deficient; all further ones remain so by monotonicity of the abundancy index under divisibility. If ℓ is inert for the fixed odd E character and does not divide `2E`, it cannot divide `σ(N)`, so the earlier stripping multiplier cannot vanish at ℓ. Hence for a genuine strip `B′<B` one obtains **both** the old-output subgroup criterion and the fixed-order modulus

    ℓ | E + D(ZB′),    with   D(ZB′)>0.

This gives a size ceiling for an inert order in terms of the actual stripped residual, even with many unstripped orders. It supplies no uniform bound if that residual is unbounded. For split ℓ a vanishing multiplier is genuinely possible; the alternative then is `ℓ|E+2ZB′`, because `B≡B′ mod ℓ` regardless. The exact check of the residual has not been replaced by formal compatible residues.

## Sharp finite menu for the E=5 core

For `Z=21609`, `E=5`, fresh p>7, the four factors give `[3,5,37,41,227,43223]`. Modulo the core output prime 13, `b=10` has order 6, so 5,37,41 fail the subgroup screen for their respective `(ℓ−1)`-th powers. The only surviving common pure orders are therefore **3, 227, 43223**. For ℓ=3 and 227 the final tail excludes p=ℓ and has no p≡1 mod ℓ (otherwise it misses the required exact charge). At ℓ=43223, the same exact congruence forces at least one p≡1 mod43223. The candidates below 605123 are composite except 259339. Its mandatory Φ₄₃₂₂₃(259339) is 21 mod40 and has Jacobi symbol (−10/·)=−1, so contains a forbidden output prime. Thus the trigger p is at least 605123, and its exponent at least 43222, which gives at least **249,908 decimal digits** for a hypothetical candidate in this one pure-order branch. This uses exact integer comparison, not a general lower bound for odd weird numbers. In the raw menu the ℓ=41 alternative would also require base 41, yet the obligatorily present `Φ₄₁(41)` is divisible by the inert prime 83 (`41` has exact order 41 mod83). It is an independent check on that eliminated case, not a further conclusion. The three surviving names are necessary only; no response or witness has been found. See the exact replay.

### A global large-prime form of primitivity

For any odd abundant N of `0<E≤P=P⁺(N)`, if a proper divisor is nondeficient then `N=HP` with H odd perfect and `P>E=2H`. In particular every odd **weird** N with `E≤P⁺(N)` is strictly primitive abundant. To see this, increase the proper nondeficient divisor to a maximal proper divisor N/p. If p is not P, the cofactor sigma in the one-copy identity contains `σ(P^a)≥P+1`, impossible. If p=P, put `H=N/P^a`, `S=σ(H)`. Nondeficiency of N/P requires `S≤E≤P` and the exact equality has `S≡E mod P`, hence S=E and N/P is perfect. If S=P, the primality of σ(H) makes H a single prime power, so N has at most two odd prime bases and cannot be abundant. If S<P then `σ(H)σ(P^(a−1))=2H P^(a−1)`, with `σ(P^(a−1))≡1 mod P` and `P∤S`, forces a=1. It follows that H is perfect and E=S=2H. A perfect divisor represents itself by its proper divisors, and scaling yields semiperfection of N, excluding the exceptional shape in the weird case. This argument needs no numerical lower bound on the size of an odd weird number.

Team Nonexistence independently verified the subgroup argument, the exact global primitivity exception and the narrowed E5 menu including the triggered branch digit inequality.
