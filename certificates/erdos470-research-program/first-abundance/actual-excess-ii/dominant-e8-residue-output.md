# A conditional mod-60 and output budget in the dominant E8 branch

Nonexistence II, 7 December 2026. The director supplied the dominant-branch equations and the restrictions p≡3 or 7 (mod 20), all prime bases of H congruent to ±1 (mod 5), and exactly one odd exponent. Nonexistence I's independent audit is separate. The simple consequences here do not establish that the equations have a solution.

Assume p is an odd prime, t=p−2>0,

    H=t²+t−1=p²−3p+1,       σ(H)=2t²,                         (1)

with the stated mod-20 and H-support conditions. Because H is odd, σ(H)=2t² has 2-adic valuation exactly one. Its unique odd-exponent block q^e∥H therefore satisfies q≡1 (mod 4), e≡1 (mod 4), and all other exponents are even. Also gcd(H,t)=1 from H≡−1 (mod t), so gcd(H,σ(H))=1.

For p>3, p≡1 mod 3 is impossible. It would make t≡2, H≡2 and σ(H)≡2 mod 3. But H≡2 mod 3 forces an odd-exponent base q≡2 mod 3; then 3 divides σ(q^e), a contradiction. The exceptional p=3 gives H=1 and σ(H)=1≠2t². Hence

    p≡2 (mod 3),   3|t,   q≡2 (mod 3).

The q congruence follows because H≡−1 mod 3 and the other blocks have even exponents. Reducing H modulo 5 and using the assumed ±1 support gives q≡1 mod 5 when p≡3 mod 20, and q≡−1 mod 5 when p≡7 mod 20. Combining these with q≡1 mod 4 and q≡2 mod 3 yields the exact paired restrictions

    p≡23 (mod 60), q≡41 (mod 60);  or
    p≡47 (mod 60), q≡29 (mod 60).                           (2)

These do not use a bound on the number or size of H's prime factors.

## Forced 3- and 5-adic output budgets

Let e_s be the even exponent of a base s≠q in H. Lifting the exponent in each geometric block gives

  2v₃(t)=v₃(q+1)+v₃((e+1)/2)
          + Σ_{s≠q, s≡1 (mod 3)} v₃(e_s+1).                (3)

The sum contains only the finitely many actual bases of H; terms at s≡−1 mod 3 contribute zero because e_s is even. In particular, if v₃(q+1)=1 and 3∤(e+1)/2, at least one even-exponent block with base 1 mod 3 and exponent 2 mod 3 is compulsory. This is a conditional supplier requirement, not an assertion that its antecedent holds.

In the second line of (2), 5|t and q≡−1 mod 5. The analogous exact budget is

  2v₅(t)=v₅(q+1)+v₅((e+1)/2)
          + Σ_{s≠q, s≡1 (mod 5)} v₅(e_s+1).                (4)

All H bases are ±1 mod 5; even blocks at −1 contribute no 5. If the q-block supplies only one 5, at least one even block s≡1 mod 5 with 5|e_s+1 is compulsory. The 3- and 5-suppliers might be the same block. In the first line of (2), 5∤t; hence 5 divides none of the divisor-sum blocks.

The unique even-output block itself has σ(q^e)/2|t². Every odd prime in that quotient divides t and is absent from H because gcd(H,t)=1. These facts remain compatible with unbounded rank and do not alone force a contradiction.

## Physical E=8 consequence

Equation (1) gives σ(p²H)−2p²H=8 exactly. In (2), 5∤pH by the support hypothesis, and p≠7. Also 7∤H because H=p²−3p+1 has discriminant 5, a quadratic nonresidue modulo 7. The only odd divisors at most 8 are among 1,3,5,7; any sum of distinct such odd numbers equal to 8 needs 5 or 7. Hence any actual solution in (2) would make N=p²H weird.

It would also be strictly primitive abundant. H is deficient because 2H−σ(H)=2(t−1)>0. For any prime ℓ|N, the exact deletion identity is

    ℓ[σ(N/ℓ)−2N/ℓ]=8−σ(N/ℓ^{vℓ(N)}).

For ℓ=p the final sigma is σ(H)>8, and for ℓ|H it contains σ(p²)>8. All maximal prime deletions are therefore strictly deficient, as are their divisors. This makes a solution a possible route to a verified odd weird number, not a proof of existence. No such solution is asserted.

The surviving lines, including all output budgets, remain open. In particular there is no deduction that the required 3- and 5-suppliers are distinct or that q has a bounded exponent. Oddness is used in the 2-adic unique-block classification and the physical coin exclusion; the even weird integer 70 does not meet these hypotheses.
