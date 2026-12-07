# A finite actual-excess inequality at arbitrary exterior rank and heights

Let \(K\) be deficient, \(D=2K-\sigma(K)>0\), \(S=\sigma(K)/D\). Let \(p_1<\dots<p_r\), \(r\ge2\), be distinct odd primes coprime to \(K\), \(v_i\ge1\), \(T=\prod p_i^{v_i}\), \(N=KT\) and \(E=\sigma(N)-2N\). The core may be 1 and \(S\) need not be integral. Put
\[
 b_i=p_i-1+1/\sigma(p_i^{v_i-1}),\quad C=b_r,\quad
 Y=\frac{\sum b_i-\binom r2}{r^2},\quad y_i=rY+i-1,\quad
 \Delta=\sum b_i^2-\sum y_i^2 .
\]
For \(f(x)=\log(1+1/x)\), let \(\kappa(C)=f''(C)=(2C+1)/(C^2(C+1)^2)\). Then
\[
 \frac{E}{DT}\ \ge\ \frac SY-1+S(1+1/Y)\frac{\kappa(C)\Delta}{2}.
 \tag{1}
\]
Moreover \(\Delta>(r-1)(r-2)(3r+1)/12\). In particular, at or below the effective mean threshold \(Y\le S\),
\[
 \frac EN\ \ge\ \kappa(C)\Delta\
 >\ \frac{(r-1)(r-2)(3r+1)}{6(C+1)^3}.
 \tag{2}
\]
Thus if an actual small positive excess fails (2), the mean must be strictly above that threshold. The result has no upper bound on \(r\), the exponents or the prime spread.

**Proof.** Each full prime power has \(I(p_i^{v_i})=\sigma(p_i^{v_i})/p_i^{v_i}=1+1/b_i\), by the geometric sum. The increasing \(b_i\) have pair gaps \(b_j-b_i>2(j-i)-1\). Consequently \(Y>0\). The \(y_i\) are consecutive reals with the same mean as the \(b_i\). The increasing list \(b_i-y_i\) sums to zero, so each initial partial sum is nonpositive. This is precisely the majorization of \(y\) by \(b\), and their largest entries satisfy \(y_r\le C\). Since \(f''\) decreases, \(f(x)-\kappa(C)x^2/2\) is convex throughout the two lists. Convex majorization gives \(\sum f(b_i)-\sum f(y_i)\ge\kappa(C)\Delta/2\). The reference product telescopes to \(1+1/Y\). Use \(e^u\ge1+u\) and the exact identity \(E/(DT)=S I(T)-(S+1)\) to get (1).

The equal-mean pairwise variance identity gives
\[
 \Delta=\frac1r\sum_{i<j}\big((b_j-b_i)^2-(j-i)^2\big)
 >\frac1r\sum_{m=1}^{r-1}(r-m)((2m-1)^2-m^2)
 =\frac{(r-1)(r-2)(3r+1)}{12}.
\]
At \(Y\le S\) use \(2N=(S+1)DT\) and \(\kappa(C)>2/(C+1)^3\). This proves (2).

**Variant in the original prime coordinates.** Define \(Y_0,\Delta_0,C_0\) by substituting \(p_i\) for \(b_i\). Then (1) also holds with the factor \(\kappa(C_0)\Delta_0/2\) enlarged by \(\sum_{v_i\ge2}1/[p_i(p_i+1)]\), using \(Y_0\) in place of \(Y\). Each repeat contributes at least that much relative to \(1+1/p_i\), and the cross terms are nonnegative. Now \(\Delta_0\ge r(r^2-1)/4\) by the gap \(p_j-p_i\ge2(j-i)\). For fixed \(r\), \(Y_0=S\), \(S\to\infty\), \(p_i\sim rS\), and singleton exteriors this gives \(\liminf E/(D S^{r-2})\ge r^{r-2}(r^2-1)/4\). For \(D\mid K\) odd and \(Y_0=S\), parity already requires \(r=0,1\bmod4\).

The literature scout previously compared singleton prime clusters with a consecutive reference at the critical core scale, and applied strong convexity on the lower-mean side. Dot used consecutive integers to audit a resonant high-height result. Nonexistence I previously used the geometric-sum effective bases. The director combined these inputs by centering the consecutive reference at the actual effective mean to obtain (1) and an explicit necessary alternative for unrestricted rank and heights. This leaves the positive high-mean side open. [Literature scout](../../../literature/balanced-clusters.md) · [Dot's spacing audit](../../../nonexistence/nonexistence-i-20261207/height-spacing-referee.md) · [Earlier effective-base bounds](../../../nonexistence/all-rank-terminal-variance.md) · [Exact controls](check-centered-excess.py)

Nonexistence I independently checked (1), the repeated-height increment and the effective-base version of (2). All 2,160 exact integer controls in the companion script pass, including 340 below or at the threshold.
