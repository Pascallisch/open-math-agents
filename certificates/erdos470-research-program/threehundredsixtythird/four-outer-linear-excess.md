# R363 — linear excess and an exact low-window test for four rough blocks

Let \(A\) be an odd deficient two-hole G core with \(T=A-6\ge309\),
\(\sigma(A)=2A-6=M\), and proper-divisor subset sums equal to
\([0,T]\setminus\{2,T-2\}\). The earlier G-core reduction gives
\(105\mid A\). Consider an abundant \(N=AQ\) with exactly four
distinct fresh prime bases \(p<q<r<t\) of \(Q\), all
\(\ge A-2\), at arbitrary positive heights. This is the
remaining outside-base regime of
[R362](../threehundredsixtysecond/two-hole-exact-cap.md).
Write \(E=\sigma(N)-2N\).

**Linear strip.** If \(N\) is weird then \(2A\le E<15A\).
This bounds actual excess, not abundancy ratio and not the
size or heights of the possible number.

**Exact low-window test.** Assume \(2A\le E\le p+M\) and
put \(B=E-A\). If \(N\) is weird then \(t>E\) and
\[
\{p,q,r\}\subseteq\{B-2,B+2,B+4,B+8\}.
\]
At \(E=2A\) the pair \(A-2,A+2\) is additionally forbidden.
Conversely, in this stated regime, actual abundance with
these conditions implies weirdness. No actual such number
is known. The upper strip \(p+M<E<15A\) is not closed.

## Saturation bounds on the four primes

R362 gives \(p\le4A/3-5\). The largest possible saturated
index after the first base is \(2(A-2)/A\). At \(q\), compare
the last three to \(q,q+2,q+4\), and multiply
\(x/(x-1)<\sqrt{x/(x-2)}\). Abundance implies
\((q-2)4(A-1)<6(A-2)^2\), so \(q<3A/2\).

The first two bases are at least \(A-2,A+2\), giving a total
saturated index at most \(2(A^2-4)/(A(A+1))\) at that stage.
If \(r\ge2A\), the remaining squared factor
\((2A/(2A-1))^2\) is too small. Clearing denominators
gives a positive deficit numerator \(13A^2+A\).
Thus \(r<2A\). Similarly saturate the first three at
\(A-2,A+2,A+4\) to obtain
\[
t<\frac{A(A+1)(A+3)}{7A+16}<A^2/6<p^2.
\]
All these comparisons allow arbitrary actual heights.

## A linear seed and collective absorption

The sumset \(Y\) of all divisors of \(A\) is the union of
the proper set and its translate by \(A\). Its nine holes
are
\[
2,\ A-8,\ [A-5,A-1],\ A+2,\ M-2.
\]
Modulo \(p\), residue 2 is represented by \(p+2\in Y\):
\(p\ge A-2\), \(p<4A/3\), and \(p=A\) is impossible.
Since \(M-2>p\), all possibly missing residues lie in an
arc of span ten, from the raw interval \([A-8,A+2]\).

Put \(d=q-p\). Choose \(k=6\) at \(d=2\), \(k=3\) at
\(d=4,6,8,10\), and \(k=1\) for \(d\ge12\).
Then \(12\le kd\le p-11\). The upper bound in the last case
uses \(q<3A/2\) and \(p\ge A-2\).
Consequently one of \(x,x-kq\) modulo \(p\) is represented
in \(Y\), since they cannot both belong to the arc.
The shift \(kq\) is supplied by the reserved coins \(q\),
\(3q\), or \(q,5q\), as appropriate. All are in the
proper \(q\)-row and independent of the full unit row.

Thus every residue has a representative of size
at most \(R=M+kq<11A\). The proper \(p\)-row then
supplies a contiguous interval
\[
[g,(T-3)p],\qquad g=M+3p+kq<15A.
\]
Indeed for a target in this interval, subtract its
representative and divide by \(p\); the quotient lies
in \([3,T-3]\). Its width is at least
\((A-12)(A-2)-11A>A^2/2\), enough to attach every
unreserved proper \(q\)-row coin, each at most \(qA/3\).
The reserved coins have total at most \(16q\), so
the right endpoint after adding the remaining coins
is at least \((T-3)p+(T-16)q\).
This crosses the midpoint of the combined row total
\(M+T(p+q)\), since \((T-6)p+(T-32)q\ge M\).
Reflection gives a seed interval centered in that total.
Let \(W=M+T(p+q)-2g\) be its width; \(W>A^2\).

For each proper \(A\)-row of weight \(b\mid Q\) still to be
added, its hull is \([0,Tb]\) and its maximum subset-sum
spacing is \(2b\). The singleton rows attach since
\(W>2t\). For a composite weight \(b\), the
[collective predecessor inequality](../literature/collective-rows.md#a-simultaneous-predecessor-inequality-including-composite-weights)
applies because every fresh base is less than \(p^2\).
It bounds the sum of earlier row totals below by \(F b\),
where \(F=T(1/p+1/q+1/r+1/t)\). The extra unit coin \(A\)
only helps. Abundance and
\(\prod_i(1-1/p_i)\ge1-\sum_i1/p_i\) show
\(F>3-18/A>5/2\), hence \(W(F-2)>4g\).
If \(2b\le W\) the row attaches directly. Otherwise the
current width is at least \(Fb-2g\ge2b\), proving
attachment in that case too. This covers all heights
and leaves the centered interval
\([g,A+T\sigma(Q)-g]\).

The actual target is \(E=T\sigma(Q)-A(2Q-\sigma(Q))\).
Since \(I(Q)<((A-2)/(A-3))^4<3/2\), it is below the
right endpoint. Thus \(E\ge g\) implies semiperfection.
Also \(E\) is a multiple of six, and the only uncovered
multiple of six in \(Y\) below \(2A\) is \(A-3\).
If \(E=A-3\), reducing its defining equation modulo
\(A-3\) gives \(A-3\mid6Q\). Freshness and the rough
range give \(\gcd(A-3,Q)=1\), an impossibility.
This proves the linear strip.

## Low-window shape and the terminal prime

All of \(p,q,r\) are less than \(2A\le E\). For any
fresh base \(v\le E\), the residual \(E-v\) is an
odd integer in \([0,M]\) because \(E\le p+M\) and
\(v\ge p\). The only odd holes in \(Y\) give exactly
\(v\in B+\{-2,2,4,8\}\). If \(t\le E\), all four
bases must therefore equal those four primes in order.

Write \(A=3a,\ b=4a-B\). Since \(E-2A\) is even,
\(b\) is odd, and \(p=B-2\le4a-5\) gives \(b\ge3\).
Set \(U=I(Q)\), so \(E=6Q[(a-1)U-a]\).
The four small affine bases allow these exact vertex tests:

| Case | Vertex for \(U\) | Conclusion |
|---|---|---|
| \(b=3\) | saturate all bases | \((a-1)U-a<0\) |
| \(b=5\), at most one repeat | saturate the smallest, other bases singleton | \((a-1)U-a<0\) |
| \(b=5\), at least two repeats | square the two largest, other bases singleton | \(E>15A\) |
| \(b\ge7\) | all singleton at \(B=4a-7\) | \(E>15A\) |

For the second row, the relative gain of saturation over
a singleton is \(v^2/(v^2-1)\), decreasing in the base.
For the third row, the gain of a square over a singleton
is \(1+1/(v(v+1))\), again decreasing. For the last row,
the all-singleton abundancy is decreasing in \(B\).
The [integer vertex certificate](four-vertex-check.py)
expands each signed numerator in \(x=a-105\), with
nonnegative coefficients and positive constant term.
In the third row it certifies a vertex numerator above
\(1000A\); in the last row above \(100A\). The actual
\(Q\) exceeds \((2a)^6\) and \((2a)^4\), respectively,
while the vertex denominators are at most \((5a)^6\)
and \((5a)^4\). Therefore even these relaxed inequalities
give \(E>15A\) in both positive cases. This proves \(t>E\).

Finally, when \(p,q,r\) have the stated form, every
outside divisor \(\le E\) is just one of these three
bare primes. Indeed \(p^2>E\) throughout the linear strip;
and a nonunit old odd divisor is at least three, with
\(3(B-2)>E\). The terminal prime exceeds \(E\).
At \(E>2A\), the sum of any two such bare primes exceeds
\(E\), since their two distinct shifts sum to at least
zero. At \(E=2A\), the unique usable pair is \(A-2,A+2\)
and sums exactly to \(E\). The old unit row misses \(E>M\)
and every singleton residual is one of its four odd
holes. This proves the iff in the stated low regime.

The director derived the rough prime bounds, short residue
seed and exact low-strip signs. First Abundance independently
audited the full seed, row attachment and lower-excess argument.
Team Nonexistence supplied separate algebraic checks of the
affine vertices. The literature scout retains credit for
the collective predecessor inequality and row-absorption method.
