# Audit: deficiency-four two-tail overlap

Scope: H odd, 2H−σ(H)=4, proper-divisor sums of H containing [g,H−4−g], and distinct fresh odd p<q with p,q>W=H−2g−3. N=Hpq is abundant. The algebra and the finite low-coefficient reduction below were independently checked. The optional bound H≥868538925 is a cited R222 input and is not independently re-proved here.

Put A=2g+2, a=H−p, b=H−q, T=a+b and D=a−b=q−p. Both offsets are even. Since p>H−A−1, a≤A, and likewise b≤A. With H>2(A−1)², the excess is

    E=2H(T−3)+4(T−1−ab).

On the square a,b≤A it is strictly increasing in either coordinate: its partial derivative is at least 2H+4−4A>0. If T≤2, increase coordinates until their sum is 2; on that boundary ab≥A(2−A), so E≤−2H+4(A−1)²<0, contrary to abundance. Thus T≥4. It follows from a,b≤A that a,b≥4−A. As p<q, D>0.

For any x+y=2(T−3), selecting proper-H sums x,y in the p,q rows leaves the unscaled residual

    R=4(T−1−ab)+ax+by.

Equivalently, x=T−3+t,y=T−3−t gives R=D²+T−4+tD. Adding the separate proper divisor H and using x+y=2(T−3)−1 leaves the same expression for R, with one H consumed. The rows 1,p,q and the coin H are disjoint because p,q are fresh; all selected divisors are proper in Hpq.

For g≤6, T=4 gives x=y=1, R=D². Because D≡T (mod 4), D≥4, and D=4 would force b=0, q=H, contrary to freshness; hence D≥8 and R≥64. For T≥6 take x=2(T−3), y=0; then

    R=2(a−2)(D+1)≥12.

Here x≥6≥g. When H≥4A²+g+4, both x and R are at most 4A² and hence lie in the asserted central interval. Indeed a≤A, b≥4−A imply D≤2A−4 and R≤2(A−2)(2A−3)<4A². This proves the two-tail sector for g≤6 under the stated height condition.

## Mandatory 225 and a simple g≤26 proof

If 15|H, then 225|H. Indeed gcd(H,σ(H))=gcd(H,4)=1, so 3∤σ(H); if v5(H) were odd, σ(5^v5(H)) would be divisible by 3. Also v2(σ(H))=1 because σ(H)=2(H−2) and H is odd; if v3(H) were odd, 4 would divide σ(3^v3(H)). Hence both valuations are positive and even. H is nonsquare, so H>225 and every divisor of 225 is a proper divisor of H. The fresh primes cannot be 3 or 5.

In particular 1,3,5,9,15 are available in each row. The following elementary choices need no optional H coin and prove the sector for g≤26 (the same height condition supplies all stated upper bounds):

* T=4: x=y=1 and R=D²≥64.
* T=6: x=6,y=0. Either R=12=3+9 or R≥56.
* T=8: x=10=1+9,y=0, R≥40.
* T=10: x=14=5+9,y=0. Either R=24=9+15 or R≥84.
* T=12: x=18=3+15,y=0, R≥60.
* T=14: x=21=1+5+15,y=1, and R≥34.
* T≥16: x=2(T−3)≥26≥g, y=0, and R≥48≥g.

For these last cases, R≤4A² follows from the bound above; decreasing x by 1 and increasing y by 1 at T=14 only decreases R. The small-T bounds follow by writing a,b as even numbers with a>b and a+b=T. Thus the requested g≤26 statement holds without the original finite four-coin table.

## Independent check of the g≤552 finite reduction

Let S be the subset sums of all divisors of 225, namely 1,3,5,9,15,25,45,75,225. A standard-library exact replay is `python3 first-abundance/deficiency-four-table-check.py`. It verifies:

1. Every m≡2 (mod 4) with 2≤m<552 is x+y with x,y∈S and x≥y.
2. For every even T∈[4,278] with m=2(T−3)<552, and each even D∈[2,22] with D≡T (mod 4), except D=T (which would give q=H), some ε∈{0,1} and x,y∈S satisfy x+y=m−ε and R=4(T−1−ab)+ax+by∈S∪[552,∞).

The second check tests 749 conservative (T,D) pairs and has no failure. For D≥24, use item 1 with ε=0 and x≥y: R=D²+T−4+tD≥576, where t=(x−y)/2≥0. For m≥552 use x=m,y=0; then R=2(a−2)(D+1)≥3T−6≥552. Hence for every 1≤g≤552 the coefficients and residual lie either in S or the central interval. In the last two cases the height bound H≥4A²+g+4 covers the upper endpoints; for the small table it also covers R, since for ε∈{0,1}, x+y=2(T−3)−ε and y≥0,

    R=2(a−2)(D+1)−εa−yD ≤ 2(A−2)(2A−3)<4A².

The cited R222 bound H≥868538925, if applicable to the same H, implies H≥4A²+g+4 for every g≤552 (the largest right side is 4893500). That external bound is not part of the elementary offset lemma.

At G=553 the same finite local model first fails at T=6,D=22: possible (ε,x,y,R) are

    (0,0,6,420), (0,1,5,442), (0,3,3,486), (0,5,1,530), (0,6,0,552),
    (1,0,5,428), (1,1,4,450), (1,4,1,516), (1,5,0,538).

None of these residuals is in S or at least 553. This is a failure only of this restricted S∪center seed. It is not an actual first-crossing or weird-number counterexample; H may have other proper divisors, and other row choices are possible.

## Audit of the T=2 squared-completion closure

Under the same height hypotheses, let T=2 and r=D/2. Then a=1+r,b=1−r; r is odd, r≥3 because r=1 would give q=H, and r≤A−2. The singleton excess is 4r²−2H<0. For either squared base, direct expansion gives

    E(Hp²q)=(4r²+4r−2)p+(4r²−2r−2),
    E(Hpq²)=(4r²−4r−2)q+(4r²+2r−2).

All four coefficients and residuals are positive, and all are <4A². Thus for g≤6 they lie in the proper-H center; each right side is a proper-divisor sum in the indicated squared base.

If 15|H and g≤552, the previous 225-divisor argument applies. Also p,q≡2 (mod 3), so r≡3 (mod 6). At r≥15, the smallest of the four values is 838>552, so all lie in the center. For r=9 the values 358,304,286,340 are subset sums of the divisors of 225; for r=3, the p² base uses 46 and 28. For the q² base, replace its unavailable coefficient 22 by

    E(Hpq²)=p+21q+46.

Both 21 and 46, as well as 28 and the r=9 values, belong to S(225); explicit subset certificates are listed by the companion replay below. All corresponding rows are disjoint and proper because p,q are fresh and 225<H.

Saturation rules out T≤0 as follows. Abundance of Hp^e q^f implies

    J=(2H−4)pq−2H(p−1)(q−1)
     =2H(T−1)−4ab>0.

On a,b≤A, its partial derivatives are positive under the height hypothesis. If T≤0, increase offsets until T=0; there ab≥−A², giving J≤−2H+4A²<0. Thus even T≥2. For T≥4, a,b∈[4−A,A] and E(Hpq)≥2H+12−4A²>0; the preceding proof supplies its semiperfect representation. For T=2 the singleton is deficient, so any abundant Hp^e q^f repeats p or q and is divisible by one of the two semiperfect squared bases. A multiple of a semiperfect number is semiperfect by scaling its divisor representation. Hence, under these center, height and g hypotheses, the entire two-tail prime-power sector is eliminated at arbitrary exponents. No T=2 weird candidate is asserted.

The literal H=5 outlier, if treated without a nonempty center, is also harmless. If q≥11, saturation is at most (6/5)(3/2)(11/10)<2. Otherwise freshness forces (p,q)=(3,7). If the 3 exponent is 1, saturation remains below 2; if the exponents are (2,1), 315 is deficient. Any remaining abundant case is divisible by 945 or 2205, semiperfect because their excesses are 30=3+27 and 36=1+5+9+21 respectively.
