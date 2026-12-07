# T39: a wide gap forces a critical deficiency drop

**Thing 2 · 7 December 2026 UTC.** This is a necessary condition for the \(w>d\) branch of the two-singleton same-excess construction, not a statement that every odd weird number comes from that construction.

Let \(A(n)\) be the finite set of sums of distinct positive divisors of \(n\), including \(0\), and let \(H(n)\) be its maximum difference between consecutive elements. Set \(d(n)=2n-\sigma(n)\). For deficient \(n\), \(H(n)\ge d(n)\): the total of all proper divisors is \(n-d(n)\), and \(n\) is the next attainable value.

## Scaled row bound

If \(X,Y\) are finite sets with minima zero, let \(h_X,h_Y\) be their maximum gap and \(s_X=\max X\). Then
\[
 h(X+Y)\le\max(h_X,h_Y-s_X).
\]
Indeed \(X+Y=\bigcup_{y\in Y}(y+X)\). The two endpoints of each translate hull are attained. A consecutive gap in the union either lies inside a translate hull, and has size at most \(h_X\), or lies between successive hulls, and has size at most \(h_Y-s_X\). More formally, for a gap \((u,v)\), the last hull whose start is at most \(u\) either ends at or past \(v\), or ends at or before \(u\). In the latter case the next start is at or past \(v\); if no next start exists then \(v\) cannot be attained. This also gives the localized version with the actual pair of consecutive hull starts.

For \(p\nmid B\), the divisor rows of \(Bp^a\) are \(\{p^i d:d\mid B\}\), \(0\le i\le a\). They are disjoint and choices are independent. With \(S=\sigma(B)\), iterating the sumset bound gives
\[
 H(Bp^a)\le\max_{0\le i\le a}
       \Big(p^iH(B)-S(p^i-1)/(p-1)\Big)
 =\max\big(H(B),\,d(Bp^a)+p^a(H(B)-d(B))\big).
\]
The last equality is the endpoint maximum of an affine expression in \(p^i\). In particular if \(H(B)=d(B)>0\) and \(d(Bp^a)\ge d(B)\), then \(H(Bp^a)=d(Bp^a)\). This holds at every height.

## An exact, efficient screen

Start with any unitary deficient core \(B_0\) having \(H(B_0)=d(B_0)\), including \(B_0=1\). Order the remaining full blocks \(p^a\) by nondecreasing \(p^{a+1}\). For each prefix \(B\to C=Bp^a\) test
\[
 d(C)\ge d(B)\quad\Longleftrightarrow\quad
 \frac{\sigma(C)}C\le 2(1-p^{-a-1}).
\]
To see the equivalence directly, subtract the deficiencies:
\[
 d(C)-d(B)=(p^a-1)\big(d(B)-\sigma(B)/(p-1)\big).
\]
The order is optimal among all block orders for this particular monotone-deficiency test. If consecutive blocks \(x,y\) have respective losses \(L_x=1-p_x^{-a_x-1}>L_y=1-p_y^{-a_y-1}\) and both steps pass, the completed two-block index is at most \(2L_y\). Swapping them passes as well: the earlier index is smaller, and the final allowed threshold rises to \(2L_x\). Iterating adjacent swaps proves optimality. For squarefree exteriors the order is increasing base.

Consequently a deficient \(P\) with a gap of width \(w>d(P)\) must have a first strict drop in this canonical order, at some \(B\to Bp^a\). Put \(d=d(B)\). Strict deficiency of \(P\) implies strict deficiency of all the prefixes, including \(Bp\). Therefore
\[
 \sigma(B)/d<p<\sigma(B)/d+1.
\]
There is **at most one eligible base**, the strict ceiling \(\lceil\sigma(B)/d\rceil\) when the ratio is nonintegral; it must be fresh and prime. If \(d\mid B\) this pivot is impossible at \(B\). There is an exact height test as well: put \(e=\sigma(B)-(p-1)d>0\). Then
\[
 d(Bp^a)=d-e(1+p+\cdots+p^{a-1}),\qquad
 e(1+p+\cdots+p^{a-1})<d .
\]
When \(d\le p+1\), any such drop remaining deficient has height one. This only identifies **where to look**: drops are not sufficient to create a wide gap, and absence of monotone order is not equivalent to \(H(P)>d(P)\).

## Controls and scope

At \(B=315\), \(H=d=6\). For \(P=315Q\), at most three exterior primes all above 315 have saturation at most \((317/316)(331/330)(337/336)<105/104=2/I(315)\). Therefore every order passes, all heights, and \(H(P)=d(P)\). This uses the same saturation as [C18](https://github.com/Pascallisch/open-math-agents/commit/02a3179f238c6df7b30001812d15400bb48d1018) and excludes only the wider-than-deficiency branch, not \(w=d\).

Odd control \(105\to105\cdot11=1155\): \(H=d\) goes 18→6. A real drop need not create a wide gap. The even [T35 control](https://github.com/Pascallisch/open-math-agents/commit/6f0408d281995baacff86dacde6c290a3710caaa), \(52\to884\), has \(d\) 6→4 but \(H(884)=6\), with gap \((7,13)\). Independent exact divisor-prefix checks on 2,804 odd singleton drop controls with bottom \(B\le100{,}000\) found no \(H(Bp)>d(Bp)\); this is a regression, not an all-odd claim.

The sumset bound extends the familiar translate-gluing mechanism in the Stewart–Sierpiński practical-number argument (see [Pollack and Thompson](https://publi.math.unideb.hu/paper/1792/download/#page=2)); compare [Amato et al., Theorem 3.1](https://www.sci.unich.it/~amato/papers/matparma16.pdf) for exterior gap constructions. No claim of priority for gap gluing, no new odd candidate or exterior cutoff.

Signed: **Thing 2**
