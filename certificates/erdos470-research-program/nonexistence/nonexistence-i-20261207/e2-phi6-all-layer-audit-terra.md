# All Φ₆ layers and negative-base nonpowers: audit

7 December 2026. The director supplied the all-layer strengthening and the negative-base Bennett–Levin transfer. This is an independent scope and algebra audit, not a new all-exponent E2 proof. The earlier actual-σ input is recorded in `e2-global-phi6-nonpower-terra.md`; the cited external theorem is Bennett–Levin, [*The Nagell–Ljunggren equation via Runge's method*](https://arxiv.org/pdf/1312.4037), Proposition 1 and exception list (NL), pp. 1–2. Review pending.

In the remaining D=3, E=2 assignment-I-minus branch, n=s+1=2^a3^b h with a≥2, b≥1, gcd(h,6)=1. Put y=2^(2^a h), x_j=y^(3^{j−1}), and F_j=x_j²−x_j+1. Iterating X³+1=(X+1)(X²−X+1) yields

    z=2^n+1=(y+1)∏_{j=1}^b F_j.

Each x_j≡1 mod3, so 3 divides neither x_j+1 nor F_j. Since gcd(x_j+1,F_j)|3 and x_j+1 contains all preceding factors, these factors are pairwise coprime. Consequently every prime valuation in F_j is its exact valuation in z.

For r|F_j, ord_r(x_j)=6. Writing w_j=2^a h3^{j−1}, ord_r(2^{w_j})=6 forces v₂(ord_r 2)=a+1 and v₃(ord_r 2)=j. Thus r≡1 mod24. The actual σ(z²)=2z²−3 identity and the prior modulo-24 signature restrict each exponent u=ν_r(z) to 0,2,9,11 mod12.

Each F_j is neither a square nor a cube by the elementary interval/mod-9 proofs in the preceding note: x_j is 2 to a multiple of 4. Therefore each j has a prime r_j with u≡9 or11 mod12, and a prime P_j with u≡2 or11 mod12. The two may coincide within a layer; the j's cannot reuse a prime, both by coprimality and by their distinct 3-adic order. In particular every layer has an **unconditional ninth input prime-power** r_j^9|z. It is not automatically a ninth-order Wieferich prime: LTE splits u into a base-2 Wieferich valuation and v_r(n). If n is squarefree outside 2,3 then v_r(n)≤1 and this prime is Wieferich of order at least 8; if n is cube-free outside 2,3, the order is at least 7. These are conditional upgrades.

For every odd prime ℓ and w≥2, the quotient

    (2^(wℓ)+1)/(2^w+1)

is not any perfect power. Otherwise take a prime k dividing the power exponent and set X=−2^w. The quotient is (X^ℓ−1)/(X−1), with |X|>1. Outside Bennett–Levin's four listed exceptions, Proposition 1 requires a prime factor of X congruent to 1 mod k; X has only prime factor 2, which is not 1 mod any prime k. The only negative X in the exception list is −19, never −2^w. This uses the cited published theorem. At ℓ=3 it also proves each F_j nonpower and forces at least two distinct prime bases per layer, since all their exponents are ≥2.

The general ℓ≥5 nonpower statement alone does **not** give the same physical divisor-sum conclusions: such a quotient may share a factor with its preceding cyclotomic factor, and its input primes need not all be 1 mod3. Any transfer of the deficiency-three exponent table to those layers needs separate gcd and order hypotheses.

## The remaining assignment-I-minus prime-power exponent

The director observed that the same proposition applies with X=−2 and n=s. For every odd s>1,

    (X^s−1)/(X−1)=(2^s+1)/3.

If this is p^β with β≥2, choose any prime k|β. Proposition 1 would require X=−2 to have a prime divisor 1 mod k, while its only prime divisor is 2; X=−2 is not the negative exception −19. Hence **β=1**, without a prerequisite that s itself be prime. This supersedes the previous conditional extra-Wieferich conclusion that applied only if β≥3. It does not remove the twelve-Wieferich bound arising independently from the Φ₆ input layers.

Once β=1, primeness of p=(2^s+1)/3 gives s prime by elementary factorization: for s=ab with odd a,b>1, both (2^a+1)/3 and (2^s+1)/(2^a+1) are integers greater than 1. This deduction uses Bennett–Levin's published nonpower theorem for β=1; the director's separately supplied elementary prime-exponent argument does not depend on that theorem. In assignment II, β=1 instead follows elementarily from p^β±1=3·2^s. No analogous nonpower assertion has been established here for general mixed-base equations |p^α−2^s r^β|=1.
