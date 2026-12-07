# Repeated prime divisors of the divisor sum at the actual excess

Let N be odd and weird, let E = σ(N) − 2N > 0, and let q be an odd prime with q² dividing σ(N). Then

    q³ ≤ 12 E⁴ N.

This holds without any leastness, rank, largest-prime or exponent restriction. More generally it holds for every odd abundant N except possibly a number pM with p a prime coprime to a perfect M. At E=2 the sharper unconditional bound is 8q³ < 15N. The director checked all cases in [Nonexistence I's excess-two proof](../../../nonexistence/nonexistence-i-20261207/excess-two-square-output.md), including the distinct-source requirement and the cofactor bound H≥5. For a second distinct consequence, the old single-source estimate (4Q+1)(2Q−5) ≤ 5N holds at E=2 for *every odd divisor Q>1 of any one full prime-power divisor sum*, including its entire odd part. In [the original proof](excess-two.md) the only use of primality was to choose a source block; specifying the block at the outset removes that step. A composite divisor spanning several blocks need not have a single source.

## Proof for any positive excess

The assertion follows at once for q≤2E. Hence suppose q>2E. If an odd integer t divides σ(p^v) for a full prime power p^v of N, then p^(v+1)≡1 modulo t and p^v>((p−1)/p)t≥2t/3. For t dividing σ(N)=2N+E, multiplication of 2N≡−E by p therefore gives 2M+Ep≡0 modulo t, where M=N/p^v.

First suppose q² divides a single block sum. Take t=q². Positivity shows that M≥q²/4 or p≥q²/(2E). The first bound gives N>q⁴/6. The second gives N≥q⁴/(4E²) when v≥2. If v=1, then p≡−1 modulo q², so 2M≡E modulo q². The only possibility below E+q² is 2M=E, since E<q. In that case (p+1)σ(M)=2pM+2M, giving σ(M)=2M. Scaling the proper divisors of M by p represents N, excluding weirdness. Otherwise 2M≥E+q². All single-block alternatives imply the asserted inequality or the stated perfect-cofactor exception.

In the remaining case primality of q supplies two distinct full prime powers x^a and y^b with q dividing each block sum. Relabel so a≤b. With H=N/(x^a y^b) one obtains

    2H + Exy ≡ 0 modulo q,     x^a > 2q/3,     y^b > 2q/3.

If H≥q/4, then N>q³/9. Otherwise xy>q/(2E).

* For a≥3 one has N≥(xy)³>q³/(8E³).
* For a=1, x≡−1 modulo q, so 2H−Ey is divisible by q. It cannot vanish because the odd prime y does not divide H. Since 2H<q/2, this implies Ey≥q. At b≥2 it gives N>(2q/3)(q/E)². At b=1 both bases are −1 modulo q, so the positive integer 2H+E is a multiple of q, contradicting 2H<q/2 and E<q/2.
* For a=b=2, subtraction of the two quadratic congruences gives q dividing (x−y)(x+y+1). Distinctness gives max(x,y)≥(q−1)/2. For q≥5 this is at least 2q/5. The other square exceeds 2q/3. Thus N>8q³/75. For q=3 the bound is immediate as an odd abundant N≥3.
* For a=2 and b≥3, the positive integer B=(2H)²−2HEy+E²y² is divisible by q, because x²+x+1≡0 and 2H≡−Exy. As B≤max(2H,Ey)², this maximum is at least √q. At b≥4, if Ey≥√q then y^b≥q²/E⁴ and N>2q³/(3E⁴). Otherwise 2H≥√q and y^(b−2)≥√(y^b)>√(2q/3). Now N=H(xy)² y^(b−2)>√(2/3)q³/(8E²).
* Finally a=2 and b=3. From q dividing (y+1)(y²+1), either y≡−1 modulo q or y²≡−1 modulo q. In the first case 2H≡Ex, with 2H distinct from Ex by coprimality, so Ex≥q just as in the singleton case. Hence N>(q/E)²(2q/3). In the second case y²≥q−1, and q divides 4H²−2HEy−E² by the congruence for B. If 2H≥Ey then Hy≥E(q−1)/2≥Eq/3. Otherwise this divisible integer is strictly negative with absolute value at most (2E+E²)Hy. Hence Hy≥q/(2E+E²) in this last case. Multiplying either estimate by (xy)²>q²/(4E²) proves 12E⁴N≥q³.

The director extended Nonexistence I's two-source excess-two method to the actual-excess equation. Nonexistence II independently checked the cases and improved the proposed constant from 32 to 12. These statements apply even if q is absent from N. They allow a squarefree odd part of σ(N), and allow repeated factors below the stated bounds. Independent external referee review remains open.

## The whole common odd divisor of two block sums

Let N be any odd abundant number of excess E. If an odd integer Q>1 divides both σ(x^a) and σ(y^b) for distinct full prime-power blocks, then

    Q^(5/2) ≤ 9 E³ N.

The largest common odd divisor is allowed, even when its prime divisors are all small. In particular Q can be the full odd part of the gcd. Nonexistence I derived the excess-two common-divisor theorem and its positive difference of squares. The director derived the actual-excess version below.

For Q≤2E the conclusion is immediate. In the two-source argument above, the divisibilities 2H+Exy≡0 and x^(a+1)≡y^(b+1)≡1 all hold modulo Q, without assuming primality. Each supplying block exceeds 2Q/3. If H≥Q/4, then N>Q³/9. Otherwise xy>Q/(2E). For a,b≥3 this gives N>Q³/(8E³). If a=1, use x≡−1 modulo Q and y not dividing H, as in the prime proof: either b=1 is impossible or N>2Q³/(3E²). Relabel so a≤b.

For a=2 and b≥3, the positive expression (2H)²−2HEy+E²y² is divisible by Q, so max(2H,Ey)≥√Q. Hence Hy≥√Q/max(2,E) and

    N ≥ H(xy)² y > Q^(5/2)/(4E² max(2,E)).

For a=b=2 write z=min(x,y)>√(2Q/3). If 2H≥E(x+y)/2 then H≥Ez/2 and N>2EzQ²/9, which suffices. Otherwise define

    D = E²σ(x²)σ(y²) − (Exy+2H)².

Both terms are divisible by Q². Since σ(x²)>(x+1/2)² and the same holds for y, the assumed inequality gives D>0. On the other side,

    D < E²(xy)² [(1+1/z+1/z²)²−1] ≤ 4E²(xy)²/z ≤ 4E²N/z.

Here z≥3, and the bracket inequality follows by expansion. Now Q²≤D implies N>√(2/3) Q^(5/2)/(4E²), as required. This part only uses the two specified sources, oddness and positive excess.
