# R367 — uniform cubic and quadratic bounds on the surviving four-block offset

Keep the hypotheses and surviving affine menu of
[R366](../threehundredsixtysixth/two-row-short-translates.md).
The core \(A\) is a large odd deficiency-six two-hole G core,
\(E=2A+k\), \(180\le k<(\sqrt{37}-5)A/6\),
and three exterior bases are \(x+c_i\) with \(x=A+k\) and
\(c_1<c_2<c_3\) selected from \(\{-2,2,4,8\}\).
The terminal prime \(t\) exceeds \(E\).
At any positive exponents, a weird completion must satisfy
\[
                   A+k < 201 k^3 .
\]
For \(k\ge21600\) there is a sharper bound
\[
                   A+k<1201 k^2 .
\]
In particular, for \(A\ge2,025,616,896,000,000\) a possible
offset must satisfy \(k>\sqrt{A/1201}\). Both bounds hold at
all heights. The proportional-offset region is not excluded.

## Expansion in the common affine center

Let \(W=\prod_i (x+c_i)^{e_i}\), \(P=AW\),
\(D=P-(A-3)\sigma(W)\), \(H=E/2=x-k/2\), and \(T_0=P/D\).
The three-prime prefix is saturated deficient by R363.
Write \(z=1/x\) and
\[
 J(z)=\prod_i\sum_{l=0}^{e_i}
                \left(\frac{z}{1+c_i z}\right)^l
       =\sum_{j\ge0}a_j z^j .
\]
Here \(a_0=1,\ a_1=3\).
Set
\[
 B_j=(k+3)a_{j+1}-a_{j+2},\qquad
 (\lambda,\mu,\nu,\xi)=(B_0,B_1,B_2,B_3),\qquad
 F(z)=\sum_{j\ge0}B_j z^j .
\]
Direct cancellation of the constant term gives
\(A-(A-3)J(z)=z F(z)\) and \(T_0=x(x-k)/F(z)\).

Write the inverse as \(1/F(z)=\lambda^{-1}\sum_{j\ge0}b_jz^j\).
The first coefficients are
\[
 b_0=1,\quad b_1=-\mu/\lambda,\quad
 b_2=(\mu^2-\lambda\nu)/\lambda^2,\quad
 b_3=(-\mu^3+2\lambda\mu\nu-\lambda^2\xi)/\lambda^3 .
\]
Consequently
\[
 G(x)=\frac{x^2+(b_1-k)x+b_2-kb_1}{\lambda},
 \qquad T_0-G(x)=\frac{R}{\lambda^4 x}+\mathcal R,
\]
where
\[
 R=-\mu^3+2\lambda\mu\nu-\lambda^2\xi
       -k\lambda(\mu^2-\lambda\nu).
\]
At integer \(x,k\), \(G(x)\in\lambda^{-3}\mathbb Z\).
Only \(a_0,\ldots,a_5\) enter \(R\), so each prefix height
can be represented by \(1,2,3,4,\ge5\), with no remainder
assumption on the higher heights.

The [exact certificate](uniform-gap-coefficients.py) gives
\[
 -11\le a_2\le2,\quad |a_3|\le72,\quad |a_4|\le402,\quad |a_5|\le3308,
 \qquad
 \frac34<\frac{R}{\lambda^4}<\frac{200 k^3}{\lambda^3}.
\]
For the latter it verifies that every coefficient (in \(k-180\))
of \(4R-3\lambda^4\) and \(200\lambda k^3-R\) is positive.
There are four menus and 125 height masks per menu.
The coefficient formula for one factor is
\(\sum_{l=1}^{\min(e,j)}(-c)^{j-l}\binom{j-1}{l-1}\)
at degree \(j>0\), from the binomial expansion of \((1+c z)^{-l}\).

## A uniform tail estimate, including unbounded heights

At radius \(1/16\), the absolute coefficient mass of
\(z/(1+c z)\) is at most \(1/8\) since \(|c|\le8\).
Multiplying the three geometric majorants gives total mass
at most \((8/7)^3<2\). Hence \(|a_j|\le 2\,16^j\).
The explicit low coefficients give \(3k\le\lambda\le3k+20\)
and \((|\mu|,|\nu|,|\xi|)/\lambda\le(4,26,143)\).
For all \(j\ge1\), the coarse bound
\(|B_j|/\lambda\le16^{j+1}\) holds as \(2(k+19)\le3k\).

At radius \(1/48\) the absolute coefficient mass of \(F/\lambda-1\)
is therefore at most
\[
 \frac4{48}+\frac{26}{48^2}+\frac{143}{48^3}+\frac8{27}<\frac12.
\]
Use the geometric expansion of the inverse, now with absolute
coefficient mass at most 2. Thus \(|b_j|\le2\,48^j\).
The tail \(\mathcal R\) consists of the terms from \(j\ge4\)
in \(x^2\sum_j b_j x^{-j}/\lambda\) and \(j\ge3\)
in \(-kx\sum_j b_j x^{-j}/\lambda\).
For \(x\ge96\) this gives
\[
 |\mathcal R|
 \le \frac{4\cdot48^4+4k\cdot48^3}{\lambda x^2}
 < \frac{200000}{x^2}.
\]
The estimate is uniform over all actual heights. No interchange
with an infinite exponent or substitution of a limiting number
is used.

## Exact terminal recovery inside the uniform gap

Suppose \(x\ge201 k^3\). Then \(\lambda^3<31k^3\), and
\(200000/x<1/31\). Combining the coefficient and tail bounds gives
\[
       \frac{1}{4x}<T_0-G(x)
             <\frac{201k^3}{\lambda^3 x}
             \le\frac1{\lambda^3}.
\]
The second inequality uses \(200000\,\lambda^3/x<k^3\).
Since \(G(x)\in\lambda^{-3}\mathbb Z\), the open interval
\((G(x),G(x)+1/\lambda^3)\) contains no integer.

It remains to ensure the appropriate terminal **integer** is
still in this gap. The same absolute mass estimate yields
\(\lambda/2<F(1/x)<3\lambda/2\). Also \(A>x/2\),
\(W>x^3/8\), and \(H<x\), so \(H/P<16/x^3\).
For \(f=1\), [R364](../threehundredsixtyfourth/first-excess-recovery.md)
gives \(t+1=(1-H/P)T_0\). Its decrease from \(T_0\) is at
most \(32/(\lambda x)<1/(4x)\). For \(f\ge2\), the same
source gives \(T_0-1/T_0-H/P<t<T_0\), and
\[
 1/T_0+H/P<3\lambda/x^2+16/x^3<1/(4x).
\]
Here \(\lambda\le4k,\ x\ge201k^3,\ k\ge180\).
In both cases the terminal integer is strictly in the
integer-free gap, a contradiction.

## A larger right gap from a fixed congruence

Put \(U=3a_3-a_2^2\). The same exact mask certificate gives
\(26\le U\le180\). The identities
\[
 3\mu=a_2\lambda-U,\qquad
 \lambda^3 G(x)
   =\lambda^2(x^2-kx)-\lambda\mu(x-k)+\mu^2-\lambda\nu
   \equiv \mu^2 \pmod\lambda
\]
give a stronger one-sided obstruction. For any integer \(m>G(x)\)
set \(s=\lambda^3(m-G(x))\), a positive integer. Then
\(9s+U^2\equiv0\pmod\lambda\), so this positive number is
at least \(\lambda\). For \(k\ge21600\) we have
\(\lambda\ge3k\ge2U^2\), and consequently
\[
             s\ge(\lambda-U^2)/9\ \ge k/6.
\]
Thus \((G(x),G(x)+k/(6\lambda^3))\) contains no integer.
If \(x\ge1201k^2\), the same error bound gives
\[
 \lambda^3(T_0-G(x))
  <\frac{200k^3}{x}+\frac{200000\lambda^3}{x^2}
  <\frac{(200+1/6)k^3}{x}\le k/6.
\]
Indeed \(200000\lambda^3/(k^3 x)<1/6\) since
\(\lambda^3<31k^3\) and \(x\ge1201(21600)^2\). The lower margin
\(T_0-G(x)>1/(4x)\) and the two terminal decrease bounds
remain valid, since \(x\ge1201k^2\), \(k\ge21600\).
Both terminal integer possibilities again fall in the open
right gap. This proves the quadratic bound.
If \(A\ge201(21600)^3\), the cubic bound rules out \(k<21600\),
so the quadratic bound then applies.

The director derived the common-center expansion and the uniform
error and lattice proof. R364 is the earlier fixed-offset
integer-recovery method. Evidence here concerns one specific
four-block family, not unrestricted rank or general nonexistence.

Team Nonexistence independently audited all expansions, tail constants,
both terminal cases, the residue improvement, and reran the complete
500-case exact certificate. These bounds are necessary restrictions,
not an existence assertion.
