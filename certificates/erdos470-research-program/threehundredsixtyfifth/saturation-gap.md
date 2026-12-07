# R365 — two disjoint excess ranges for four rough prime powers

Assume [R363](../threehundredsixtythird/four-outer-linear-excess.md): an odd
two-hole deficient G core \(A\ge315\) with \(105\mid A\),
\(M=\sigma(A)=2A-6\), and exactly four fresh prime bases \(p<q<r<t\)
with \(p\ge A-2\) and arbitrary positive heights. Set \(N=AQ\) and
\(E=\sigma(N)-2N\). If \(N\) is weird, then
\[
 \begin{split}
 2A+180\ \le E < (2+\rho)A
 \quad &\text{or}\quad 5A-12<E<15A,\\
 \rho&=(\sqrt{37}-5)/6.
 \end{split}
\]
In either case \(E\equiv 2A\pmod {12}\). The lower endpoint 180
extends the R364 terminal integer test with the new offset congruence.
The upper starting point uses new additive representations.

Throughout, \(Y\) is the set of sums of subsets of all divisors of
\(A\). R363 gives the odd holes
\(\{A-8,A-4,A-2,A+2\}\) and the even holes
\(\{2,A-5,A-3,A-1,M-2\}\) in \([0,M]\). All witnesses below take
a sum from \(Y\) and add a set of distinct exterior divisors of
\(N\). These do not reuse any core divisor. Thus they represent the
excess as a sum of distinct proper divisors of \(N\), proving
semiperfection.

## Offset residue and the low strip

Since \(M\) is divisible by 4 and \(N\) is odd, \(E\equiv2A\pmod4\).
Both \(E\) and \(2A\) are divisible by 6, so \(E-2A\) is divisible
by 12. R364 excludes \(0\le E-2A\le60\). At \(E-2A=72\),
the only members of the menu \(A+72+\{-2,2,4,8\}\) not divisible
by 5 or 7 are \(A+74,A+76\). The menu's three distinct primes cannot exist.
Here the low-menu premise \(E\le p+M\) is automatic since \(A\ge315\).

For the remaining offsets up to 168 the same premise is automatic.
The [offset replay](check-next-offsets.py) keeps just the entries
\(c\) with \(\gcd(k+c,105)=1\). Of the multiples of 12 from 72
through 168, only 84, 120, 144, 168 have at least three such
entries. In the symbolic regime \(A\ge10^9\) there are 13
menus and 3,250 exact terminal interval checks. On the complete
[small-core census](small-cores-168.out), there are 10 menus and
2,500 rational interval checks. The [output](next-offsets.out)
closes every interval. To replay the small census from scratch,
compile the R364 odd-SPF sieve as in R364 and invoke it with
arguments \(1000000000,168\), redirecting its output to the
named receipt. Then run the offset replay. The first height
range left by this certificate starts at \(k=180\).


For \(E\le p+M\), put \(k=E-2A\) and \(x=A+k\). R363 gives
\(p\ge x-2,q\ge x+2,r\ge x+4,t>E=2A+k\). Saturating the four
outside heights makes abundance require
\[
  \prod_{s=p,q,r,t}(1-1/s)<1-3/A,
  \qquad 3/A<\sum_{s=p,q,r,t}1/s .
\]
The second inequality follows from the product bound
\(1-\sum_s1/s\le\prod_s(1-1/s)\). Also
\[
 \frac1{x-2}+\frac1{x+2}+\frac1{x+4}<\frac3x:
 \quad \frac8{x(x^2-4)}<\frac4{x(x+4)}.
\]
Consequently \(3/A<3/(A+k)+1/(2A+k)\). With \(y=k/A\), clearing
positive denominators gives \(3y^2+5y-1<0\), i.e. \(k<\rho A\).

## First part of the upper strip, using pairs

Now assume \(E>p+M\). Then \(E>3A-8\), so \(E\ge3A-3\) by
divisibility by 6. In fact \(r<2A-7\). To see this, use
\(p\ge A-2,\ q\ge A+2\) and \(t\ge r+2\). Saturating the first
two blocks gives an index at most \(2(A^2-4)/(A(A+1))\).
If \(r\ge2A-7\), multiplying by the saturation factors at
\(2A-7,2A-5\) leaves index below 2. The positive numerator
after clearing denominators in this comparison is
\(A^2-48A+140\).

For each \(s\in\{p,q,r\}\), if \(s\ge E-M\), then \(E-s\)
would lie in \([0,M]\). It is odd, and avoiding an immediate
representation forces \(s\ge E-A-2\ge2A-5>r\), impossible.
Thus \(r<E-M\). The three available pair sums
\(p+q,p+r,q+r\) have distinct even residuals. If \(E\le 2M\)
then \(q+r<2(E-M)\le E\), and if \(E>2M\) use
\(q+r<7A/2-7<2M\) from \(q<3A/2\). The smallest residual
exceeds 2: for \(E<15A/4\) it exceeds
\(2M-E>A/4-12\), and for \(E\ge15A/4\) subtract
\(q+r<7A/2-7\).

Suppose \(E<4A-6\). The largest residual is at most \(M-6\),
since \(p+q\ge2A\) and \(6\mid E\). All three must then be
the three central even holes \(A-5,A-3,A-1\). This forces
\(q-p=r-q=2\), impossible for three primes exceeding 3.
At \(E=4A-6\), if \(p+q=2A\) the largest residual is \(M\)
and is represented. If \(p+q=2A+2\), then \(p=A-2,q=A+4\).
The residual for \(p+r\) is \(>A+3\) from \(r<2A-7\),
and \(<M-2\) since \(p+r>p+q\). Thus it is represented.
Otherwise \(p+q\ge2A+4\) and the three-hole argument applies.
This closes the entire first upper band through \(4A-6\).

## Second part of the upper strip, using triples and scaled divisors

The next permitted excess is \(4A+6\). Suppose
\(4A+6\le E\le5A-12\). First, \(p+q+r<4A+6\).
Indeed abundance requires \(3/A<1/p+1/q+2/r\), using \(t>r\).
Fix the sum \(S=p+q+r\) and set \(u=A-2\).
The convex function \(1/p+1/q+2/r\) on the triangle
\(u\le p\le q\le r,\ p+q+r=S\) attains its maximum at a vertex.
The three vertex values are \(2/u+2/(S-2u)\),
\(1/u+6/(S-u)\) and \(12/S\). For \(S\ge4A+6\) all
decrease with \(S\) and are strictly less than \(3/A\) at
\(S=4A+6\). The first two differences have positive cleared
numerators \(A-30\) and \(10A-48\).

The odd weights \(3p\) and \(p+q+r\) can both be subtracted
from \(E\) and leave residuals in \([0,M]\). The first is a
divisor since \(3\mid A\), and the other uses the three bare
prime divisors. In detail, \(3p\le4A-15\) by R362, both
weights are at least \(3(A-2)\), and
\(E-3(A-2)\le M\). For weirdness, both residuals must
lie among the four odd holes, whose span is ten. Thus
\(q+r-2p\le10\). The ordered even differences
\((q-p,r-p)\) can only be \((2,6),(4,6),(2,8)\):
\((2,4)\) is a forbidden run of three primes.

In all three cases \(3q\le4A-3<E\), so it is a third
available weight with residual in \([0,M]\). The pattern
\((4,6)\) is excluded because \(3q-3p=12\).
For \((2,6)\) the weights relative to \(3p\) are \(0,6,8\).
No translate of these fits in the reflected odd-hole set
\(0,4,6,10\), so this case is excluded as well.
For \((2,8)\) the relative weights are \(0,6,10\);
the two extreme residuals must be \(A+2,A-8\).
If \(E=4A+6\), then \(E-3p=A+2\) gives \(3p=3A+4\),
impossible. Otherwise \(E\ge4A+18\) by the offset
congruence, and \(3r=3p+24\le4A+9\le E\).
Its residual is again in \([0,M]\); the weights \(3p,3r\)
are separated by 24, exceeding the odd-hole span.

Thus no weird completion has \(3A-3\le E\le5A-12\).
Both remaining ranges are genuinely open here. This argument
does not address other core types or five or more exterior primes.

The director derived the gap and both additive bands. Team
Nonexistence independently audited their analytic proofs, including the
exact endpoint alignments. The director ran the additional offset replays.
