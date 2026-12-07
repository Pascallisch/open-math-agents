# A vanishing subsum requires exact agreement of both prime valuations

Let \(N\) be abundant with \(E=\sigma(N)-2N>0\), let \(p,q\) be two distinct odd prime divisors, and put \(u=p^{v_p(N)}, v=q^{v_q(N)}, x=pu, y=qv\). If the director's six-term deletion identity at this pair has any nonempty proper vanishing subsum, then
\[
                 v_p(E)=v_p(N),\qquad v_q(E)=v_q(N).
\]
Consequently a mark with unequal valuations makes a nondegenerate pair with every other odd mark. An odd abundant \(N\nmid E\) of rank at least two has such a mark. Every least odd weird input satisfies \(E<N\). Indeed every proper one-prime deletion is deficient and \(I(N)/I(N/p)=\sigma(p^e)/(p\sigma(p^{e-1}))\le1+1/p\), where \(I(n)=\sigma(n)/n\). The conclusion for a specified pair only requires its two bases to be odd.

## The three cases

Define \(W=\sigma(N)/E\), \(f(t)=1+W/(t-1)\) and \(s(t)=t+f(t)\). Dividing the six terms by \(E(p-1)(q-1)\) gives
\[
           xf(x),\ -f(x),\ -x,\ -yf(y),\ f(y),\ y .
\]
Here \(xf(x)-f(x)-x=W-1=2N/E>0\), and the analogous equality holds at \(y\). A zero subsum uses both leading terms or neither. Taking its complement when needed gives an intersection of \(\{x,f(x),s(x)\}\) with \(\{y,f(y),s(y)\}\). The converse follows by choosing the two equal small subset sums. Since \(x\ne y\), injectivity of \(f\) rules out \(f(x)=f(y)\). Also \(s(x)=s(y)\) reduces to \((x-1)(y-1)=W\), giving \(x=f(y)\). Up to swapping the marks the only possibilities are as follows.

| Collision | Forced \(W\) | \((W-1)\bmod p\) | \((W-1)\bmod q\) |
|---|---|---|---|
| \(x=f(y)\) | \((x-1)(y-1)\) | \(-y\) | \(-x\) |
| \(x=s(y)\) | \((y-1)(x-y-1)\) | \(-y^2\) | \(-x\) |
| \(f(x)=s(y)\) | \(y(x-1)(y-1)/(y-x)\) | \(-y\) | \(-1\) |

The denominator in the last row is a unit at both marked primes. Every table entry in the last two columns is nonzero. Therefore \(W-1=2N/E\) is a unit at both odd primes, which proves the claim. The same proof at a general positive slope \(bN+c\) gives \(v_p(c)=v_p(bN), v_q(c)=v_q(bN)\) at each degenerate pair.

## Orbit audit

The map \(f\) decreases on \((1,\infty)\) and is an involution. The sum \(s(t)\) uniquely determines the unordered orbit \(\{t,f(t)\}\). A different colliding orbit contains this sum or has its sum in the first orbit. The successor orbit of a pair \(a,b\) has maximum \(a+b\) and minimum \(f(a+b)=ab/(a+b-1)<\min(a,b)\). Thus the successor is injective, its maximum strictly increases, and any clique of mutually colliding marks is contained in at most two adjacent orbits. The director's conclusion that four odd marks always give a nondegenerate pair follows. If the earlier orbit already contains two odd marked powers on different prime bases, its successor can contain no third odd marked power. The maximum is even, and any integer minimum divides the product of the two earlier marked powers. If \(W\) is not a positive multiple of four, an orbit cannot contain two odd integer marks, so three odd marks suffice even without the valuation test.

## The one-prime deletion and the height

Write \(d_p=2N/p-\sigma(N/p)\) and \(L_p=E+d_p\). With \(k_p=p\sigma(N/p^e)-2(p-1)N/p^e\), the identity \(\sigma(N)-\sigma(N/p)=p^e\sigma(N/p^e)\) gives \(u k_p=p L_p\). Thus \(L_p>0\) by the one-mark formula. For \(D=(p-1)(q-1)\) the absolute values of the integral six terms are
\[
 p^2u(q-1)L_p,\quad p(q-1)L_p,\quad EDpu,\quad
 q^2v(p-1)L_q,\quad q(p-1)L_q,\quad EDqv.
\]
Their common divisor \(J\) divides \(ED\) from the third and last terms, and divides the signed first triple's sum \(2DN\). Their maximum is at least \(2DN\). Hence their primitive height is at least \(2N/\gcd(2N,E)\ge N/\gcd(N,E)\).

Their product is \((E L_p L_q uv(pq)^2D^2)^2\), and \(d=\gcd(E,L_p,L_q)\mid J\). For a fixed set \(S\), primitive outside-product growth at any nondegenerate pair, by Evertse's original Corollary 1, gives
\[
 \left[\frac{E L_p L_q}{d^3}\right]_{S^c}
 \gg_{S,\epsilon}
 \frac{(N/\gcd(N,E))^{1/2-\epsilon}}{uv(pq)^2D^2}.
\]
The denominator is at most \((uv)^5\). If \((N,E)=1\) and \(N\) is odd, its two smallest full primary powers have product at most \(N^{2/\omega(N)}\), and the valuation test makes their pair nondegenerate. Thus coprime rank at least 21 gives exponent \(1/42-\epsilon\). With four odd marks from the four smallest full primary powers one has \(uv\le N^{2/(\omega(N)-2)}\) for the selected pair. The fixed-set estimate on the primitive six-term vector is uniform even for moving marked primes. Simplifying the outside product by adjoining the marks and their predecessors to \(S\) requires those primes to be fixed. [Evertse's outside-product theorem](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=4)

## Fresh prime powers in the reduced pair of deletion quantities

For a nondegenerate pair let \(G=\gcd(L_p,L_q)\) and \(Z=[L_p L_q/G^2]_{S^c}\). Use the four signed terms
\[
       (xp(q-1)L_p,-p(q-1)L_p,-yq(p-1)L_q,q(p-1)L_q)/G .
\]
No nonempty subsum vanishes because these are four entries of the nondegenerate six-term relation. Their outside parts have product at most \(Z^2 D^2(pq)^3uv\), their maximum is at least \(2DN/G\), and their sum is \(ED(x-y)/G\). At the archimedean place Evertse's Theorem 2 therefore gives
\[
 Z^2D^2(pq)^3uv\frac{ED|x-y|}{G}\gg_{S,\eta}(DN/G)^{1-\eta}.
\]
Use \(D<pq\le uv\le N\), \(G\ge1\), and \(|x-y|\le\max(u,v)^2\). For every \(\epsilon>0\), taking \(\eta\) sufficiently small gives the uniform inequality
\[
             Z\gg_{S,\epsilon}
       \frac{(N/E)^{1/2} N^{-\epsilon}}{(uv)^3\max(u,v)} .
\]
The measured integer is the numerator times the denominator of \(L_p/L_q\) in lowest terms. Thus any contribution from the shift as a separate coordinate and all common factors of the two deletion quantities have been removed. [Evertse, Theorem 2, formula (14)](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5)

If \(r=\omega(N)\ge3\) and the two smallest full primary powers \(u\le v\) form a nondegenerate pair, then \(uv^{r-1}\le N\). Since \(u\le v\) and \(3-7/r\ge0\), one has \(u^3v^4\le(uv^{r-1})^{7/r}\le N^{7/r}\). For coprime \(N,E\) this gives \(Z\gg (N/E)^{1/2}N^{-7/r-\epsilon}\). For any odd abundant integer of rank \(r\ge5\), apply the four-mark result to the four smallest full primary powers. The two largest of these are the two smallest after the first two are omitted, so the analogous estimate is \(Z\gg (N/E)^{1/2}N^{-7/(r-2)-\epsilon}\) at some pair among the four. In particular, at fixed \(E\), coprime rank at least 15 or unrestricted-gcd rank at least 17 gives exponent \(1/30-\epsilon\). With \(r\to\infty\) and \(E\le N^{1-\delta}\) this gives \(Z\ge N^{\delta/2-o(1)}\) for every prescribed \(S\). The implicit constants and the quantitative threshold come from the ineffective theorem.

The director supplied the orbit reformulation, four-mark proof, primitive height comparison and three-quantity deletion inequality. Team Existence checked these arguments, classified the intersections by the displayed formulas, derived the two exact valuation requirements and the four-term reduced-ratio inequality. Three actual abundant inputs, including 70, exercise the deletion identities. Three induced positive-slope identities on 35 exercise the three degeneracies. [Control source](deletion-orbit-valuation-controls.py) · [Six exact controls](deletion-orbit-valuation-controls.out) · [Earlier two-fixed-gap growth proof](moving-single-gap-ratio.md)
