# Twin-prime seeds on the excess-18 construction

Team Existence found two choices of r,s for B=3⁶·13·r⁴·s² for which u=(B−15)/6 and v=(B−3)/6 are both prime. The director independently certified all four primes and proved that both choices support the fixed-modulus construction below. The original B in each row is deficient. The second row allows fixing two more small prime blocks at the same time.

| r | s | Lower twin prime u | Extra fixed blocks checked |
|---:|---:|---:|---|
| 1471 | 269886901 | 538683823718161461781305419247437 | None required |
| 2251 | 1914612061 | 148656256142872441360909488654978317 | 11¹² and 37¹² together |

Write S=σ(B), F(t)=1+t+⋯+t¹². Let T be any finite collection of distinct primes t≥11 other than 17, outside the support of B. Set C=B∏ₜt¹². For every specified modulus m, there exists an extension A of C by distinct fresh prime twelfth powers such that σ(A)≡2A−24 modulo m **if and only if** the following two tests pass for each t.

1. The prime t does not divide S and is different from 1 modulo 13.
2. At every prime ℓ dividing F(t), the residue 12/B is a twelfth power in the units modulo ℓ.

When these tests pass, the same A may be chosen with gcd(A,σ(A))=3, with both (A−15)/6 and (A−3)/6 free of prime factors through any prescribed y≥17, and with all additional prime bases greater than y. If C is deficient one can also require its extension's abundancy index to be within any positive ε of two, from either side, with arbitrarily many added bases. The choice of A can vary with the modulus. The complete divisor sum of the 68-digit fixed cofactor in the second row is still less than 2C−24.

## Why exact deficiency matters

On an extension with both exterior values prime, the extended A is coprime to them. Indeed the only possible odd common factors before division by six divide 15 or 3, the exterior forms are units at 3 and A has no factor 5. The two exterior primes are odd twins. Substitution gives (2A−24)(u+1)(v+1)−2Auv=18. At exact deficiency 24 this would therefore make N=Auv abundant of excess 18. Neither 5,7 nor 17 divides N. Two distinct positive odd divisors could sum to 18 only as 1+17, 3+15, 5+13 or 7+11, and four eligible distinct divisors already exceed 18. Thus 18 cannot be the sum of distinct proper divisors and N would be odd weird. The necessary exact deficiency with prime exterior values remains open.

## Local proof

Necessity follows by taking one modulus at a time. A planted t dividing S forces 0≡−24 modulo t. A planted t≡1 modulo 13 gives 13|F(t) and 13|A, whereas 13∤24. A prime ℓ dividing F(t) under these restrictions has ordℓ(t)=13, so ℓ≡1 modulo 13. It must satisfy A≡12 modulo ℓ and A/B is a twelfth power. Such ℓ cannot divide B since no prime base of B is 1 modulo 13.

For sufficiency use the group generated locally by g(x)=(x¹²,F(x)) with both coordinates units. At every prime ℓ>169, this group modulo ℓ is (𝔽ℓ*)¹² × 𝔽ℓ*. Indeed a nontrivial annulling character would evaluate to one on all available x. The character sum of xᵃF(x)ᵇ is at most 12√ℓ for b nonzero by the multiplicative Weil bound, since F has twelve simple nonzero roots and the polynomial cannot be an (ℓ−1)st power. On all admissible x the sum would instead have real part at least ℓ−1−12, which is larger. For b=0 a nontrivial power character on x sums to zero on all units, and deleting at most twelve terms cannot make it identically one on the remainder. This is the earlier character argument with a smaller exponent. [Character sum and lifting proof](../pure-power-completion/local-solubility/universal.md)

At ℓ≥5, two input corrections at each successive ℓ-adic digit give arbitrary corrections of both coordinates whenever the logarithmic slopes xF′(x)/F(x) differ. The first logarithmic derivative is 12 at every unit. The slope at −1 is 6, and 2XF′−12F is a nonzero polynomial of degree 12 at all such ℓ. Excluding zero, the roots of F, and the roots of the slope equation discards at most 25 residues. The small group computation verifies the two slopes at every prime from 5 through 169. It also checks full residual groups except at 7 and 13, where the actual group has respectively 2 and 1 elements. Both seeds attain the required residual equation and both exterior units there. Every residual group solution at ℓ≥5 lifts. At least one of S and 2B is a unit there since gcd(B,S)=3. If ℓ>169 divides B choose X=1 and Y=−24/S modulo ℓ. If ℓ divides S the verified old-output tests allow X=12/B and Y=1, so the terminal values are units. At any other large prime choose a twelfth-power X with BX outside 3,12,15 and use Y=(2BX−24)/S. More than three twelfth-power choices exist.

At 2 and 3 take X=1 and use powers of g(1)=(1,13). The powers of 13 generate the principal units congruent to 1 modulo 4 at 2 and modulo 3 at 3. Here S has valuation one at each of 2 and 3 and S≡2B−24 modulo 72. Consequently Y=(2B−24)/S belongs to both groups. The exterior forms stay odd and prime to 3 since A≡B modulo 12 and 9|A.

On planting blocks, at primes away from ∏tF(t) remove their unit group contribution by its inverse. At ℓ=t the full residual group and both digit corrections are available, since t≥11 and t≠13, which already divides B. All primes dividing the geometric sums are 1 modulo 13 and none divides a planted base. Set X=1 and Y=(2C−24)/σ(C) at t, a unit. At a new output ℓ choose Y=1 and X=(σ(C)+24)/(2C). It reduces to 12/C, a twelfth power. Arbitrary higher corrections work with the whole σ(C), allowing repeated or shared output primes.

Finally choose the identity input x=−1 on every other component when realizing each local generator by CRT and Dirichlet. Include 13 in the modulus. A contributing residue at 13 always differs from 1 there, so all new input primes avoid 1 modulo 13 whereas all new output primes are 1 modulo 13. Choose the inputs past all prime factors of σ(C) to retain gcd exactly 3. Taking sufficiently large representatives initially preserves deficiency if C is deficient. Primes in the identity progression then have a divergent sum of reciprocals, with arbitrarily small individual index increments. This gives the stated two-sided approximation while preserving every fixed local requirement.

Team Existence identified the prime pairs and jointly compatible 11 and 37, and independently enumerated the small residual groups. The director checked the exact factorizations and primality using recursive Lucas certificates, enumerated every small group with a second program and tested 67 prime powers for each seed before deriving the transfer. The checks run with standard Python and assertions enabled. [Replay and tangent tests](twins.py) · [Prime certificates](twincards.json) · [Output](twins.txt) · [Additional finite-power replay](level12.py) · [Output by seed](levels.txt)
