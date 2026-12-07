# R376 — strict primitive controls against finite E942 arithmetic screens

Let \(M\) be any positive integer, \(Y\) any finite cutoff, and
\(k\ge2\). There are odd, strictly primitive abundant, **semiperfect**
integers \(N=315Q\), of arbitrarily large rank, with the following
properties:

- \(Q=H U\), \(H=317^4\cdot1171\), every base of \(U\) exceeds
  \(\max(Y,1171)\), and every exponent of \(U\) is even. In particular
  the squarefree kernel of \(Q\) is the admissible local profile \(1171\)
  of [R373](../threehundredseventythird/e942-reverse-and-norm.md).
- \(104\sigma(Q)-105Q\equiv157\bmod M\), equivalently its actual
  excess \(E(N)\equiv942\bmod 6M\). Its actual excess tends to
  infinity. The profile passes exact-target congruence tests at
  every modulus dividing \(M\), but is not an exact E942 equality.
- \((Q,\sigma(Q))=1\) and \((\sigma(Q),105\cdot157)=1\).
  Every odd prime at most \(Y\) in \(\sigma(Q)\) already occurs in
  \(\sigma(H)\) and splits for \(-16485\cdot1171\). All new
  exponent successors are primes above \(Y\), with at least \(k\)
  different values. Thus there is no common prime order across all
  new exponents. In fact \((N,\sigma(N))=3\), as in an exact E942
  candidate.

The estimates below also give \(E(N)/N\asymp(\log N)^{-e}\) with
\(e\) arbitrarily large and fixed in each construction. This is a
barrier to finite local tests, not to a proof using the full output
prime factorization, small **absolute** excess, or an actual
subcollection of divisors.

## Local data and congruence tuning

Write \(S=\sigma(H)\), \(A=104S\), \(B=105H\).
Here \(H=11824803810691,\ S=11872354070852\), with
\[
           S=4\cdot11\cdot293\cdot311\cdot2961121 .
\]
For every modulus \(M\) we can find units \(x,y\) modulo \(M\) so that
\[
                        Ay\equiv Bx^2+157\bmod M .
\]
At each prime \(\ell\mid A\), choose \(y=1\).
Then \((A-157)/B\) is an \(\ell\)-adic unit square. For odd \(\ell\)
its reduction \(-157/B\bmod\ell\) is a nonzero square at each of
\(11,13,293,311,2961121\), checked by the [integer controls](controls.py);
it lifts by the simple-root Hensel argument. At 2 the unit is
\(1\bmod8\): \(A\equiv0,\ B\equiv3,\ -157\equiv3\bmod8\).
Such a unit is a square modulo every power of 2. The two-adic statement
follows by adding \(2^{j-1}\) to an odd root modulo \(2^j\) to adjust
the next bit in its square for \(j\ge3\).
At a prime \(\ell\nmid A\) dividing \(B\) or 157, the right side
is automatically a unit for a unit \(x\), by \((B,157)=1\).
In every other case \(\ell\ge5\) because \(3\mid B\).
At most two unit residues of \(x\) make the right side zero modulo
\(\ell\), so choose another one and obtain \(y\) by inversion of \(A\)
modulo the required power. The Chinese remainder theorem finishes.

Let \(T=M\varphi(M)\); \(M=1\) is the trivial modulus case, or may
be replaced by a multiple. For every unit \(u\bmod M\), a geometric
sum of length \(T\) at \(u\) is zero modulo \(M\), by taking \(M\)
periods of length \(\varphi(M)\). Thus prime \(d\equiv-1\bmod T\) gives
\[
 u^{d-1}\equiv u^{-2},\quad
 1+u+\cdots+u^{d-1}\equiv-u^{-1}\pmod M ,
\]
with no division by \(u-1\) needed. Choose a new prime base
\(q_1\equiv x^{-1}\bmod M\) and let its exponent successor \(d_1\)
be such a prime. Its two block residues are \((x^2,-x)\).
For another base \(q_2\equiv1\bmod M\) choose a prime successor
\(d_2\equiv-y/x\bmod M\), giving \((1,-y/x)\).
Both classes for \(d_i\) are reduced, and Dirichlet gives infinitely
many choices independently of the bases. Take any desired number of
extra fixed neutral blocks with base \(1\bmod M\) and distinct prime
successor \(1\bmod T\). Choose the finitely many fixed bases first,
large enough that multiplication by even their saturation factors
keeps \(I(H)\) below \(L=105/104\), and above the prime factors of \(S\).
Then choose the distinct \(d_i\)'s larger than every fixed base and
\(Y\). Their residues enforce the two tuned products and therefore
the exact E942 congruence. Call the fixed cofactor made so far \(F\).
It has \(I(F)<L\).

To see why small output factors and cross-base gcds are controlled,
let \(q\) be any base with prime successor \(d\). For an output
prime \(\ell\), if \(q\equiv0\bmod\ell\) its sum is 1. If \(q\equiv1\),
an output requires \(\ell=d\). Otherwise an output requires
\(\operatorname{ord}_{\ell}(q)=d\). With \(d>\ell\), both are
impossible. This handles all fixed-base crossings between new
fixed blocks, all old base primes, and all finite tests \(\ell\le Y\).
The fixed bases exceed the prime factors of \(S\), and
\((H,S)=1\). The old odd output factors split for
\(-16485\cdot1171\), which has the same square test as
\(-157/(105H)\). Take all successors also above 157 to ensure
\((\sigma(Q),105\cdot157)=1\), regardless of \(Y\).

## Dense shell, strict first crossing and semiperfection

Choose a further odd prime \(d\equiv1\bmod M\), distinct from the
fixed successors and above all fixed bases, 157 and \(Y\).
Use padding bases \(q\) in the single reduced progression
\[
                     q\equiv1\bmod M,\qquad q\equiv-1\bmod d
\]
at common fixed even height \(e=d-1\).
They are neutral for both tuned residues. No padding base can
divide another padding divisor sum: \(q\ne d\), and
\(d\nmid q-1\). Fixed bases cannot divide padding divisor sums
because \(d\) exceeds them. Conversely choose all padding bases
above the fixed product's divisor sum and above \(d\);
then none can divide a fixed block divisor sum.
Thus all cross-coprimalities follow, including
\((N,\sigma(N))=3\) since \(\sigma(315)=624\) and
\((\sigma(Q),105\cdot157)=1\).

Apply the existing [fixed-progression finite-difference tuning](../literature/rough-primitive-squares.md)
with padding exponent \(e\) and this fixed reduced class.
Its use of the progression is only the prime number theorem
there. Its estimates for the derivative of
\(\log I(q^e)\) and the geometrically disjoint tiers do not require
the particular class \(-1\) modulo the entire modulus.
As in [R277](../twohundredseventyseventh/no-bounded-unitary-core.md),
translate its target, here to the fixed positive \(\log(L/I(F))\).
Choose the individually optional long progression interval's
log-index budget greater than that target. For a scale \(X\)
tending to infinity, the identical tiers have gap at most
\(1/(10X^e)\). They supply an attained choice with
\[
              1/(4X^e)<\log(I(Q)/L)<1/(2X^e).
\]
All padding bases are at most \(X\) and tend uniformly to infinity,
and the selected order-one tier has \(\gg X/\log X\) bases in
\([X/2,3X/4]\). There is no uniformity claim in \(d\) as \(X\) grows.
Every occurrence deletion on padding loses more than \(1/(2X^e)\)
in log index, and a deletion from any fixed block of \(315F\)
loses a fixed positive amount. Since \(I(315)=2/L\), every proper
divisor of \(N=315Q\) is strictly deficient. Here
\(E(N)=6(104\sigma(Q)-105Q)\) is positive and tends to infinity,
and \(E(N)/N\asymp X^{-e}\), with \(\log N\asymp X\) from
the dense tier and the elementary upper bound on \(\sum_{p\le X}\log p\).

Finally, the same dense tier and cofactor fold as in R277 certify
semiperfection at this **actual** excess. Let \(J\) consist of the
selected complete order-one tier blocks and \(K=N/J\).
The [dense-shell interval and fold](../nonexistence/dense-dyadic-divisors.md)
give attainable proper sums \([g,\sigma(K)s(J)-g]\), where
\(g=O(X^3)\) and \(s(J)=\sigma(J)-J\). The fold fits since all
remaining bases are at most \(X\) for large \(X\), and \(s(J)\)
grows faster than any fixed polynomial. The actual \(E(N)\) exceeds
\(g\) and satisfies
\[
        E(N)=\sigma(K)s(J)-J(2K-\sigma(K))
               \le\sigma(K)s(J)-g ,
\]
since \(K\) is a proper, strictly deficient divisor and \(J\ge g\).
Represent the excess and complement. This is why these are
countercontrols to a finite-screen proof, not witness candidates.

The local two-block tuning, coprimality, and the mixed-order
combination are new here. The density/finite-difference and
semiperfection methods are inherited from the Scout, Team
Nonexistence and director work behind the cited papers and R277.

Team Nonexistence independently checked local unit solvability and
the individual square residues, the tuned products, the complete
cross-coprimality, and the translated strict-primitivity and dense
fold arguments. The [exact control receipt](controls.out) contains
255 prime-power tests, two CRT replays at each of two moduli, and
literal prime tuner and padding blocks. Those finite tests verify
the congruence mechanism rather than replacing the asymptotic shell
argument.
