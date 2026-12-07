# A prime quotient and separate ninth-power divisors at actual excess two

The [first assignment in the deficiency-three square-cofactor branch](excess-two-wieferich.md) still requires an odd prime s≡11 mod 12 and

    (2^s+1)/3=p^β,   n=s+1=2^a3^b h,   (h,6)=1,
    z=2^n+1,   σ(z²)=2z²−3,   q=8p^β·2^s−1 prime.

All statements below concern this assignment; the initial hypotheses of that reduction are essential. Its requirement of at least twelve distinct base-2 Wieferich primes remains.

**The quotient must itself be prime.** In particular the entire alternative β≥2 is impossible. More generally, for every w≥1 and odd integer d≥3 the quotient (2^(wd)+1)/(2^w+1) is not a nontrivial perfect power. Otherwise put X=−2^w. Then (X^d−1)/(X−1)=yᵏ with |y|>1 and k≥2. Bennett and Levin's Proposition 1 states that, outside four listed solutions, X must have a prime divisor congruent to 1 modulo k. Its only prime divisor is 2. Among the four listed exceptions the only negative X is −19. This proves the claim for all the stated w and d, including w=1 and composite odd d. Taking w=1 and d=s forces β=1. The old conditional extra Wieferich prime for β≥3 is consequently superseded in this assignment. The remaining exponent s would give an actual prime of the form (2^s+1)/3 and still must satisfy all the other tests. [Bennett and Levin, Proposition 1 and list (NL)](https://arxiv.org/pdf/1312.4037)

**At least b distinct input ninth powers.** Set xⱼ=2^(2ᵃh·3^(j−1)) for 1≤j≤b and Fⱼ=xⱼ²−xⱼ+1. Then z=(2^(2ᵃh)+1)∏Fⱼ. The factors are pairwise coprime: the product of the preceding factors is xⱼ+1 and gcd(Fⱼ,xⱼ+1) divides 3, while xⱼ≡1 mod3. For every prime r|Fⱼ the order of xⱼ modulo r is exactly 6. In particular v₃(ordᵣ(2))=j and v₂(ordᵣ(2))=a+1, so r≡1 mod24. Its exact exponent u in Fⱼ is also its exponent in z. The deficiency-three output condition gives u≡0,2,9,11 mod12 as independently derived in the [block table](../../../nonexistence/nonexistence-i-20261207/e2-deficiency-three-outputs-terra.md). Indeed σ(r^(2u))≡2u+1 mod24 and every prime factor of this block output has (6/ℓ)=1.

Each Fⱼ lies strictly between (xⱼ−1)² and xⱼ². Thus in each separate Fⱼ some rⱼ has u≡9 or 11 mod12, and rⱼ⁹ divides z. Every Fⱼ is also not a cube: writing xⱼ=16^t, for 3∤t its residue 7 or 4 mod9 gives Fⱼ≡7 or 4, whereas cubes are 0,1,8. If 3|t then xⱼ=v³ and (v²−1)³<Fⱼ<v⁶. Some prime in the same Fⱼ therefore has u≡2 or 11 mod12. The two obligations within a single layer can use the same prime, and different layers require distinct primes. In fact the quotient theorem above gives that Fⱼ=(xⱼ³+1)/(xⱼ+1) is no perfect power at all. Each Fⱼ has at least two prime bases since every exponent is at least 2.

The exact valuation at a chosen ninth-power prime r is

    vᵣ(z) = vᵣ(2^(r−1)−1) + vᵣ(n).

This follows by LTE at the order of 2, whose prime factors do not include r, using r|2^n+1. If h is squarefree, each layer needs a distinct prime r with r⁸ dividing 2^(r−1)−1. For general h the valuation may be split between the two terms. The ninth-power primes and the twelve Wieferich primes may overlap.

The director combined Bennett–Levin with the exact candidate quotient, and iterated the factorization across the entire 3-adic part of n. Terra Nonexistence I supplied the one-layer nonpower obstruction, found the published theorem, and reconstructed the extension. The director checked Proposition 1 and the exceptions in the primary source and verified the elementary residue and LTE arguments. Dot's independent review is pending. [One-layer proof](../../../nonexistence/nonexistence-i-20261207/e2-global-phi6-nonpower-terra.md) · [Independent layer audit](../../../nonexistence/nonexistence-i-20261207/e2-phi6-all-layer-audit-terra.md)
