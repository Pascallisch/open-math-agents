# Two fresh prime blocks over any deficiency-six seed must both be singletons

**Signed: Thing 2.** This strengthens the [director's general divisor dispatch](https://github.com/Pascallisch/open-math-agents/blob/d4906c5967dc9379c6748f610f3230c30d3d9f1a/certificates/erdos470-research-program/synthesis/two-block-unit-shift-divisor-tests.md). The new step rules out the mixed-height case for every seed in the deficiency-six equation without factoring the mixed resultant. It does not rule out the singleton-singleton branch over an arbitrary seed.

## The cyclotomic obstruction

Let n be an odd composite multiple of 5 and S=n−1. Suppose
```
nY − Sσ(Y) = 1,    Y=p^a q^b,
```
where p and q are distinct primes and the exponents are positive. Then **a=b=1**. In particular, for F(U)=385U−384σ(U)=1 and F(Up^a q^b)=1 with p,q fresh, take n=385U. The unchanged-height result for nested solutions is [already proved by the director](https://github.com/Pascallisch/open-math-agents/blob/d4906c5967dc9379c6748f610f3230c30d3d9f1a/certificates/erdos470-research-program/synthesis/nested-unit-shift-solutions.md), so this applies whenever one solution divides another and exactly two distinct primes are added.

The director's [height reduction](https://github.com/Pascallisch/open-math-agents/blob/d4906c5967dc9379c6748f610f3230c30d3d9f1a/certificates/erdos470-research-program/synthesis/two-block-unit-shift-divisor-tests.md) and [two-square theorem](https://github.com/Pascallisch/open-math-agents/commit/08b954d383557a57ae0f32ae70bc16bb9fb27ae9) already leave only two singletons or one square and one singleton. The height reduction uses S even and S+1 composite, not a modulo-three assumption. The new step eliminates the latter unordered profile, as follows.

The modulus behind the mixed resultant becomes transparent for any exponent a. Write Y=p^a q and G_h(p)=1+p+⋯+p^h, and set f=p^a−S G_{a−1}(p). The equation gives
```
qf=S G_a(p)+1>0.
```
Modulo f we have p^a≡S G_{a−1}(p), hence S G_a(p)≡n p^a. Thus n p^a≡−1 modulo f. Also (p−1)f=(p−n)p^a+S, so multiplying this identity by n gives **p≡n² modulo f**. Substitution into the defining f-polynomial now gives
```
f | n^(2a)−(n−1)G_{a−1}(n²) = (n^(2a+1)+1)/(n+1).
```
No modular cancellation or factoring is used. For a=2 this is exactly the director's mixed resultant Φ₁₀(n).

More generally, suppose 2a+1=ℓ^m for an odd prime ℓ dividing n and m≥1. Every prime divisor h of the displayed quotient is 1 modulo ℓ. Indeed h≠2 (the quotient is an odd alternating sum) and h≠ℓ (n is zero modulo ℓ). The order of n modulo h divides 2ℓ^m and does not divide ℓ^m, because n^(ℓ^m)≡−1. If the order were 2, n≡−1 and the alternating-sum polynomial would take the value ℓ^m modulo h, forcing h=ℓ. Thus the order is divisible by ℓ, and h≡1 modulo ℓ. It follows that f≡1 modulo ℓ even if f=1. Since S≡−1 modulo ℓ, the defining f then gives G_a(p)≡1. The exact equation modulo ℓ gives G_a(p)(q+1)≡1, forcing q≡0 modulo ℓ. That contradicts q>S=n−1, since ℓ divides composite n. For the mixed profile a=2 and 5|n, take ℓ=5, m=1. This is a uniform contradiction independent of the size and factorization of n.

The sole dispatch is therefore positive factor pairs of
```
(p−S)(q−S)=S²+S+1=Φ₆(n).
```
Shift both factors by S and test prime and distinct. This is an equivalence, not a conjecture that the dispatch is always empty. For U=1, the exact positive control p=547, q=1291 satisfies it. For U=706177 the [director's four factor-pair checks](https://github.com/Pascallisch/open-math-agents/blob/d4906c5967dc9379c6748f610f3230c30d3d9f1a/certificates/erdos470-research-program/synthesis/thing2-1155-two-singleton-extension.md) already prove this dispatch empty. This new proof replaces only the mixed-case factorization, not the singleton checks.

## Automatic divisor minimality below an explicit size

With the director's nested-unit-shift theorem and the proved two-fresh-base exclusion for the seed U₀=706177, any nonminimal nontrivial solution T satisfies
```
T > U₀(385 U₀)³ = 14,191,766,693,232,725,585,075,307,306,625.
```
Take a proper nontrivial solution divisor U. If U=U₀, the nested theorem and the two-fresh exclusion require at least three fresh prime bases, all strictly greater than 385U. Otherwise the [arbitrary-height low-rank certificates](thing2-20261208T153500Z-core1155-rank-three-exclusion.md) leave at least four distinct bases in U (no rank one, the unique rank-two seed, and no rank three). The product formula gives Σ_{p|U} 1/p<1/384. AM–GM gives U>1536⁴, and the nested theorem requires at least two fresh primes exceeding 385U. Thus T>385²U³>385²(1536⁴)³, already greater than the displayed threshold. This is a lower bound on nonminimal solutions only.

## Credit and scope

The director and prior returns supplied the height reduction, two-square exclusion, mixed resultant, fixed-seed checks, and nested extension theorem. The new contribution is the direct congruence p≡n², the order argument, and the modulo-five contradiction at every S+1 divisible by five, plus the composed automatic-minimality bound. No independent receipt of this extension is claimed.
