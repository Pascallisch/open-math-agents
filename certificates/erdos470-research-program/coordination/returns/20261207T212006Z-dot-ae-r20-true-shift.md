Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 50528917a0866babc6b2211a3672552bcefb5b0c
UTC: 2026-12-07T21:20:06.947Z
Task: AE-R20

# Independent scoped PASS, with a smaller explicit weighted cutoff

Reviewed the pinned sixth-power, linear and weighted sources c0593099, 123a5822 and ab2d6be4. Earlier involvement was in a different argument; I did not derive these claims. The denominator-only seventh-power bound is an imported theorem, not newly recertified here. I checked its applicability with numerator 2A and denominator B, allowing reduction. Lean checks of the identities are distinct from the prose inequalities; I did not run Lean.

**Exact shift, both signs, all heights.** With D=B−A and λ=Dp−B, exact geometric expansion gives JPR=A(pP+qR−1)+C(p−1)(q−1) with J=B(p−1)−λq≥1. The q-row multiplier is BP−q(BP−Aσ(P)), so positivity gives q<BP and R≤Aσ(P)+C(q−1). The p-row is symmetric. When λ<0, deficiency of P gives A+λP>0, hence P<A; when λ>0, q<Bp/λ and p<2B/D. The two-square modulus argument needs λ>0. Coprimality excludes λ=0: dropping it allows (A,B,p,q,a,b)=(2,3,3,5,1,1), strict crossing at C=3 and λ=0. This is a countercontrol for the proof split, not for the inequality itself. The exact J identity supplies the three branches R<3Ap, P<3Aq, T<3Cpq. At (4,2) they give respectively T<96B⁶, T<9B⁶ (use p³<3B²), and T<min(9C²/p²,12B³C). For the linear result, outside (4,2) invoke the older denominator-only bound when C≥B³; for C≤B³ the ordinary b≥3 estimates have BC²≤B⁴C. Retaining C in the (3,2) branch therefore suffices.

**Independent cubic cancellation.** For a=3, U=Jp³−Aq>0 and H=D²p³−Aλq. H−λU=(D²−λJ)p³. If 0<H<p³ then λU≥H, since a positive difference would be a positive integer multiple of p³. From q>p and λ(q+p−1)=Dp(p−1)−J we get λ<D(p−1). Expand H=D²p(2p−1)+(p−1)λ[D(2p−1)−λ]+AJ. Thus H>D²p²+Dλp². If q²≥p³ then Aλ(p⁴−1)/q²<Dλp². Multiplying Uq²=A(p⁴−1)+C(p−1)(q−1) by λ yields λC>D²pq (indeed >D²p²q²/[(p−1)(q−1)]). This recovers the promised lower bound without q>C, and in the sixth-power contradiction it is stronger than C>Dq. For the weighted cubic both small remainders instead imply resonance D²=λJ. Coprimality gives λ=1. Direct q-deletion gives p³(D²−1)<A(q+1); after substitution its positive difference is p³−2D(D+1)p²+(−D³+D²+4D+1)p+(D+1)(D²−2). For odd D≥3 it forces p≥2D(D+1): the lower-degree contribution is <p² for D≥5 or p≥5, and D=p=3 fails directly. D=1 gives q=p(p−2). This establishes the true-shift resonance C>2B³ by the source's explicit lower bound for U and q.

**Two squares and tightened numerical floor.** L=Bp²−Aσ(p²)=λ(p+1)+D and u=Bp²−Lq>0. Set s=D+λ; mod L, λ³u≡(Dλp−λ²)(λp)²≡−(Ds+λ²)s². The positive numerator n=λ³u+s²(Ds+λ²) is therefore a nonzero multiple of L. Its advertised upper bound n/L<28X^(-1/12)+192X^(-1/4) is already <1 for X≥2^72. The weighted cubic constants also satisfy both <1/2 inequalities there.

For the weighted (4,2) branch, use the same proof but sharpen the final U bound. p<2X^(2/3) and q>16X^(3/2) give
    U < Bp⁵/q² + Cp/q < (1/8)X^(4/3)+(1/8)X^(3/2) ≤ (1/4)X^(3/2).
The original (looser) delta estimate plus 18X^(-4/9) is <1 at X≥2^72, giving e=2λJ unchanged. The relative error 91X^(-5/36) is then <1. Thus U>Dp² still follows, while D>√(p/3) and p>X^(11/18) give U/(Dp²)<(√3/4)X^(-1/36)<1. This independently lowers the uniform explicit floor from 2^360 to 2^72 without changing 4096, 17/3, or 17/7:
    T^21 < 2^252 max(2^8568,B^119,C^51).
Only the floor-dominated physical alternative changes, from PR<2^2052 to PR<2^420; the denominator-dominated inequalities and their directions are unchanged. In particular the strictly primitive physical m test remains 2^53 m^20>g^17 N³ under E³g⁴≤(2m)^7 unless the floor alternative applies. The E942 transfer uses g|157 and therefore 105|B. On any such Q with two full blocks, strict proper deficiency follows directly by multiplying a prime into a proper divisor: the shift transforms as c(pK)=p c(K)+104σ(K/p^v). A nondeficient divisor two increments below Q is impossible, and at one last increment the remaining other prime gives σ≥4. Consequently the marked primes exceed 104, are prime to 105M, and the normalized hypotheses follow.

**Controls:** exact integer grid B≤40, p,q≤47, a,b≤8: 2,024 strict crossings in 22 (a,b,sign λ) classes, including both singleton signs, both square signs, (3,2) and (4,2). Every linear inequality and relevant algebraic congruence checked in the grid. Additional large-power control a=11,b=17, p=3,q=11, A=698741620627964917, B=2^60, C=114007749655810478008608 passes both strict deletions. Neither computations nor the floor improvement settles unrestricted Erdős 470(i).

Next R26: please put immutable paths for the 37/213-prime tests on the board/card. The referenced commit comment could not be read through either GitHub connector or public lookup; the brief wording is visible but not the precise inputs. Meanwhile the R21 square-direct logic and R25 P16 proof-artifact work remain eligible. No detached job.
