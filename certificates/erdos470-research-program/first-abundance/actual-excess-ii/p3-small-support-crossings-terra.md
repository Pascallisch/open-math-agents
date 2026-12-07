# p=3: physical crossing certificates and the two-block boundary

Independent note, 2026-12-07. The all-height convex/reset method is director's; the simple R=35 certificate was independently identified by the director. The deductions below use no complete core and no restriction on actual excess.

Let N=3^a M be an odd strictly primitive abundant integer, 3∤M. Thus every proper divisor is deficient; in particular N/3 is deficient. For any divisor R|M with δ(R)=3σ(R)−4R>0, multiplicativity in the 3-layer and monotonicity of abundancy give

    3^a < 3σ(R)/δ(R).                              (1)

Indeed N/3 deficient implies I(3^{a−1}R)<2, which rearranges to 3^a δ(R)<3σ(R). Here R need not be unitary, and all prime heights in R may be truncated. Meanwhile abundance of N forces I(M)>4/3, since I(3^a)<3/2.

Exact certificates, with D=τ(M):

* 5·7|M: R=35, σ(R)=48, δ=4; (1) gives 3^a<36, so a≤3<D because D≥4. The director supplied this certificate.
* 25·11|M: R=275, σ(R)=372, δ=16; 3^a<1116/16<81, so a≤3<D because D≥6.
* 25·13|M: R=325, σ(R)=434, δ=2; 3^a<651<729, so a≤5<D because D≥6.
* 7·11·13|M: R=1001, σ(R)=1344, δ=28; 3^a<144<243, so a≤4<D because D≥8.

Consequently a≤τ(M)−1 whenever M has at most two distinct prime factors, with arbitrary positive heights. A single prime has I(M)<5/4. For two primes, the 5,7 case is above. If 5 is absent, I(M)<(7/6)(11/10)=77/60<4/3. If 5 is present and the other prime is at least 17, I(M)<(5/4)(17/16)=85/64<4/3. If the other prime is 11 or 13 and the height of 5 is one, I(M)≤(6/5)(11/10)=33/25<4/3. Otherwise 25·11 or 25·13 applies. Thus any exceptional case has at least three distinct complementary primes.

Sign/parity correction (director, 2026-12-07): δ(R)≡−R (mod 3), so cannot vanish when 3∤R. In fact every positive δ(R) is at least 2. If δ=1 then σ(R) is odd, hence R is a square and R≡1 (mod 3); but δ≡−R (mod 3) would imply R≡2 (mod 3), a contradiction. The number δ need not itself be even: R=5²·7²=1225 has σ(R)=1767 and δ=401. If R undercrosses, δ<0 and (1) cannot be used with a positive denominator. This supersedes the earlier mistaken claim that only δ≥1 holds for square R.

## GCD reset and a moving-height restriction

Suppose R0 is a unitary divisor of M, g=gcd(3σ(R0),4R0), α=3σ(R0)/g, β=4R0/g, n=τ(R0). The director's ordered convex crossing lemma implies a≤τ(M)−1 whenever α+1≤3^n: if α<β, apply the lemma to the remaining *full* prime blocks at the first saturation crossing. The positive physical crossing deficit remains divisible by g, and (1) gives 3^a<α_cross<(α+1)^τ(suffix)≤3^τ(M). If α>β, (1) directly gives 3^a≤α<3^n. Equality α=β is impossible modulo 3. The unitary condition is essential for multiplicativity in this reset; the preceding physical-divisor certificates do not require it.

In particular, fix any unitary H|M coprime to a complementary prime r, put n=τ(H), and let r^b||M. If r<3^n, this reset holds once

    (3^n/r)^b ≥ [3σ(H)r/(r−1)+1]/3^n.

Indeed σ(r^b)<r^(b+1)/(r−1), α≤3σ(H)σ(r^b), and α+1<[3σ(H)r/(r−1)+1]r^b≤3^{n(b+1)}. Thus for fixed H and r<3^τ(H), only an explicitly bounded set of r-heights can occur in an exception, independent of all other prime blocks. This is a structural restriction, not an unrestricted proof of the exceptional case.

## A bounded second prime, arbitrary heights

Independently refining the director's requested b≤6,14 bounds, suppose q^b||M, q∈{5,7}, and r^c||M for a different prime r≤97. The convex reset above excludes a≥τ(M) if b≥5 for q=5, or b≥11 for q=7. The other blocks of M and c are arbitrary.

For the full unitary R0=q^b r^c, put g=gcd(3σ(R0),4R0), α=3σ(R0)/g. Since 5≤r≤97,

    α < [3q/(q−1)] [97/96] q^b 97^c / g.

If c=1 then g≥2, and for odd b also g≥4: both σ(q^b) and r+1 are even. For c≥2 use g≥1. The following exact integer checks yield α<3^((b+1)(c+1)), hence α+1≤3^τ(R0):

    q  b   c  g-lower      left side               right side
    5  5   1     4           441046875                 816293376
    5  6   1     2          2205234375                3673320192
    5  5   2     1         42781546875              148769467776
    7 11   1     4     390698013822627           650717652052224
    7 12   1     2    2734886096758389          2928229434235008
    7 11   2     1   37897707340794819       86454509931071493696

The columns compare 3q^(b+1)97^(c+1) with (q−1)96g·3^((b+1)(c+1)). In the c=1 cases, increasing b by two multiplies the ratio by (q/9)^2<1. In c≥2, each increment of b multiplies the ratio by q/3^(c+1)≤q/27<1; each increment of c multiplies it by 97/3^(b+1)<1. This proves all heights, not just the displayed corners.

A modest rank consequence holds in a putative exception: if 5^b||M with b≥5, every other prime of M exceeds 97, and I(M)>4/3 then forces at least seven such distinct primes, since (5/4)(101/100)^6<4/3. If 7^b||M with b≥11, the same argument forces at least fourteen other primes, since (7/6)(101/100)^13<4/3. These are support restrictions, not a bound on unrestricted rank and not a proof that the remaining cases cannot occur.
