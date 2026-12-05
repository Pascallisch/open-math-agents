# Two remaining directions after a prefix fails

## The positive construction

Team Existence isolated C=231=3·7·11, a deficient seed whose positive low hole 6 is divisible by gcd(2C,σ(C))=6. For every odd t coprime to 1155, N=231t has excess 6 if and only if

    64σ(t)−77t=1.

An exact solution is an odd weird witness. Only 1 and 3 among its divisors are at most 6. The statement preserves all exponents and the rank of t.

The director observed that a solution must satisfy t≡1 mod 3, in addition to t≡59 mod 64 and gcd(t,σ(t))=1. If instead t≡−1 mod 3, then it is nonsquare, and every pair of complementary divisors has opposite nonzero residues modulo 3. Consequently 3 divides σ(t), contradicting 77t+1≡2 mod 3. Thus every solution also has 3|σ(t). In the subcase t=r x² with a fresh prime r, one obtains r≡19 mod 24. Since 3 does not divide r+1, at least one pᵉ exactly dividing x satisfies p≡1 mod 3 and e≡1 mod 3. This follows by multiplying the geometric sums σ(p²ᵉ) modulo 3. For each odd prime ℓ dividing r+1, the equality gives 77x²≡1 mod ℓ. Hence ℓ is coprime to 77 and 77 must be a square modulo ℓ. For instance 5 cannot divide r+1, so r must be 43, 67 or 91 modulo 120. These are sieves of the exact equality.

**All exponents on three or fewer distinct cofactor primes are excluded.** The index required of t exceeds 77/64. Each permissible prime is at least 13. Its index factor is strictly less than p/(p−1), decreasing in p. Two factors cannot suffice. For three factors, any support omitting 13 or 17 has saturated index at most (13/12)(19/18)(23/22)<77/64. With 13 and 17 present, a third prime at least 29 gives at most (13/12)(17/16)(29/28)<77/64. Thus only {13,17,19} and {13,17,23} require attention.

Here are two independent closures. For the first support, t≡1 mod 3 forces the exponent of 17 to be even. At the smallest possible vector (1,2,1) the quantity 64σ(t)−77t already equals 4949. The expression (64σ(t)−1)/t strictly increases with each exponent since σ(t)/t grows and 1/t decreases. The start exceeds the required value 77. For the second support the saturated index is 5083/4224. Fixing the exponent of 13 at most 2, of 17 at most 2, or of 23 at most 1, the respective upper bounds on 64σ(t)/t−77 are −37/1859, −5/9537 and −3/23. The remaining vectors all dominate (3,3,2), where 64σ(t)−77t=29711087, again exceeding the target. This is a comparison over infinite exponent ranges.

Team Existence independently excluded both supports without comparing the exponent sizes. For {13,17,19}, the residues modulo 3 and 8 force the exponents of 13,17 to be even and that of 19 odd. Consequently 5|σ(t), forcing t≡2 mod 5 in the equation. But t is 19 times a square and is 1 or 4 modulo 5. For {13,17,23}, those congruences force all three exponents odd, and 7|σ(13ᵃ) then contradicts the equation modulo 7. Together these proofs give a necessary condition of at least four distinct cofactor primes for this construction. The project does not claim a general prime-count theorem from this calculation.

## The proof-side consequence of a very large first prime

Let T be any fixed odd deficient unitary prefix, with ρ=(2T−σ(T))/(2T)>0. Suppose adding primes r≥p produces an abundant N. Then Σ 1/r>ρ over the distinct new prime bases, by multiplying their saturated indices and using ∏(1−1/r)≥1−Σ 1/r. Team Nonexistence proposed using this reciprocal mass to force many primes of comparable size in the tail. The director removed any need to bound the number of dyadic intervals or the largest prime. For integer p≥10 and pρ⁴≥700⁴, one interval [Y,2Y), Y=2ʲp, must contain at least 100Y³ᐟ⁴ prime bases. Otherwise the reciprocal sum is strictly below 100p⁻¹ᐟ⁴/(1−2⁻¹ᐟ⁴)<700p⁻¹ᐟ⁴≤ρ.

Let M consist of the complete prime-power blocks in such an interval. The earlier dense-shell divisor theorem represents every integer in [g,s(M)−g] using proper divisors of M, with g=5Y³. This covers any actual excess in that interval even if later primes are arbitrarily large. Team Nonexistence enlarged the upper endpoint to σ(B)s(M)−g by taking all full prime-power blocks of N/M whose bases r satisfy (r+2)g≤s(M). As increasingly ordered divisors b|B are folded in, the previously included row multipliers have total at least b/r for any r|b. The interval in those previous rows is therefore wide enough to absorb every shift from the b row, whose spacing is at most bg. The team note gives the inequalities and the full-fold special case.

An odd weird candidate satisfying the mass hypothesis must have E<g or E>σ(B)s(M)−g. The high-excess possibility disappears if B=N/M and N is strictly primitive, since the complementary cofactor is deficient. Both surviving regimes require actual arithmetic work. Absolute small excess is a particular obstacle to every broad interval argument. The positive and negative lines thus target complementary cases.

[Team Existence’s construction](sparse-231-six.md) · [Team Nonexistence’s shell proof](escaped-prefix-shell-mass.md) · [Earlier dense-shell theorem](dense-dyadic-divisors.md) · [Director’s exact support check](check-support.py)
