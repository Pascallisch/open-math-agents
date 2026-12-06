# A cross-block reciprocity law at exact deficiency six

Let H=105 K V² with H odd, gcd(KV,105)=1, K squarefree, and σ(H)=2H−6. Thus K is the product of prime bases outside 105 occurring to odd exponent. It can have arbitrarily many factors. Since σ(105)=192 divides σ(H), H≡3 mod32 and hence K≡3 mod8.

## The general output law

For every odd divisor L of σ(H), write L=3^b n, with 3∤n. Then

    Jacobi(L,35K) = Jacobi(3,K)^b.

Indeed σ(H)=6(35 K V²−1). Thus n is coprime to 35KV and `35K V² ≡ 1 mod n`. The Jacobi symbol (35K/n) is 1. Since 35K≡1 mod4, reciprocity makes (n/35K)=1. Restoring 3^b contributes (3/5)^b(3/7)^b=1 and the displayed factor (3/K)^b. This proof works for all odd output divisors, not merely entire prime-power divisor sums. More particularly each prime output ℓ|n has (35K/ℓ)=1. The exact equation is essential, not a congruence at a prespecified list of small moduli.

## Transfer to the even 13-block

Suppose 13^β||H with β positive even. For every divisor d|β+1 put L_d=1+13+⋯+13^(d−1). It divides σ(H). Because d odd and 13≡−1 mod7, L_d≡1 mod7. Since 13≡3 mod5, (L_d/5)=+1 for d≡1 mod4 and −1 for d≡3 mod4. LTE gives v₃(L_d)=v₃(d). Thus, for every such d,

    Jacobi(L_d,K) = (−1)^((d−1)/2) · Jacobi(3,K)^v3(d).       (★)

The right side is governed by the length d and the odd-exponent kernel. No exponent or rank cutoff is used.

**Consequences.**

1. If β≡2 mod6, then d=3 is available and L_3=183=3·61. Applying (★) and canceling the 3-character gives (61/K)=−1, equivalently (K/61)=−1. In particular 61 cannot divide H; if K is a single marked prime p, p must be a quadratic nonresidue modulo 61. The claim holds also when several odd exponent blocks contribute to K.
2. If d≡1 mod lcm_{p|K} ord_p(13), d≡3 mod4 and 3∤d, then (★) is impossible. All p|K are outside {2,3,5,7,13}; consequently 12 is invertible modulo p and L_d≡1 modp by the geometric sum identity. Thus no such d can divide β+1.
3. If K=p is a single marked prime, **p∤β+1**. Indeed p≡3 mod8, p≠3, and Fermat gives p≡1 mod ord_p(13). Apply the preceding result with d=p. This links the base of the odd block to the exponent of a different block. More generally if p|K, p≡3 mod4 and p|β+1, then some other marked prime q|K has (L_p/q)=−1, since (L_p/p)=1 and (★) demands a negative product. If L_p shares a prime with K the core was impossible already.

For the fixed seed height β=2 and a single odd outside base p, the previously known ternary output requirement also gives p≡2 mod3. Hence p must meet p≡3 mod8, p≡2 mod3, and (p/61)=−1 simultaneously. If the odd block has exponent a≡3 mod4, the earlier odd/even half-index tests also apply, without any claim that these conditions are sufficient.

The [exact replay](check-cross-block.py) checks the algebra against a separate symbol implementation, the residue reductions, and the unconditioned CRT counts in the fixed β=2 lane. This result is separate from the prior producer-reported all-height searches. It does not assert that such H exists or exclude all cores of exact deficiency six.

Team Nonexistence independently checked the exact output identity, sign and coprimality, as well as the marked p prohibition and K/61 condition for several odd blocks. The stronger mixed congruence and size consequences are recorded separately in [the weighted-height note](single-odd-weighted-height.md).
