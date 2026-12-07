# R369 — a reserved full-size coin removes the third-prime fit

For a coin set of total \(C\), call \([g,C-g]\) a centered
interval if all of its integer targets are attainable. Its
width is \(W=C-2g\).

## An elementary row bridge

Suppose we have such an interval, and a disjoint row of weight
\(r\) whose attainable coefficients contain
\(0,1,3,4,\ldots,T-3,T-1,T\), with total \(Tr\), \(T\ge6\).
Let \(s\) be one additional reserved coin outside the two sets.
If
\[
  W\ge r-1,\qquad s\le W+1,\qquad W+s\ge2r-1 ,
\]
then including the whole row and the reserved coin gives the
centered interval \([g,C+Tr+s-g]\).

Indeed the first two row coefficients cover
\([g,g+r+W]\). The allowed weight \(r+s\) covers
\([g+r+s,g+r+s+W]\), meeting or adjacent to the first interval
since \(s\le W+1\). This reaches the next run starting at
\(g+3r\), by \(W+s\ge2r-1\); that run extends through
\(g+(T-3)r+W\) by \(W\ge r-1\). In the enlarged coin set,
reflect this attained interval in its total \(C+Tr+s\).
The two intervals meet or are adjacent because
\(W+(T-6)r+1\ge s\). No coin is used twice.

## Quadratic exterior support at arbitrary raw deficiency and rank

Let \(A\) be an odd deficient two-hole G core, meaning that
its proper divisor sums are \([0,T]\setminus\{2,T-2\}\),
where \(T=\sigma(A)-A>16\). Put \(D=A-T\), \(M=A+T\).
The [G-core facts](../threehundredsixtysecond/two-hole-exact-cap.md)
give \(A\ge315,\ 6\mid D,\ D/A\le2/65\), and \(105\mid A\)
follows from the attainable sums 3, 5, 7. Let \(Q\) be
coprime to \(A\) with two or more distinct prime bases,
smallest \(p\) and second \(q\). Assume
\[
 T+4\le p\le(3A-3D-14)/2,\qquad
 d=q-p\le T-5,\qquad P^+(Q)<p^2 .
\]
There is no fixed bound on the number of prime bases, and
all positive exponents are allowed. Define \(m\) by taking
\(\lfloor(D+4)/d\rfloor+1\) and replacing 2 by 3 if needed.
Let \(\epsilon=1\) if \(p<A-2\) and 0 otherwise, and
\(g=(m+3+\epsilon)p\). If \(N=AQ\) is abundant, its
proper divisor sums contain the entire interval
\[
                  [g,\sigma(N)-N-g].
\]
In particular any weird \(N\) in this region has \(0<E<g\).
At gaps \(d>D+4\), this forces \(E<(4+\epsilon)p\).
No primitivity or cofactor abundancy upper bound is required.

### A seed from the first two rows

The full core sumset, the union of the proper set and its
translate by \(A\), has only the holes
\(2,T-2,[T+1,A-1],A+2,M-2\).
The central holes lie in \([T-2,A+2]\) of span \(D+4\).
We have \(m\le D/2+3<T-2\), with \(m\ne2\).
Its proper-divisor representation reserves a fixed set
of coins from the \(q\)-row with total \(mq\). If \(m=1\),
then \(md=d\le T-5\). Otherwise \(md\le3(D+4)\le T-5\).
In both cases \(md>D+4\).

Write a target \(n\in[g,(T-2)p-1]\) as \(ip+x\), \(0\le x<p\).
Then \(m+3+\epsilon\le i\le T-3\).
Use the full unit row for \(x\) if represented, with \(p\)-row
coefficient \(i\). If \(x\) is a central hole, replace \(mp\)
by \(mq\) and use residual \(x-md\in[3,T-3]\).
The case \(x=2\) can use coefficient \(i-1\) and unit entry
\(p+2\), provided this entry is represented. We have
\(p+2<M-2\). If \(p\ge A-2\), it is represented, since
\(p+2\ge A\) and the possible hole \(A+2\) would require
the prime \(p=A\), impossible. If \(p<A-2\) and \(p+2\)
is a central hole, use coefficient \(i-m-1\), reserved
\(mq\), and residual \(p+2-md\in[3,T-3]\), since
\(p+2\ge T+6\). All used \(p\)-coefficients lie in
\([3,T-3]\). These three sets of coins are disjoint.

The attained interval has width \((T-m-5-\epsilon)p-1\).
Since \(q<2p\) and \(m\le D/2+3\), this is greater than
\(qA/3\) under \(D/A\le2/65,\ A\ge315\). Thus every
unused proper \(q\)-row coin can be added individually.
The right end moves by \((T-m)q\); reflection in
\(M+T(p+q)\) gives a centered interval of width
\[
 W=M+T(p+q)-2g\ \ge\ M+(2A-3D-14)p .
\]
The original interval reaches the midpoint, since
\((T-4)p+(T-2m)q>M+1\), by the same bounds on \(D,m\).

### Remove any singleton obstacle, then absorb composite rows

In the seed the full-size coin \(s=Ap\) was **not** used,
because the \(p\)-row was proper. The assumptions imply
\(W\ge p^2,\ W\ge s,\ W+s\ge2p^2\);
indeed \(A\ge3D+14\) and \(2p\le3A-3D-14\).
Process the later prime rows in increasing order.
Any whose two-spacing is already covered attaches normally.
At the first obstacle \(r\), use the row bridge with the still
reserved coin \(s=Ap\). Its tests hold even with the original
width \(W\), since \(r<p^2\). After this single use of \(s\),
the width exceeds \(2p^2\), so every other singleton row
attaches normally. If there was no obstacle, leave \(s\) for
the full-size-coin phase.

All singleton weights precede every composite weight because
\(P^+(Q)<p^2\). For a composite weight \(b\) use the
[literature scout's predecessor inequality](../literature/collective-rows.md#a-simultaneous-predecessor-inequality-including-composite-weights).
Let \(F=T\sum_{r\mid Q,\ r\ \mathrm{prime}}1/r\).
Saturating the outside index and using abundance gives
\(\sum 1/r>D/(2A)\), hence \(F>5/2\).
Moreover \(W/2>4g\) from \(A>(7/2)D+35\) and
\(m\le D/2+3\). Thus \(W(F-2)>4g\).
If \(2b\le W\) the composite row attaches directly.
Otherwise the predecessor inequality gives width at least
\(Fb-2g>2b\), and again it attaches. The reserved coin only
increases the width. This argument is independent of rank
and applies to every height.

After processing every proper \(A\)-row, append any remaining
full-size coins \(Ab\) for \(b\mid Q,\ b<Q\). Each is at most
\(AQ/p\). The current width is at least \(A+T\sigma(Q)-2g\),
which exceeds \(AQ/p\): use \(A/p<2\), \(Q\ge p^2\),
and \((T-2)p>D+14\ge2g/p\).
The resulting sumset contains the asserted full proper center.
For \(E\ge g\) it contains \(E\), since \(E=\sigma(N)-N-N\)
and \(N\ge g\). Taking the complement gives semiperfection.

## The tighter deficiency-six variant

At \(D=6\) and \(p\ge A-2\) use the sharper R366 seed with
\(g=7p\) and \(d\le A-11\). Then
\(W=M+T(p+q)-14p\ge M+(2A-26)p\).
The same reserve \(s=Ap\) works under
\(p\le(3A-26)/2\), with no test at the third prime and no
separate cap on \(q\) beyond the gap premise.
For \(E<7p\), the R366 even-target interval represents
every even \(E\ge4p\). If \(3p+A+2<E<4p\), the quotient
by \(p\) is three and the core residual is above all central
holes and below \(M-2\). Hence any weird completion in this
quadratic support meets
\[
       2A\le E\le \min(4p-1,\,3p+A+2).
\]
The lower edge is the rank-independent argument in R366.
In particular in R366's arbitrary-rank window the
third-prime fit can be dropped entirely.

## Crossing the quadratic boundary

More generally, fix \(1\le\beta\le4/3\), and replace the
two size bounds in the arbitrary-deficiency theorem by
\[
 p\le(3A-3D-14)/(2\beta),\qquad P^+(Q)<\beta p^2.
\]
The same \(g\), full proper center, and \(E<g\) still hold.
For the tighter D6 variant the modified cap is
\(p\le(3A-26)/(2\beta)\), and its stated low window is unchanged.
This crosses \(p^2\) rather than merely reformulating the
quadratic-support premise.

Write \(B=P^+(Q)\). Process **all** row weights in increasing
order after the seed, without assuming that primes precede
composites. For each next \(b\le B\) use ordinary absorption
if possible; otherwise use the row bridge and \(s=Ap\).
The reduced cap on \(p\) gives
\(W\ge\beta p^2,\ W\ge Ap,\ W+Ap\ge2\beta p^2\),
using the same estimates as before. Thus the bridge applies
even if the first obstructed row is composite. One use brings
the width above \(2B\), so all remaining rows with \(b\le B\)
attach. If no such row obstructed, keep the coin until the end.

For any composite \(b>B\), we have the rank-independent
replacement estimate
\[
 \sum_{\substack{a\mid Q\\ a<b}} a
       \ \ge\ \frac b\beta\sum_{\ell\mid Q,\ \ell\ {\rm prime}}1/\ell .
\]
To prove it, list the two largest prime occurrences \(z\ge y\)
in \(b\), repeated if appropriate. For \(\ell\mid b\), use
\(b/\ell\). For \(\ell\) outside its support with \(\ell<z\),
replace \(z\) by \(\ell\), gaining at least \(b/(\beta\ell)\)
since \(z<\beta p^2\le\beta\ell^2\). If \(z<\ell<zy\),
replace the two occurrences \(zy\) by \(\ell\). The weight is
at least \(b/\ell\) since \(\ell^2>zy\). In the only other
case \(\ell\ge zy\), there must be a third occurrence \(w\):
otherwise \(b=zy\le\ell\le B\), a contradiction. Replace
\(zyw\) by \(\ell\). This yields a smaller divisor because
\(\ell<\beta p^2<p^3\le zyw\), and its size is at least
\(b/\ell\) because \(\ell^2\ge(zy)^2\ge zyw\).
The exchanged divisors are distinct, each introducing its
own new prime, and are distinct from the deletions. This is
the earlier simultaneous-predecessor method with a distinct
third-occurrence replacement on the far side of \(p^2\).

Now \(\widetilde F=(T/\beta)\sum 1/\ell>567/260>13/6\)
by abundance and \(D/A\le2/65\). The same composite attachment
test follows from \(W/6>4g\), which in the general seed
uses \(2A>15D+182\). In the D6 seed it uses
\((2A-26)p/6>28p\). Append the unused full-size coins exactly
as before. This proof leaves both an explicit support bound
and a first-pair gap condition. It does not require a rank
or height cutoff.

## Controls and credit

The director derived the one-coin bridge, enlarged rough-core
seed, full-size coin accounting, and the third-occurrence
predecessor extension. Team Nonexistence independently audited
the bridge and arbitrary-deficiency quadratic theorem.
The [literal controls](reserved-bridge-controls.py) check
23,188 abstract hard-row configurations, actual D42 cores
with both the repaired residue-2 case and a reserve coefficient
24, and a real D6 case where the previous third-prime fit
fails. The latter admits an abundant instance with 727
fresh prime bases, all below \(p^2\), with \(W=248390\),
\(r=150001\) and reserve \(Ap=126315\). These are checks of
the interval and abundance mechanisms, not potential weird
witnesses.

Team Nonexistence also independently audited the
cross-quadratic extension, including the order with composite
rows before some primes and the replacement of three prime
occurrences. An exact control above \(p^2\) begins at core
315 with \(p=331,\ q=337\), and uses \(p^2=109561\) as
the first obstructed *composite* row, ahead of the next
prime \(130003\). Its seed width \(203064\) is too small
for the old spacing test and its reserve \(Ap=104265\)
repairs the row. The literal check verifies the entire
three-row interval. An exact abundant square-containing
completion has 478 distinct fresh prime bases; the code
also verifies 127 smaller-support composite controls with
18 actual uses of a third-occurrence replacement.
