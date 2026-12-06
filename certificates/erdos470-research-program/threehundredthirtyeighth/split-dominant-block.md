# Split-diagonal obstruction at any positive excess

Let \(Q=p^a\parallel N\) be a dominant full power (\(Q>M=N/Q\)) in an odd integer with positive excess \(E\). With \(F=\sigma(Q)\), the coefficient \(C\) from the [normalized inverse](../threehundredthirtysixth/general-block-dyadic-floor.md) satisfies \(M=(FC-pE)/2\). If \(F-Q\ge pE/2\), then \(C\ge2\) would imply \(M\ge F-pE/2\ge Q\). Hence \(C=1\), \(M=Y^2\) is square and \(2M\equiv1\pmod p\).

When \(a\) is odd set \(X=p^{(a+1)/2}\). The exact square equation is
\[
 X^2-2(p-1)Y^2=1+p(p-1)E=:R.
\]
More generally, if the coefficient \(C\) is odd, so that \(M=Y^2\), the equation becomes \(CX^2-2(p-1)Y^2=C+p(p-1)E\). If \(2C(p-1)\) is square, multiply by \(C\) to get a difference of integer squares. Reducing the original equality modulo \(p\) gives \(C\equiv2Y^2\), so in this split case \((-1/p)=1\): the split-square condition gives \((-2C/p)=1\) while \((2C/p)=1\). These are necessary, not sufficient.

In particular assume \(C=1\) and \(p=2s^2+1\). The two positive odd factors \(X-2sY\) and \(X+2sY\) have product \(R\), giving \(X\le(R+1)/2\). If \(a\ge5\) and \(E\le2p\), then \(X\ge p^3\) but \((R+1)/2\le1+p^2(p-1)<p^3\). For \(a=3\), put \(t=X-2sY\). Then \(t\) is odd and \(0<t<R/X<E\), and
\[
 (E-2t)p^2-Ep+1+t^2=0.
\]
At \(E=2,4,6\), the respective menus \(t=1\), \(t\in\{1,3\}\), \(t\in\{1,3,5\}\) give no odd prime \(p\ge3\). For example, in the E6 menu the quadratic at 1 is positive for all \(p\ge3\), whereas the expressions at 3 and 5 are negative on this interval. In the E2 and E4 menus, the \(t=1\) expression vanishes only at 1, and the E4 expression at 3 is negative for \(p\ge3\).

For \(E=2,4,6\) and odd \(a\ge3\), the hypothesis \(F-Q\ge pE/2\) is automatic from \(F-Q\ge1+p+p^2\). Therefore this rules out all odd-height repeated dominant blocks at these excesses when \(p=2s^2+1\), independently of the size and shape of the rest of the integer. It does not assert exclusion for a nonsplit coefficient or for even \(a\).

The director derived the split identity and size obstruction. Team Nonexistence independently checked the argument and supplied the elementary cubic-height factor cases, which are needed when the coarse quadratic bound alone does not rule out \(a=3\).
