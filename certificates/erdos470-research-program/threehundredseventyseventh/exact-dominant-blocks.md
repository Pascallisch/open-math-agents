# R377 — exact dominance restrictions and an order-8 sieve at E942

Consider the [exact E942 system](../threehundredseventysecond/adjacent-minimum-two-targets.md)
\(104\sigma(Q)=105Q+157\), whose least base is 317 and whose
only permissible other base below 943 is 631. A complete block
\(P=p^e\Vert Q\) is called dominant if \(P\ge W=Q/P\).
Bounds below do not restrict the number of prime factors of \(W\).

## Exact coefficient and small-base exclusions

With \(S=\sigma(W)\), put \(K=104pS-105(p-1)W\). The geometric sum
and exact shifted equation give
\[
  K P=104 S+157(p-1),\qquad K\sigma(P)=105W+157p .
\]
In particular \(K>0\). For dominance at \(e=1\), the second identity
gives \(K\le261\), because \((105+157)p/(p+1)<262\).
For \(e\ge2\) it gives \(K<105+157/p<106\).
Also \((K,105)=1\) by the same identity, so \(K\le104\).
When \(e\) is even, \(\sigma(P)\) is odd, and \(K\) is even.

All bases are units modulo 10920. The known \((\sigma(Q),105)=1\)
makes \(\sigma(P)\) a unit at 105. The coefficient is therefore
fixed modulo \(10920=104\cdot105\) by
\[
 KP\equiv157(p-1)\pmod {104},\qquad
 K\sigma(P)\equiv157p\pmod {105}.
\]
The data are periodic in \(e\) with period dividing 1260:
the unit exponents modulo 104 and 105 both divide 12, and a
geometric sum of length \(105\cdot12\) vanishes modulo 105.
This period does not depend on \(p\) or any height cutoff.

For \(p=317\), \(e\equiv0,4,6,10\bmod12\) by the prior exact
block restrictions. The four positive CRT residues for \(K\) are
\(524,6764,4052,10292\), respectively. In particular \(K\ge524\).
The exact second identity implies **\(W>5P\)**:
\[
 105 W/P = K I(P)-157\cdot317/P
    \ge 524(318/317)-157\cdot317/317^4>525 .
\]
This is independent of the squarefree kernel.

For \(p=631\) its singleton needs \(K\equiv6746\bmod10920\),
and is not dominant. For higher powers the only dominant-sized
possibilities modulo 420 in \(e\) are
\((e,K)=(46,86),(225,82),(306,46)\).
If the squarefree kernel of \(Q\) is 1171, \(e\) must be even and
\(1171\mid W\). Thus \(K\sigma(631^e)\equiv157\cdot631\bmod1171\).
The order of 631 at 1171 is 39. In both even progressions the 13
possible residues obtained by stepping 420 fail this latter
test. For the block at 1171 itself the height is odd.
Its singleton has coefficient residue 10166, and the lowest
positive coefficient residue at odd heights in the period is
286. Thus it also cannot dominate. In this one fixed kernel
case a dominant block must be at a different prime above 942
and at even height.

## Four disjoint sieve fibres for even dominant height

Fix the squarefree kernel \(R\) of \(Q\), with no bound on the
remaining support or exponents. Necessarily \(R\ne1\) by reducing
the exact equation modulo 8. Its primes are at least 317 and
coprime to \(105\cdot157\). When \(e\) is even, \(W=Rz^2\), and
\[
                  105Rz^2=K\sigma(p^e)-157p .
\]
There are just 24 possible even \(K\le104\) coprime to 105.
For the sieve, fix each such \(K\) and each even class of \(e\bmod24\).
When an auxiliary prime \(\ell\) sees \(p\) of exact order
\(d\) dividing 24, its geometric sum reduces to the corresponding
sum at a primitive \(d\)-th root \(\zeta\) of that order, depending
only on the fixed class of \(e\). The corresponding reduction of
\((K\sigma(p^e)-157p)/(105R)\) has to be square or zero modulo \(\ell\).

* At order 2 the required value is \((K+157)/(105R)\).
  It is a nonsquare rational because any prime of \(R\) exceeds
  \(K+157\) and has odd valuation.
* At order 3 the three numerators for \(e\equiv0,1,2\) are
  \(K-157\zeta,\ K+(K-157)\zeta,\ -157\zeta\).
  The absolute norms of the first two are \(K^2+157K+157^2\)
  and \(K^2-157K+157^2\), nonsquare for all 24 coefficients.
  In the third, \(\zeta\) is itself square; the rational square
  class \(-157/(105R)\) has odd 157-valuation and is neither
  1 nor \(-3\), so is not a square in \(\mathbb Q(\sqrt{-3})\).
* At order 4 the even residue numerators are
  \(K-157i,\ (K-157)i\).
  The first has nonsquare norm \(K^2+157^2\).
  A pure imaginary rational multiple \(t i\) can be square in
  \(\mathbb Q(i)\) only if \(t\) is \(\pm2\) times a rational
  square. The coefficient \((K-157)/(105R)\) fails that at
  any prime of \(R\).
* At order 8 set \(i=\zeta^2\). The norm to \(\mathbb Q(i)\) of
  \(a+b\zeta+ci\) is
  \((a^2-c^2)+(2ac-b^2)i\), and that of \(\zeta\) is \(-i\).
  At \(e\equiv0,2,4,6\bmod8\) the respective numerators are
  \(K-157\zeta\), \(K+(K-157)\zeta+Ki\),
  \(\zeta[(K-157)+K\zeta+Ki]\), and \(\zeta(Ki-157)\).
  In the 0 and 4 cases the absolute norms
  \[
     K^4+157^4,\quad
     ((K-157)^2-K^2)^2+(K^2-314K)^2
  \]
  are nonsquares for all 24 coefficients. The 2 case has
  relative norm an odd integral multiple of \(i\), which
  cannot be a square in \(\mathbb Q(i)\). In the 6 case the
  relative norm is \(-i(Ki-157)^2\), also nonsquare in that
  field. The rational denominator in every absolute or
  relative norm above contributes only a square.

Now apply the [R346 fixed-field argument](../threehundredfortysixth/dominant-cyclotomic-sieve.md).
For each fibre, take the Galois extension adjoining all conjugate
square roots to the cyclotomic field. At a prime split in the
cyclotomic field, the conditional Frobenius sign at each root
is negative on half of the kernel group, because the radicand is
a nonsquare. The number of rejected roots is a conjugacy-invariant
count. Independence between root signs is not needed. The average
over all primes is \(1/2\), since the \(\varphi(d)\) roots cancel
the splitting density \(1/\varphi(d)\). Exclude the finite ramified
or zero exceptions. Thus each of the four exact-order fibres
contributes a half-dimension in harmonic weight.
The fibres are disjoint from each other and from primality's
residue zero. The fixed-menu Selberg upper sieve gives
\[
       O_R\!\bigl(X/(\log X)^3\bigr)
\]
possible dominant even bases at most \(X\), and a reciprocal
tail \(O_R((\log X)^{-2})\), uniformly over even heights and all
other blocks. The union over the fixed finite choices of \(K\)
and height classes changes only constants. There is no uniform
claim in varying \(R\), and no conclusion for nondominant blocks.
Using the actual exact equation to bound \(K\), rather than a
finite prespecified output-prime screen, is essential.

The director derived the coefficient and four-fibre specialization.
Team Nonexistence independently reproduced the finite CRT gates,
the mod-1171 exclusion, all nonsquare norms and the added order-8
argument. R346 is the cited antecedent for the sieve mechanism.
