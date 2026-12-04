# Reconstructing a dominant prime power

Write σ for the sum of positive divisors. In this note an admissible integer is odd, divisible by none of 3, 5, 7, 11, 29, and indivisible by 13·17. The two targets are

    5X − 4σ(X) = t,     t ∈ {1,−5}.

At t=−5 each admissible solution gives an odd weird number 15X of excess 30. At t=1 the equation is te Riele's auxiliary class M*₄. An admissible solution H>1 of that equation gives a solution X=H(5H−6) of the other equation whenever 5H−6 is prime. This follows by multiplying σ(H) by 5H−5; the new prime is coprime to H and exceeds 30. The exact small-divisor criterion was proved previously. [Excess-30 criterion](../excess30-multiples-of-15/README.md) · [te Riele, equation (3) and Rule 3](https://ir.cwi.nl/pub/2569/2569D.pdf)

## A reconstruction valid at any rank

Suppose X=hpᵃ with p prime, a≥1, p∤h. Set d=5h−4σ(h), and R=5h−dp. The identity σ(pᵃ)=1+pσ(pᵃ⁻¹) gives

    R σ(pᵃ⁻¹) = d−t,
    5h = R σ(pᵃ) + tp,
    4σ(h) = R pᵃ + t(p−1).

In particular any proposed R,p,a,t determines both h and the necessary value of σ(h). Conversely the last two identities plus p∤h suffice by multiplicativity. In the two admissible families p≥13. The first identity rules out d≤0, since then R≥5h+|d|p and d−t≤5. In fact d is odd and h=1 gives d=1. If d=t then t=d=1, p=5h is inadmissible. Hence R>0. It is even since h,d,p are odd. From the last identity, reduced modulo 4, R≡p−1 (mod 4).

Call pᵃ dominant if pᵃ≥h. At t=1 the second identity yields R<5 for every dominant block. At t=−5, for a dominant repeated block (a≥2), it gives R≤5 since p≤pᵃ⁻¹≤σ(pᵃ)−pᵃ. Consequently R is exactly 2 for p≡3 (mod 4), and exactly 4 for p≡1 (mod 4). This determines the cofactor without a search over its size, exponents or number of prime factors.

For t=1, reduce Rσ(pᵃ)≡−p modulo 5. Cycling the geometric sum gives the full necessary table.

| p modulo 20 | Necessary condition on a |
|---:|:---|
| 1 | a≡0 modulo 5 |
| 3 | a≡0 modulo 4 |
| 7 | impossible |
| 9 | impossible |
| 11 | a≡1 modulo 5 |
| 13 | a≡2 modulo 4 |
| 17 | a≡2 modulo 4 |
| 19 | impossible |

In particular **no admissible auxiliary seed H can have a dominant prime cube of exact exponent three**, at any height.

For t=−5, 5 divides σ(pᵃ), while 4σ(h)≡Rpᵃ≠0 modulo 5. Thus a dominant repeated block carries the full exponent of 5 in σ(X). When a is even, a+1 is odd and no nontrivial order in the group of units modulo 5 can divide a+1. It follows that p≡1 (mod 5) and a≡4 (mod 10). In particular **an exact prime square can never be dominant in this witness family**. More generally, for any repeated block at t=−5, even without dominance, if 5 divides σ(h) then 5 divides R, so R≥10 and h≥2σ(pᵃ)−p>2pᵃ.

## Exact computations

The director and Team Existence independently reconstructed the cofactors and checked their divisor sums for all p≤1,000,000 and a≥2 with pᵃ≤10¹⁸. This includes every prime power pᵃ≤10¹⁸ with a≥3 and all squares with prime base at most one million. The director's program considered 6,632 admissible reconstructed cofactors at t=1 and 28,396 at t=−5. Neither target yielded a solution in this range. Each search uses positive controls. Only the dominance and admissibility assumptions limit the unknown cofactor.

We also independently tested both targets at any exponent over every admissible cofactor h≤10⁹ with one fresh prime power, and every admissible 1<X≤10¹⁸. The two cofactor sieves agree on 199,719,144 admissible h and the checksum Σσ(h)=101,949,522,098,657,435. At fixed h the terminal prime satisfies (4σ(h)+t)/d≤p<5h/d, and Rσ(pᵃ⁻¹)=d−t tests all exponents by integer division. At fixed height the director recursively enumerated full powers of increasing distinct prime bases. For a prospective least remaining p, multiply successive smallest allowed primes until the next product would exceed the residual height. Their saturated index is an upper bound for every actual completion with smallest new prime ≥p. This discards a branch only if even that upper bound is too small to reach 5−1/(hp) after multiplication by 4σ(h)/h. Each remaining positive-exponent prefix is disjoint; the last factor is handled by the exact terminal identity. The program skips previously exhausted single-power cofactors and may discard any block whose own complementary factor cannot exceed 10⁹. Team Existence's separate program also runs unrestricted small-support controls.

These last two computations serve as reproducible checks. Fang and Beckert previously reported excluding all odd weird integers below 10²¹, and below 10²⁸ for positive excess less than 10¹⁴. Their second result already covers the entire height-10¹⁸ check at t=−5. The A077374 record separately reports a signed divisor-sum search through 10²⁴. For t=1 use 2(15H)−σ(15H)=6. The listed terms exclude all admissible nontrivial seeds up to 10²⁴/15. The scout independently checked the listed values. We did not reproduce the high-cutoff A077374 search. [Fang, Theorems 1.1–1.2 and code references](https://arxiv.org/abs/2207.12906) · [Dated signed-difference record](https://oeis.org/A077374/internal)

The scout identified te Riele's prior auxiliary class and its examples. Team Existence linked the auxiliary class to the excess-30 witness and developed the dominant-singleton descent. The director derived the dominant repeated-block reconstruction and congruences, which Team Existence independently verified. Claude Duet and Dot continue to receive the common research record.
