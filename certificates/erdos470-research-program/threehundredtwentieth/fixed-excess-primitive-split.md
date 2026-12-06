# Fixed positive excess: nonprimitive numbers and a finite search by saturation

Write \(\Delta(n)=\sigma(n)-2n\). Call an abundant integer strictly primitive when all of its proper divisors are deficient.

The nonprimitive classification and sharp onset below are independent rederivations, not new priority claims. Pomerance proved the general finiteness result with its regular exception and Cohen's 1983 Table 2 gives the sharp odd onset through 210. The [priority audit](../literature/fixed-excess-nonprimitive-priority.md) gives exact source locations. The published odd-weird search and its predecessor-height application give the substantially larger strict-primitivity range in [R321](../threehundredtwentyfirst/primitive-through-2e14.md).

## Nonprimitive numbers

For each positive integer \(E\), the odd abundant numbers of excess \(E\) with a nondeficient proper divisor are effectively enumerable as a finite set, with exactly the following possible infinite exception. If the odd integer \(A=E/2\) is perfect, include all \(Ap\) for odd primes \(p\nmid A\). This exception is semiperfect, because the sum of the proper divisors of \(A\) is \(A\) and can be scaled by \(p\). No assumption concerning odd perfect numbers enters the classification.

Indeed, monotonicity of the abundancy index under divisibility lets us extend any nondeficient proper divisor of \(N\) to a nondeficient immediate divisor \(D=N/p\). Write \(D=Ap^e\), \(p\nmid A\), and \(s=\sigma(A)\). The prime-power geometric sum gives
\[
E=p\Delta(D)+s,\qquad
(p-1)\Delta(D)=\ell p^e-s,\qquad
\ell=sp-2A(p-1).
\]
In particular \(s\le E\) and \(\ell>0\). There are finitely many odd \(A\) with \(s\le E\) since \(A\le s\), including \(A=1\). If \(A\) is deficient, \(\ell>0\) forces \(p<2A/(2A-s)\). If \(A\) is abundant, \(\Delta(D)\ge\Delta(A)>0\) by the same extension identity, giving \(p\le(E-s)/\Delta(A)\). If \(A\) is perfect and \(e\ge1\), the identity gives \(\Delta(D)\ge s\), whence \(p\le(E-s)/s\). If \(A\) is perfect and \(e=0\), precisely the fresh prime lifts at \(E=s\) occur.

Outside the exception, for each retained fresh \(p\) test the unique power \(p^e\) that can satisfy
\[
p\ell p^e=p s+(p-1)(E-s),\qquad p^e\ge1.
\]
If all arithmetic and primality tests pass, the numbers are genuine because the identities can be reversed. Deduplicate if different immediate divisors give the same number. Consequently at every fixed positive excess there are only finitely many nonprimitive odd weird numbers, all in an effectively computable list of candidates. This does not bound the number of strictly primitive inputs at fixed excess.

### Sharp small-excess threshold

Below or at \(E=138\), every eligible \(A\) is deficient by a literal divisor sum through 138. For a fresh odd \(p\ge3\), the saturation requirement above further imposes \(3s>4A\). With \(s\le138\), this bounds \(A\le103\). The exact divisor check admits 16 pairs \((A,s)\) before primality and freshness. Only three pairs \((A,p)\) survive these last tests. Their first nondeficient intermediate power and resulting excess are:

| \(A\) | \(s\) | \(p\) | smallest \(p^e\) with \(\ell p^e\ge s\) | resulting \(E\) |
|---:|---:|---:|---:|---:|
|35|48|3|27|138|
|45|78|7|49|330|
|63|104|5|25|474|

The only hit through 138 is \(N=2835\), with immediate divisor \(945\), \(\sigma(2835)=5808\), and \(\Delta(945)=30\). It is semiperfect: \(30=9+21\) is a sum of distinct proper divisors of 945, so 945 is semiperfect by complementation and this lifts to \(2835\). Thus **every odd abundant number with excess below 138 is strictly primitive**, and **every odd weird number of excess at most 138 is strictly primitive**. This is not a lower bound on the excess of an odd weird number. No height, size or rank assumption was used.

The director replay [check-minimum.py](check-minimum.py) uses literal divisor sums and the three saturation endpoints, plus a distinct direct divisor sieve through 100,000 as a control only. Team Nonexistence independently verified the structural argument and reproduced the global threshold enumeration.

## Fixed core and fixed exterior count

Fix deficient \(M\) odd, \(E>0\), and an exterior count \(k\). Consider strictly primitive
\[
N=M\prod_{i=1}^k P_i,\qquad P_i=p_i^{a_i},\qquad
p_1<\cdots<p_k,\quad p_i\nmid M,\quad a_i\ge1,
\qquad \Delta(N)=E.
\]
Write \(s=\sigma(M)\) and \(J_j=(s/M)\prod_{i\le j}p_i/(p_i-1)\). For \(j\ge1\) this saturated index never equals 2: cross-multiplication and reduction mod \(p_j\) leaves the nonzero residue \(2M\prod_{i\le j}(p_i-1)\). Since \(J_0<2\) and the final actual index exceeds 2, there is a first \(j\) with \(J_j>2\).

Before that crossing, the next prime \(t=p_i\) must satisfy
\[
J_{i-1}\left(\frac{t}{t-1}\right)^{k-i+1}>2.
\]
This follows by saturating the remaining factors, all with bases at least \(t\). Since \(J_{i-1}<2\), the condition imposes a finite ceiling at each step. Hence there are finitely many first-crossing prime strings to try. This step enumerates primes only, not a Cartesian product of powers.

For a fixed string define
\[
L=s\prod_{i\le j}p_i,\quad D=\prod_{i\le j}(p_i-1),\quad
G=L-2MD>0,\qquad C_i=L/p_i .
\]
The exact excess of the actual prefix \(M\prod_{i\le j}P_i\), after scaling by \(D/\prod_{i\le j}P_i\), equals \(G-L[1-\prod_{i\le j}(1-1/(p_iP_i))]\). The elementary inequality \(1-\prod(1-x_i)\le\sum x_i\) yields:
\[
\begin{array}{ll}
G<\sum_{i\le j}C_i/P_i, & j<k,\\[2pt]
G\le\sum_{i\le j}C_i/P_i+E D/\prod_{i\le j}P_i, & j=k .
\end{array}
\]
The first line uses strict primitivity. In the second line \(ED/\prod P_i\le E(p_1-1)/P_1\), since \(P_i\ge p_i\). In either case at least one power has explicitly bounded size \(P_i\le j C_i'/G\), where \(C_i'=C_i\) except for the possible \(E(p_1-1)\) addition to \(C_1\). Try each such power, freeze its full prime block into the core, and repeat with one fewer exterior prime. When more blocks remain, the new core stays deficient by strict primitivity. For \(k=0\) simply test the fixed integer. When reconstructing retain freshness, any original order or height constraints, the exact excess and the strict deficiency of the immediate divisors. This is a complete finite arithmetic procedure for fixed \(M,k,E\), not a practical universal sweep or a bound uniform as \(M\) or \(k\) varies.

### Application to the three-powered excess-six branch

For a fixed odd square core \(M=m^2\) and exactly three fresh marked prime exponents odd and at least three, the preceding theorem chooses finitely many ways to freeze one power. The remaining pair is again fresh, the resulting core is deficient, and [the R319 endpoint](../threehundrednineteenth/both-powered-endpoint.md) can now be used with its current \(\sigma(M')\) and \(2M'-\sigma(M')\). Its unique last-prime bound uses only positive integer deficiency and \(q^2+q+1>7\), not square parity. Its first-base freshness and pair factorization also remain valid over this possibly nonsquare core. Thus the expensive pair tail need not be treated by two independent power ramps. The sharp threshold above makes strict primitivity automatic here, even for abundant inputs not asserted weird. This gives a finite construction/exclusion procedure at any specified \(m\), not a completed three-powered traversal, and not a rank extension of the R319 numerical zero.

Director derived the classification and first-crossing recursion. Team Nonexistence independently reviewed the integer endpoint, all sign cases, the nonsquare-core pair reuse and the general recursion. Duet owns the separate three-singleton investigation. No general solution of Erdős 470(i) follows.
