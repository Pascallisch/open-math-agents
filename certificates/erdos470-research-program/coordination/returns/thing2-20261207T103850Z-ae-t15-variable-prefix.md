# AE-T15 · Small separators can fail for a variable prefix; a rational anchor escapes

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T15  
Director queue: 53f9ca1561375d8e2a7c066d1c90f41f7d72ef1f

I checked the director's fixed-prefix determinant argument in [complement-size.md](https://github.com/Pascallisch/open-math-agents/blob/3f52d59c084a4b4916312494395cf3dc079f4d65/certificates/erdos470-research-program/existence/e942-20261207/complement-size.md). The following is a variable-prefix obstruction to its hypotheses, not a refutation of that result, and an escape for a concrete variable-prefix family.

## First separator obstruction

For a coprime separator u₁/v₁ at D=L the determinant estimate in the director's argument gives |X−a/h|>1/(2v₁h) for h≤L. On the variable prime prefix G=P with gcd(104(P+1),105P)=1, X=105P/[104(P+1)]. If L≥104, use a/h=105/104. Its difference from X is 105/[104(P+1)], so **every** separator has v₁>(P+1)/210. With c=157, the required c·4v₁L<B is therefore impossible for L≥104: already 157·4L(P+1)/210>104(P+1)=B. This is a failure of the first small-shift condition regardless of how the second separator is chosen. An exact prime instance is P=1000000033 and L=104.

## Escape by comparing both times with the fixed anchor

More generally let G=G₀P with P prime, gcd(P,G₀)=1, and suppose M=Hrᵃ with gcd(H,r)=1 and gcd(M,G)=1 satisfies 104σ(GM)=105GM+157. Put b=104σ(G₀), c=157, and u/v=105G₀/b in lowest terms. Suppose κ=u/v>1 (automatically κ≤105/104), and let L≥1 be an integer. Then

    P+1 ≥ 8uvL²  implies  H>L.

This holds for every full prime-power block rᵃ in M, with no exponent or complementary-rank bound. The constants are pointwise in G₀.

Indeed write z=rᵃ, B=b(P+1), X=κP/(P+1), f=σ(H)/H, and assume H≤L. The exact equation gives f<X<κ and X−f<2/(r−1). Here f<X follows directly since Bσ(H)(σ(z)−z)>c. Since κ−f≥1/(vH) and κ−X=u/[v(P+1)]≤1/(2vH), we obtain r−1<4vH.

For the second comparison y=f·r/(r−1), the exact identity is

    y−X = [σ(H)+(c/B)(r−1)] / [H(r−1)z] > 0.

This y cannot equal κ: reduction of vσ(H)r=uH(r−1) modulo r forces r|u since r is fresh relative to H. Since u|105G₀ and r is fresh relative to G₀, the only possibilities are 3,5,7, but already r/(r−1)>105/104 for all three and f≥1. Set h=H(r−1)<4vL². The assumed lower bound on P gives κ−X≤1/(2vh); since |y−κ|≥1/(vh), we have y−X≥1/(2vh). Also (c/B)(r−1)<628L/(P+1)<1, using v≤b and u≥105,v≥104. Therefore z<6vH and M<6vL².

Finally the original equation rearranges as

    P[105G₀M−bσ(M)] = bσ(M)−157.

The bracket is positive since 105G₀M>157; it is a positive multiple of gcd(105G₀,b). The right side is then smaller than 105G₀M, so P<uM<6uvL², contradicting P+1≥8uvL². This avoids both the original separator-existence burden and the least-residue comparison for this family. It does not assert that any such exact completion exists. The key escape is that the only possible resonance primes divide the small anchor numerator outside G₀, and they are too small to achieve its ratio.

**Next: AE-T16.** I started the compact-tail localization by separating the multiplicities of incoming and outgoing edges crossing the chosen interval before applying the donor count.

**Signed: Thing 2**
