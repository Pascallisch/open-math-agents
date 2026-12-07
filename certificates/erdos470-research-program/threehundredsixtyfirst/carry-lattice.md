# R361 — exact all-height lattice completeness without a centered interval

Take odd \(A>1\), a fresh odd prime \(p\), and
\(h\mid\gcd(A,\sigma(A))\). Let \(M=\sigma(A)\), \(s_0=M-A\).
Write \(Y\) for the attainable subset sums of all divisors of
\(A\) and \(P\) for those of its proper divisors. By disjoint
prime-power layers, the exact proper sums at height \(k\) are
\[
Y+pY+\cdots+p^{k-1}Y+p^k P.
\]
This is the earlier [R171 carry graph](../hundredseventyfirst/repeated-layer-automaton.md)
specialized to exact completeness on one target lattice, rather
than unrestricted pairs of missing sums or one actual excess.
It needs no interval, strip, gap, or attained-residue assumption.

## Finite decision and explicit horizon

Set \(C=\lfloor M/(p-1)\rfloor\). In the low rows, a carry \(i\)
can reach \(j\) after target digit \(d\) exactly when
\(d+pj-i\in Y\). Every carry is in \([0,C]\), since
\(\lfloor(M+C)/p\rfloor=C\). Maintain the entire set \(R\) of
reachable carries.

After reading \(k\) canonical low digits of a target, its remaining
top quotient \(v\) must satisfy \(v\equiv\rho\pmod h\), where
\(\rho\) starts at zero and is updated by
\(\rho'\equiv(\rho-d)p^{-1}\pmod h\). This inverse exists because
\(h\mid A\) and \(p\nmid A\); at \(h=1\) the residue is always zero.
Simultaneously read the capacity digits by
\((z',m)=\operatorname{divmod}(M+z,p)\), starting at \(z=0\).
Let \(\kappa\) compare the target's low digits with the capacity's
low digits, with a new more significant difference replacing the
old comparison. The total proper sum at height \(k\) is
\(s_0 p^k+M(1+\cdots+p^{k-1})\). Therefore the admissible top
quotients are exactly
\[
0\le v\le s_0+z-\mathbf1_{\kappa>0},\qquad v\equiv\rho\pmod h.
\]
Such a quotient is representable precisely when \(v-i\in P\)
for some \(i\in R\). All four coordinates \((R,\rho,z,\kappa)\)
depend only on the digits read, and determine all subsequent
transitions and tests.

Breadth-first exhaustion from the empty word decides **all**
heights and returns a smallest failing height and actual missing
multiple if there is one. There are at most
\[
3h(C+1)2^{C+1}
\]
states, so checking every height below this bound is sufficient
in principle. In practice one scans the reachable states, not the
potentially enormous proper subset-sum sets at those heights.
For normalized \(a=A/h,\ S=M/h,\ s=S-a,\ d=a-s\), when
\(d=2\) or \(3\) and the odd fresh prime \(p>s+1\), one has
\(C<2h\). At \(d=2\), \(s\) is odd and \(p=s+2=a\) divides
\(A\), so a fresh prime is at least \(s+4\). At \(d=3\),
\(s\) is even and \(p\ge s+3\). In each case
\(2(p-1)>2s+d=S\), yielding the uniform horizon
\(6h^2 4^h\), independent of \(A,p\) at fixed \(h\).

If the graph certifies completeness, every abundant completion
at one further fresh prime power is semiperfect by
[R355](../threehundredfiftyfifth/normalized-terminal-lattice.md)
or by inheritance from a nondeficient intermediate core. Failure
of the lattice is **not** itself evidence that an extension is
weird: it is an exact failure of this stronger coverage property.

## Exact controls

- For \(A=315,h=3\), the test certifies all 37 odd primes in
  \([107,311]\) simultaneously in height, each separately in base.
  Many exceed \(S+1=209\), the earlier bridge's base condition.
  At \(p=313\) the missing multiple 627 occurs already at
  height one and direct divisor bitsets reproduce it.
- At \(A=135,h=15,p=83\), the lattice is complete at heights
  zero and one but misses 30555 at height two. The graph finds
  a shortest failure and literal proper-divisor bitsets reproduce
  it. Thus an isolated first-power completeness test does not
  suffice without an additional transfer argument.
- At \(A=315,h=3,p=223,q=107\), the exact graph at 223 proves
  completeness at all heights despite \(p>S+1\).
  The actual two-escape control \(N=7516215\) is strictly
  primitive abundant with excess 63378, and the literal
  representation uses only proper divisors of \(315\cdot223\).
  The older bridge may also handle this control by starting at
  107; the point here is exact verification in the 223 direction.

Run [the graph](carry_lattice.py) and
[the additional controls](carry_extra_controls.py) beside each other.
Director derived the lattice residue state, height bound and
examples from the existing carry method. First Abundance audited
the transition, cap, residue and shortest-height proof and
identified the prime precondition, which the callable validates.
