# Two escaped prime powers at deficiency four

Let \(H\) be odd of deficiency \(4\), so \(\sigma(H)=2H-4\). Assume that the proper divisors of \(H\) have subset sums containing \([g,H-4-g]\) for an integer \(g\ge1\). Let \(p<q\) be fresh odd primes, with both exceeding the length \(H-2g-3\) of that center. For **all exponents \(e,f\ge1\)**, if \(N=Hp^e q^f\) is abundant, then it is semiperfect in either of the following cases:

- \(g\le6\), with no divisibility hypothesis on \(H\);
- \(15\mid H\) and \(g\le552\).

There is no rank or height condition on \(H\), nor a prescribed difference \(q-p\). The conclusion concerns two fresh prime bases with the stated center and deficiency. It does not claim existence of an \(H\) with a particular profile. This covers a case where the ordinary addition of either singleton row to the initial center is not guaranteed.

Put \(A=2g+2\). The proof below uses \(H\ge4A^2+g+4\). For \(g\le6\) this threshold is at most 794. The exact small replay finds only \(H=5\) of deficiency four among odd \(H<794\). If \(q\ge11\), even saturation bounds the index by \((6/5)(3/2)(11/10)=1.98\). Otherwise freshness forces \((p,q)=(3,7)\). At exponent \(e=1\) even saturation in \(q\) does not suffice; \(e=2,f=1\) gives the deficient 315. Every other completion is divisible by 945 or 2205, which are semiperfect by the excess representations \(30=3+27\) and \(36=1+5+9+21\), respectively. Multiples of a semiperfect number are semiperfect by multiplying its proper-divisor certificate.

If \(15\mid H\), the first-abundance specialist pointed out why \(225\mid H\) automatically. Since \(\sigma(H)=2H-4\), it is a unit at three, so the exponent of five is even: its odd-exponent geometric sum would be divisible by three. Also \(v_2(\sigma(H))=1\), so the exponent of three is even: an odd exponent would make its divisor sum divisible by four. Each exponent is therefore at least two. The [earlier deficiency-four core bound](../twohundredtwentysecond/core-character-gate.md) gives \(H\ge868538925\) for all such cores, independent of the exterior selection. At \(g\le552\) the required threshold is at most \(4893500\), so it is automatic. In particular all divisors of 225, including 225 itself, are proper divisors of \(H\).

## The arithmetic forces a bounded offset range

First consider the singleton product \(Hpq\). Set \(a=H-p,\ b=H-q,\ T=a+b,\ \Delta=a-b=q-p>0\). The offsets are even, \(a\le A\), and \(b<a\). Indeed \(p>H-2g-3=H-A-1\) implies \(p\ge H-A\). The exact singleton excess is

\[
E=(2H-4)(1+p+q)-4pq
  =2H(T-3)+4(T-1-ab).
\]

On \(p,q\ge H-A\) the first expression decreases strictly in each variable, since \(H-A>(2H-4)/4\). If \(T\le2\), then \(b\le2-a\), so \(q\ge H+a-2\). At fixed \(a\le A\) use a monotone lower bound on \(q\): the value at \(p=H-a\), \(q=H+a-2\) is
\[
-2H+4(a-1)^2.
\]
To use it uniformly, first note that if \(a\le0\) then \(p,q\ge H\), which makes \(E<0\) by monotonicity and \(E(H,H)=-6H-4\). If \(0<a\le A\), then \(a\ge2\) is even, and \(H+a-2\ge H-A\) while \(4(a-1)^2\le4(A-1)^2<2H\). Again \(E<0\), contradiction. Thus \(T\ge4\), \(a\ge4\), and

\[
4-A\le b<a\le A,\qquad 4\le T\le2A-2,\qquad
2\le \Delta\le2A-4,\qquad \Delta\equiv T\pmod4.
\]

## A representation at the actual excess

Choose coefficients \(x,y,z\) from the proper-\(H\) subset sums, and optionally the divisor \(H\) itself, indicated by \(\epsilon\in\{0,1\}\). The identities

\[
x+y+\epsilon=2(T-3),\qquad z=4(T-1-ab)+a x+b y
\]

give \(E=px+qy+z+\epsilon H\). All selected coins are disjoint: the first two rows have distinct fresh multipliers, the unscaled row only uses proper divisors of \(H\), and the optional \(H\) is separate. When \(\epsilon=0\) and \(x=T-3+r,\ y=T-3-r\), the residual simplifies to

\[
z=\Delta^2+T-4+r\Delta .
\]

All nonnegative coefficients \(x,y\) used below are at most \(2(T-3)\le4A-10\). The residual is at most \(2(a-2)(\Delta+1)<4A^2\): with \(x+y=2(T-3)-\epsilon\) it is maximized at \(y=0,\epsilon=0\), because \(a>b\) and \(a>0\). Thus whenever a displayed coefficient or residual is at least \(g\), it is in the full center by the bound on \(H\).

For \(g\le6\), if \(T=4\) take \(x=y=1\) and \(\epsilon=0\). Then \(z=\Delta^2\ge16\). If \(T\ge6\), take \(x=2(T-3)\ge6,\ y=0,\ \epsilon=0\). This gives \(z=2(a-2)(\Delta+1)\ge12\). These prove the first case using only \(0,1\) and the center.

For \(15\mid H\), take \(G=552\). Let \(U\) be the subset sums of the nine divisors of 225, all usable in each proper-\(H\) row. It suffices to use \(U\cup[G,\infty)\) for \(x,y,z\), because of the established upper bounds. There are three disjoint ranges:

- \(2(T-3)\ge G\). Take \(x=2(T-3),y=0,\epsilon=0\). Then \(z\ge3T-6>G\).
- \(2(T-3)<G\), \(\Delta\ge24\). Each possible even \(T=4,\ldots,278\) admits \(x,y\in U\), \(x\ge y\), \(x+y=2(T-3)\), by the exact 138-entry replay. Set \(\epsilon=0\); then \(z\ge\Delta^2+T-4\ge576\).
- \(2(T-3)<G\), \(2\le\Delta\le22\). There are exactly 759 parity-allowed pairs \((T,\Delta)\). For each, the replay tries \(\epsilon=0,1\), each \(x\in[0,2(T-3)-\epsilon]\), and the determined \(y,z\). All cases admit \(x,y,z\in U\cup[G,\infty)\). The computation uses only fixed small integers and is independent of \(H,p,q\).

In both cases the singleton excess is a sum of distinct proper divisors of \(Hpq\); its complement is a proper-divisor sum equal to \(Hpq\).

This is an exact bridge, not a statistical residue test. The [replay](check-offsets.py) gives the complete finite calculation over the parity-allowed offsets. With only the stated small coins, center and optional \(H\), the method cannot simply replace 552 by 553. At \(T=6,\Delta=22\) the largest attainable nonnegative residual is 552, and none of the nonnegative residuals belongs to \(U\). This is an obstruction to this selected local certificate, not an actual odd weird number or a failure of all representations at \(g=553\).

## All higher exponents

Abundance for any \(Hp^e q^f\) requires positive saturated margin
\[
J=(2H-4)pq-2H(p-1)(q-1)=2H(T-1)-4ab>0,
\]
since each odd-prime block index is strictly below \(p/(p-1)\) or \(q/(q-1)\). On \(a,b\le A\), \(J\) increases in each coordinate. If \(T\le0\), increase offsets within those bounds to the boundary \(T=0\); there \(ab\ge-A^2\) and \(J\le-2H+4A^2<0\). So \(T\ge2\). If \(T\ge4\), then \(ab\le A^2\), so the singleton margin is \(E\ge2H+12-4A^2>0\). The singleton result then applies to every multiple.

It remains to check \(T=2\). Write \(r=\Delta/2\); then \(a=1+r,\ b=1-r,\ p=H-1-r,\ q=H-1+r\), with \(r\) odd. The case \(r=1\) would give \(q=H\), contradicting freshness. Thus \(3\le r\le A-1\). The singleton excess is \(-2H+4r^2<0\), so an abundant completion must repeat at least one of the primes. Direct expansion shows
\[
\begin{aligned}
E(Hp^2q)&=(4r^2+4r-2)p+(4r^2-2r-2),\\
E(Hpq^2)&=(4r^2-4r-2)q+(4r^2+2r-2).
\end{aligned}
\]
All four coefficients and residuals are between 6 and \(4A^2\), and both excesses are positive. If \(g\le6\), they lie in the center, giving the two required representations. If \(15\mid H\), then \(p+q=2H-2\equiv1\bmod3\), hence \(p,q\equiv-1\bmod3\) by freshness. As \(r\) is odd, \(r\equiv3\bmod6\). For \(r\ge15\), all four numbers exceed 552 and fit the center. For \(r=9\) they are \(358,304,286,340\), all belonging to \(U\). For \(r=3\), the \(p\)-repeated pair \(46,28\) belongs to \(U\); the \(q\)-repeated target \(22q+40\) is \(p+21q+46\), with \(1,21,46\in U\) and \(q-p=6\). Each uses disjoint proper-\(H\) rows as above. Both squared completions are semiperfect and every abundant completion at \(T=2\) is a multiple of at least one of them.

The director derived the exact offset arithmetic, the general small-fringe case, the finite offset calculation and the all-exponent closure. The first-abundance specialist independently checked the identities and constructions and identified the forced divisors of 225. The [earlier cyclic-row method](../twohundredtwentysixth/cyclic-residue-rows.md) handles wider modular-cover situations but does not on its own imply that the actual excess lands in a covered interval. The current proof places that target directly.
