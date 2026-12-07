# R370 — a separated first pair closes all noncentral excesses

Let \(A\) be an odd deficient two-hole G core with
\(T=\sigma(A)-A>16\), raw deficiency \(D=A-T\), and
\(M=\sigma(A)=A+T\). Thus \(A\ge315,\ D/A\le2/65,\ 6\mid D\),
and \(105\mid A\). Let \(Q\) be coprime to \(A\), with smallest
prime factors \(p<q\) and all primes fresh. Fix \(1\le\beta\le4/3\).
Assume
\[
 \begin{gathered}
 A-2\le p\le(3A-2D-8)/(2\beta),\quad P^+(Q)<\beta p^2,\\
 D+4<q-p\le T-5,\qquad q\ge 3p-M+2 .
 \end{gathered}
\]
If \(N=AQ\) is abundant, it is weird **if and only if** its
actual excess \(E=\sigma(N)-2N\) lies in \(T<E<A\).
In this family, when \(D\mid2A\), every abundant completion is
semiperfect. This includes deficiency six. No upper bound on
the number of exterior bases or on any exponent is used.
The remaining central excess condition does not assert the
existence of any completion solving the corresponding equation.

## Tail absorption with just the bare \(q\) coin reserved

Use the [R369 bridge](../threehundredsixtyninth/reserved-full-coin-bridge.md)
with \(m=1,\epsilon=0\): the strict first-pair gap exceeds the
span \(D+4\) of the central core holes, and \(q-p\le T-5\)
keeps the translated residual above 2. Thus with \(g=4p\)
one obtains its exact initial center, with width
\(W=M+T(p+q)-8p\ge M+(2T-8)p\). No bound on \(p\) tighter
than the one stated here is needed for this seed:
\(p<M-5,\ q<2p,\ (T-6)p-1>qA/3\).

Reserve the whole coin \(Ap\) for the first spacing obstacle.
The new cap gives \(W\ge\beta p^2,\ W\ge Ap,\ W+Ap\ge2\beta p^2\),
using \(A\ge2D+8\). For weights above the largest prime,
the R369 three-occurrence predecessor estimate still holds,
with coefficient \(\widetilde F=(T/\beta)\sum_{\ell\mid Q,\ \ell
\text{ prime}}1/\ell>13/6\). The width test \(W/6>4g\)
holds since \(T\ge309\). The final whole-coin append is valid
as before, and all excess \(E\ge4p\) is represented. This
argument also explains the slightly larger \(p\) cap here
than in R369's unrestricted-gap statement.

## The remaining targets above the core total

Let \(Y\) be the full divisor sumset of \(A\). Away from its
two endpoint holes \(2,M-2\), its holes lie in \([T-2,A+2]\).
Since \(E\) is a multiple of 6, it is even. Consider only
\(M<E<4p\), since the preceding argument handles the rest
above \(M\).

1. If \(E\le p+M\), then \(E-p\) is an odd number in \([0,M]\).
   If it is represented, use the exterior coin \(p\). Otherwise
   \(T-2\le E-p\le A+2\). In that case \(E-q=(E-p)-(q-p)\)
   lies in \([3,T-3]\) from the two first-pair gap conditions.
   Use \(q\) instead.
2. If \(E>p+M\) and \(E<3p\), then \(E-q>A+5\) by
   \(q-p\le T-5\), and \(E-q<3p-q\le M-2\) by the
   second-prime lower bound. Thus \(E-q\) is represented.
3. If \(E>p+M\) and \(E\ge3p\), try the proper divisor \(3p\)
   (since \(3\mid A\)). The residual \(x=E-3p<p\) is odd.
   If not represented, \(x\ge T-2\). Now
   \[
       E-p-q=x+2p-q\ge p+3\ge A+1,\qquad
       E-p-q<3p-q\le M-2.
   \]
   This residual is even, so it also avoids the odd hole \(A+2\). Hence it belongs to \(Y\) and the two distinct
   bare exterior primes \(p,q\) complete the representation.

All the exterior coins used in each case are distinct from
the old core divisors. Every case represents the excess as
a sum of distinct proper divisors of \(N\).

Finally, for \(0<E\le M\), the earlier
[exact central-gap theorem](../nonexistence/deficient-six-kernels.md#every-large-deficient-g-core-including-all-d-dividing-2h)
says weirdness is equivalent to \(T<E<A\) and no outside
prime at most \(E\). The latter holds automatically here
because the central multiple of six satisfies \(E\le A-3<p\).
That theorem also excludes this central gap when \(D\mid2A\).
Thus the previously known central arithmetic obstructions
now decide every possible weird excess in the stated region.

The director derived the separated-pair interval closure and
the explicit connection with the central-gap classification.
The rank-independent central theorem and three-occurrence
predecessor lemma retain their earlier attribution.

Team Nonexistence independently audited the widened cap, the
three above-core ranges (including the even parity in case 3),
and the full central localization. The [literal controls](pair-controls.py)
verify all above-core multiples in the displayed range on
four real pairs, including raw deficiencies 6, 42, and 54.
For \(A=315\), exact abundant controls with 835 and 518
outside bases meet the theorem, the latter with support
strictly beyond \(p^2\). This is a full semiperfection
conclusion for those examples, not an odd-weird witness.
