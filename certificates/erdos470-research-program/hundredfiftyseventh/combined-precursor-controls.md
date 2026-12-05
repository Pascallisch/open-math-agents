# Compatible exact square equation, quotient parity and output residues

Consider the exact precursor \(A V-B\sigma(V)=1\), with \(A=8633,\ B=8064\), \(V=r^a Z^2\) and \(R=\sigma(r^a)\). Its two auxiliary requirements are
\[
AZ^2=r+kR,\qquad \sigma(Z^2)=(r-1+kr^a)/B.
\]
The first is an exact integer identity. The second has distinct requirements: integrality and parity of the right side, residue constraints on the actual divisor sum, split signs at every actual odd output prime, and exact equality.

## A general CRT lifting rule

Fix \(r\equiv17\bmod24\), \(r\) square modulo 7 and coprime to the seed 906465, and \(a\) odd. Suppose \(Ar\) is a unit square modulo every odd prime dividing \(R\). Define
\[
k_0=(B+1-r)r^{-a}\pmod{2B}.
\]
Then the congruence \(A z^2\equiv r+k_0 R\bmod 2BR\) has a solution \(z\) coprime to \(2BR\). At every odd prime dividing \(R\), the assumed unit square modulo that prime lifts by the simple-root rule to every required power. At an odd prime of \(2B\) not dividing \(R\), the identity
\[
r^a(r+k_0 R)\equiv r^{a+1}+(1-r)R=1\bmod B
\]
makes the right-hand square class that of \((A r^a)^{-1}\). This is a square modulo 3 and 7 by the assumed classes, and lifts. At 2, \(r\equiv1\bmod8\), \(k_0\equiv0\bmod8\) and \(A\equiv1\bmod8\), so the target unit is \(1\bmod8\) and hence a square modulo the needed power. Combine by CRT.

For any fixed \(s\) coprime to \(2BR\), the progression \(q\equiv z/s\bmod 2BR\) is reduced. Additional reduced progressions at coprime moduli can be imposed, and Dirichlet gives infinitely many prime \(q\). For large such \(q\), \(Z=sq\) gives an integral positive \(k\), with \(k\equiv k_0\bmod 2B\). The required value \((r-1+kr^a)/B\) is then an odd integer. This theorem does not predict the actual value or factorization of \(\sigma(Z^2)\).

## The simultaneous control at \(r=9473,\ a=5,\ Z=41q\)

Team Existence produced a certified initial square-identity and factorwise output-clean control with \(q_0=1437488828916334639166987\), matching quotient parity and \(V\bmod B\). Its actual \(\sigma(V)\) was \(58\bmod89\) and \(6\bmod97\), not the required \(28,82\). The director retained \(q_0\bmod 2BR\), then imposed \(q=35\bmod89\), \(q=17\bmod97\), and \(q=1\bmod r,41,5\). Those moduli are pairwise coprime to \(2BR\) and to each other. The resulting progression is
\[
q\equiv3657373007310115109179072667911691
    \pmod {20628478106013651848863660439216640}.
\]
For every sufficiently large prime \(q\) in it, the square equation and the quotient integrality/parity pass, \(V=5513\bmod B\), actual \(\sigma(V)=28\bmod89,\ 82\bmod97\), and \(\gcd(V,\sigma(V))=1\). The last claim follows from \(q\) fresh to the fixed part and its divisor sum, and \(\sigma(q^2)\equiv3\bmod r,41\). The known fixed part \(r^5\cdot41^2\) itself is coprime to its divisor sum. Also \(\Phi_3(q)=q^2+q+1\) has **aggregate** sign \(+1\): its Legendre signs at \(89,97,r\) are \(-1,+1,-1\), and all three primes are \(1\bmod4\). This aggregate calculation alone does not force every factor of \(\Phi_3(q)\) to have positive sign.

At progression step \(332\), the director found
\[
q=6852312104203842528931914338487836171,\qquad
\Phi_3(q)=46954181173418492072661805403624064043619020451176024393869738064223777413.
\]
The integer-only replay certifies both primes, so for this one actual control **all** the specified conditions hold simultaneously, including every actual odd-output character. Exact equality still fails. In fact for the entire fixed-base family with \(h=9473^5\cdot41^2,\ Y=B\sigma(h)\), the exact residual at \(V=h q^2\) is
\[
( A h-Y )q^2-Y(q+1)-1.
\]
The leading coefficient is positive and this expression is already positive at 31 and increasing thereafter, by exact arithmetic. Thus no prime \(q\) from the displayed progression is an exact solution. The control tells us precisely what the local filters still miss.

Director CRT synthesis and simultaneous control, built on Team Existence's independently certified root and earlier numerator-residue control. This is not an odd weird number or a precursor solution. [Team control and verification](m6-square-clean-strong.md) · [Combined integer replay](check-combined-precursor.py)
