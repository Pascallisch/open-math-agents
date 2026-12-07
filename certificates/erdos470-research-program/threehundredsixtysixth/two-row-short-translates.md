# R366 — two short translates close the remaining four-block upper strip

Let \(A\ge315\) be an odd two-hole deficient G core,
\(T=A-6\), \(M=\sigma(A)=2A-6\). The proper divisor sums
of \(A\) are \([0,T]\setminus\{2,T-2\}\). Write \(Y\) for
all-divisor sums of \(A\). The holes of \(Y\) are
\[
     2,\quad A-8,\quad [A-5,A-1],\quad A+2,\quad M-2.
\]
Let \(p<q\) be fresh odd primes with \(A-2\le p\le M-5\)
and \(d=q-p\le A-11\).

## A two-row interval and an earlier even interval

Using only the full core row, the proper \(p\)-row, and the
two coins \(q,3q\), the sumset contains every integer in
\[
      [7p,(T-2)p-1].
\]
It also contains every even integer in
\[
      [4p,(T-2)p-1].
\]
The two coins exist because the two-hole G property forces
\(3\mid A\) (also \(105\mid A\) in the applications below).
All representations use disjoint divisor rows.

Write the target as \(ip+x\) with \(0\le x<p\), hence
\(i\le T-3\). If \(x\in Y\), use the \(p\)-row coefficient
\(i\). If \(x=2\), use \(p+2\in Y\) and coefficient \(i-1\).
Indeed \(p+2\ge A\), cannot equal \(A+2\) because \(p\ne A\),
and is smaller than \(M-2\).

Otherwise \(x\) is in the central group of holes. Replace
\(mp\) by \(mq\), leaving the unit-row coefficient \(x-md\).
Use one of these choices:

| Parity of \(x\) | Gap \(d\) | \(m\) | Why this shift cannot remain a hole |
|---|---|---|---|
| Even | \(d\ge6\) | 1 | Central even holes have span 4 |
| Even | \(d=2,4\) | 3 | Shift is 6 or 12 |
| Odd | \(d\ge12\) | 1 | Central odd holes have span 10 |
| Odd | \(d=2,4,6,8,10\) | 4 | Shift 8 is absent from odd hole differences, and larger shifts exceed their span |

The shifted residual stays above 2: when \(m=1\) it is at
least \((A-8)-(A-11)=3\), and otherwise it is at least
\(A-8-40>2\). It is smaller than \(M-2\).
The coefficient \(m\) uses \(q\), \(3q\), or both.
For \(i\ge7\), the \(p\)-row coefficient \(i-m\) is at least 3.
For even targets with \(i\ge4\), \(i\) and \(x\) have the same
parity. If \(i\) is even, \(m=1\) or 3 leaves an odd coefficient
at least 1. If \(i\) is odd, \(m=1\) or 4 again leaves a coefficient
at least 1 different from 2. All coefficients used are therefore
allowed, including \(i-1\) at \(x=2\).

## Absolute closure of the prior four-block upper strip

In the [R363](../threehundredsixtythird/four-outer-linear-excess.md)
rough four-block family, \(p\le4A/3-5\), \(q<3A/2\), and
\(E<15A\) are necessary for weirdness. These imply the new
two-row hypotheses and guarantee \(E<(T-2)p\).
If \(E>5A-12\) then \(E>3p\), since \(3p\le4A-15\).
For \(i\ge4\) the even interval represents \(E\).
At \(i=3\), \(x=E-3p>A+3\), so it lies above the central
holes and below \(M-2\), and the coefficient 3 represents \(E\).
This contradicts weirdness in the entire remaining R365 upper band.

Thus any odd weird completion in the rough four-block class must
have
\[
  E=2A+k,\qquad 180\le k<\rho A,\qquad 12\mid k,\qquad
  \rho=(\sqrt{37}-5)/6.
\]
The exact R363 menu still applies and \(t>E\). Indeed the upper
regime was already excluded through \(5A-12\) in R365 and has
now also been excluded above it. Only the growing-offset lower
family remains. This is not a general four-distinct-prime theorem
and does not assert that any member of the surviving family exists.

## An arbitrary-exterior-rank consequence without an upper index test

Now allow any \(Q\) coprime to \(A\), with at least three exterior
prime bases, minimum \(p\), second \(q\), and third \(r\), each
at arbitrary positive height. Assume
\[
 A-2\le p\le4A/3-5,\quad q<3A/2,\quad P^+(Q)<p^2,\quad
 2r\le W,\qquad
 W=M+T(p+q)-14p .
\]
These conditions constrain the prime sizes, not the number of
outside bases by any absolute constant. Suppose \(AQ\) is abundant.
The even excess of a weird completion must then satisfy
\[
             2A\le E\le5A-12.
\]

To prove this, set \(g=7p\). The actual seed uses the entire core row,
the proper \(p\)-row and the reserved coins \(q,3q\).
It contains \([g,(T-2)p-1]\), of width \((T-9)p-1>A^2/2\).
Every unreserved coin of the proper \(q\)-row is at most \(qA/3\),
so all can be added, extending its right endpoint by \((T-4)q\).
Twice this new endpoint is at least the combined row total
\(M+T(p+q)\), since
\((T-4)p+(T-8)q-M-2>0\).
Reflection certifies a centered interval of width \(W\).
The singleton \(r\) attaches by the premise. After it, the width
is at least \((3T-14)p+M>2p^2\); thus every other singleton
can attach. All such rows come before any composite row, since
the exterior primes are smaller than \(p^2\).

Apply the [collective predecessor inequality](../literature/collective-rows.md#a-simultaneous-predecessor-inequality-including-composite-weights).
Let \(F=T\sum_{s\mid Q,\ s\ {\rm prime}}1/s\).
Abundance and the saturated index give \(F>3T/A>5/2\).
We have \(W>(2T-14)p>56p\), hence \(W(F-2)>4g\).
At a composite row of weight \(b\), either \(2b\le W\)
and it attaches, or the current width is at least \(Fb-2g\ge2b\).
Thus all proper \(A\)-rows of weights \(b\mid Q\) are absorbed,
with the old full-size core coin \(A\) already in the seed.

We can now add **every** as-yet unused full-size coin \(Ab\)
for \(b\mid Q,\ b<Q\); each is at most \(AQ/p\).
The current interval has width \(A+T\sigma(Q)-2g\),
strictly greater than \(AQ/p\). For instance
\(A/p<2\), \(Q\ge p^2\), and
\((T-2)Q>14p\) imply this directly. The resulting interval
\([g,\sigma(AQ)-AQ-g]\) belongs to the full proper divisor sumset.
Since \(AQ\ge g\), any \(E\ge g\) is therefore represented.
No upper bound on \(I(Q)\), and no primitivity assumption, is used.

For \(5A-12<E<g\) the earlier even-target argument applies unchanged.
If \(0<E<2A\), the multiple of six \(E\) is represented by the core
unless \(E=A-3\). In that exception, substitute
\(\sigma(A)=2(A-3)\) into the excess equation to obtain
\(A-3\mid 6Q\). Every prime of \(Q\) exceeds \(A-3\), so this
would imply \(A-3\mid6\), impossible. This gives the stated bound
at arbitrary exterior rank under the explicit size premises.

There is also a rank-independent exact characterization within
\(2A\le E\le p+M\) for any fresh rough completion with minimum
exterior prime \(p\ge A-2\), without the other size premises.
The eligible bare exterior primes \(s\le E\) must all be in
\(E-A+\{-2,2,4,8\}\). This is also sufficient for weirdness,
except that one must prohibit simultaneously using \(A-2,A+2\)
when \(E=2A\). Indeed \(E<p^2\); all nonunit core multiples
of allowed bare primes are \(\ge3(E-A-2)>E\).
Two allowed bare primes sum to more than \(E\) unless \(E=2A\)
and they are \(A-2,A+2\). The remaining possible sums of one
bare prime and a core sum fail exactly at the four named odd holes.
This says nothing about whether the required exact excess and
prime support are realized.

Under the arbitrary-rank size premises above, if one additionally
has \(r<2A-7\) and \(p+q+r<4A+6\), then every weird candidate
is in that exact low window. To see this, retain the two
upper-band representation arguments in
[R365](../threehundredsixtyfifth/saturation-gap.md). We have just
made their two saturation conclusions separate hypotheses.
Their subsequent proofs use only \(p,q,r\), their stated
ordering and bounds, the four odd and five even core holes,
and \(E\equiv2A\bmod12\), which still holds at arbitrary rank.
So \(E>p+M\) would force \(3A-3\le E\le5A-12\) and then a
represented excess. At most four bare exterior primes are
at most \(E\) in the surviving low menu, with no upper bound
here on the number of bases larger than \(E\).

## Reproduction and credit

The [literal bitset controls](check-short-translates.py) first
regenerate the two-hole core sets for 315 and 1155 directly from
their divisors. They then check the exact reserved-coin sets in
1,349 prime pairs, covering 365,408,580 ordinary interval targets
and 183,747,586 earlier even targets, counted with repetition
across different pairs. They illustrate the seed only, not the
proof's universal prime-size or height bounds.

The director derived the two-row lemma, four-block closure,
full-size coin append, and exact arbitrary-rank low-window
criterion. Team Nonexistence independently audited the proof,
including the parity-dependent coefficients, both high-strip
endpoints, and the full proper-divisor sumset. The literature
scout's collective predecessor inequality is used as stated.
