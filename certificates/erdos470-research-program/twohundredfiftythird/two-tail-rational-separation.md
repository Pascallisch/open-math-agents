# Rational separation eliminates both square/fourth terminal pairs at large bases

Use the [R252 hypotheses](../twohundredfiftysecond/two-tail-height-compression.md): \(H\) is odd deficient with fixed \(\delta=2H-\sigma(H)>0\), \(p<q\) are fresh odd primes, \(Hp^a\) remains deficient, and \(Hp^aq^b\) has fixed positive exact excess \(E\). Both \(a,b\ge2\). Then neither \((a,b)=(2,4)\) nor \((4,2)\) can occur for sufficiently large \(p\), with a cutoff depending only on \(\delta,E\), not on \(H\)'s size or rank. In particular only \((2,2),(2,3),(3,2)\) remain in the general large-base double-repeat branch.

Consequently for **coprime exact excess six** and fixed \(\delta\) with \(3\nmid\delta\), the complete two-repeated-tail branch is finite, even when the earlier cofactor and its rank are not given. This follows because the modulo-three argument in R252 required a square/fourth pair at large bases. Finiteness is not a claim that the small-base range has been searched for every \(\delta\), and does not cover singleton terminals, arbitrary complements, or growing \(\delta\).

## The exact equations control a single ratio

For large \(p\), R252 excludes its positive deficiency switch in the repeated case; the other switch gives \(S=\sigma(H)<\delta p\) and \(q<\delta p^2\). Put \(C=2\delta+E\). Let \(r\) denote the square base and \(s\) the fourth-power base, independently of their order, and let
\[
 D=Srs-2H(r-1)(s-1)>0,\qquad c=Dr^2-Ss>0.
\]
The exact residual is
\[
 c s^4=S(r^3-1)+E(r-1)(s-1).
\]
If \(r=p, s=q\) then \(s^4=O_{\delta,E}(p^4)\) follows because the right side is at most \(\delta p^4+E\delta p^3\). If \(s=p,r=q\), then \(\min(p^4,q^2)\le Cpq\) by R252; the first power exceeds \(Cpq\) for large \(p\), so \(q^2\le Cpq\) and \(q\le Cp\). Thus in either order \(r,s\) are comparable with constants depending only on \(\delta,E\). The positive integer \(c\) is bounded by the residual divided by \(s^4\), and \(D=(Ss+c)/r^2\) is bounded as well.

Write \(t=s/r\), bounded above and away from zero. Multiplying the residual by \(s\) and substituting \(Ss=Dr^2-c\) gives
\[
 c s^5=(Dr^2-c)(r^3-1)+E s(r-1)(s-1).
\]
Thus \(c t^5-D=O_{\delta,E}(r^{-2})\). Independently \(D=S(r+s-1)-\delta(r-1)(s-1)\), so
\[
 Ds=(Dr^2-c)(r+s-1)-\delta s(r-1)(s-1).
\]
Its cubic part gives \(D(1+t)-\delta t^2=O_{\delta,E}(r^{-1})\).

If arbitrarily large examples exist, pass to a subsequence with the same positive integers \(c,D\) and limit \(t_0>0\). The two equations require
\[
  t_0^5=D/c>0,\qquad \delta t_0^2-Dt_0-D=0.
\]
If \(t_0\) is irrational, its quadratic conjugate is negative because the product of the quadratic roots is \(-D/\delta\). But the conjugate is also a root of \(c t^5-D\), which has no negative real root. So \(t_0=u/v\) is rational and reduced. The fifth-power estimate and the derivative bounded away from zero on the comparable ratio range give \(|s/r-u/v|=O(r^{-2})\). Any nonzero such difference is at least \(1/(vr)\). Hence equality must hold for all sufficiently large members of the subsequence. Yet \(s/r\) is already a reduced ratio of distinct primes, so it can equal \(u/v\) for at most one fixed ordered pair. Contradiction.

## Effectiveness and the finite small-base range

The comparisons give explicit rational bounds for \(t,c,D\), using the displayed inequalities. For each of finitely many \(c,D\), test the polynomial pair by the Euclidean algorithm over the rationals. The quadratic has two real roots of opposite signs, and the fifth-power polynomial has a unique real root, which is positive. If they have no common root, their Bézout identity gives a computable positive lower bound for the sum of their absolute values on the bounded \(t\) range, and hence a computable cutoff from the \(O(r^{-1})\) and \(O(r^{-2})\) estimates. If they share a root, it is positive rational as above; the fixed denominator \(v\) and the fifth-power error give a computable cutoff by rational separation. This is an effectiveness statement, not an assertion that the resulting cutoff is numerically practical. The [symbolic check](check-ratio-identities.py) verifies the two exact expansions used in the limiting argument.

In the coprime excess-six case with \(3\nmid\delta\), the leading polynomials already have no common root modulo 3. The square base is \(-1\), the fourth-power base 1, and \(H\equiv S\equiv\delta\equiv1\pmod3\). Thus \(D\equiv2,c\equiv1\). The quadratic \(\delta t^2-Dt-D\) reduces to \((t-1)^2\) while the quintic \(ct^5-D\) does not vanish at one. Their integer resultant is therefore a 3-adic unit. This removes the common-root subcase altogether in that lane; the general proof above does not require this residue structure.

For a fixed bounded range of smaller bases \(p\), the earlier switch gives explicit bounds on \(H\) and \(q\): when the switch is positive the first-deficient extension forces \(LU\le\delta-1\), and if negative then \(2H<p\delta\) and \(q<\delta p^2\). For those finitely many bases and cofactors, the R252 bound on \(\min(p^a,q^b)\) and the exact residual equations recover the other power. This justifies the rank-independent finiteness conclusion in the coprime excess-six lane above. The deductions do not apply to an arbitrary complement of a near-abundant core.

## A further restriction on the surviving (3,2) pair

With \(a=3,b=2\), suppose \(q>Cp\) for \(C=2\delta+E\) on an unbounded sequence of \(p\). Then R252's minimum-power bound forces \(p^3<Cpq\), hence \(q>p^2/C\). Now \(c_3=Dp^3-Sq>0\) satisfies \(c_3 q^2=S(p^4-1)+E(p-1)(q-1)\), so \(c_3=O(p)\) and \(D=O(1)\). Since \(D=(p\delta-h)(p-1)-hq>0\) with \(h=p\delta-2H>0\), the bound \(q>p^2/C\) makes \(h\) a bounded positive integer. Fix \(D,h\) along a subsequence. Then
\[
 hq=\delta p^2-(\delta+h)p+h-D,\qquad S=\delta p-(\delta+h).
\]
In \(c_3=Dp^3-Sq\), the required \(O(p)\) bound forces the cubic term to cancel, i.e. \(D=\delta^2/h\), but then its quadratic coefficient is \(2\delta(\delta+h)/h>0\). Contradiction. Thus this ordered pair at large bases has \(q\le Cp\). It is not eliminated in general.

Director's argument; [Team Nonexistence independently checked](rational-audit.md) the residuals, the limiting incompatibility and the finite remaining scope.
