# Primitive gap shapes constrain the 5→4 terminal at arbitrary width

**Theorem.** In the pinned three-exterior-prime terminal with deficient core \(d(C)=5\), terminal deficiency \(d(Ck)=4\), and exterior exponents \((1,2,2)\), write \(W=p_3-p_1=mB\), where \(m=\gcd(p_2-p_1,p_3-p_1)\) and \(B\) is the primitive gap diameter. Define \(F=5(\sum p_i+4)-18C\) as before. Absolute effective constants in this fixed lane give

\[
W\ll F^3 B^6,\qquad m\ll F^3 B^5,\qquad C\ll F^5 B^{12},\qquad W\gg C^{3/5}B^{-6/5}.
\]

In particular a fixed primitive shape must have spread at least of order \(C^{3/5}\), not merely \(\sqrt C\). The crucial new conclusion is stronger than nonidentity on a fixed ray: the quadratic core reconstruction is never an integer in this terminal, even at a single dilation. This does not exclude all actual terminals, since at wider spreads the reconstruction error may be too large to force exact equality.

## Error estimates with growing variance

The [pinned D=5 proof](../fiftyseventh/terminal.md) has \(C<p_i<2C\). The [variance bound](../nonexistence/singleton-two-squares.md) gives
\[
{5(W-3)^2\over2p_3}<F<{10W^2\over3p_1},\qquad F\equiv27,63\pmod{90}.
\]
Thus \(F\asymp W^2/C\) uniformly for all sufficiently large \(C\); \(F\ge1\) also gives \(W\gg\sqrt C\). If \(W\ge\varepsilon C\), for any fixed small positive \(\varepsilon\), this lower variance gives \(C\ll F\) and all the stated bounds follow (using \(B\ge1\)). It suffices to consider \(W<\varepsilon C\). Choose the absolute \(\varepsilon\) small enough that \(F/W\ll\varepsilon\) and the centered offsets \(x_i=5(p_i-\overline p)+(F-20)/3\) satisfy \(|x_i|/(6C)<1/2\). In particular \(x_i=O(W)\).

Use the same \(P,Q,H\) as in [R213](../twohundredthirteenth/critical-gap-inversion.md). After multiplying the index equation by its original factor \(6^2 C^3/5\), the remainders are bounded as follows: omitting the fifth and higher reciprocal powers in the linear part costs \(O(W^5/C^3)\); omitting the cubic and higher offsets from the quadratic part costs \(O(W^3/C^2)\); the cubic offsets cost \(O(W/C)\); remaining index degrees and the actual signed target cost \(O(1/C)\). The reciprocal denominators are uniformly bounded away from zero in units of \(C\). All four terms are \(O(F^3/W)\) by \(F\asymp W^2/C\) and \(F\ge1\). Hence
\[
FC=P+Q/C+H/C^2+O(F^3/W).
\]

Let \(a=P/F,b=Q/F,c=H/F\) and \(\Delta=C-a\). The size bounds on \(Q,H\) imply \(\Delta=O(W)\) and \(a\asymp C\), upon choosing sufficiently small \(\varepsilon\). In particular \(b/a=O(W)\), \(c/a^2=O(F)\), \(\Delta/a=O(F/W)\). Substitute
\[
b/C=b/a-(b/a^2)\Delta+O(F^2/W),\qquad c/C^2=c/a^2+O(F^2/W).
\]
The first estimate uses \((b/a)(\Delta/a)^2=O(F^2/W)\). First \(\Delta=b/a+O(F)\), and then replacing \(\Delta\) by \(b/a\) in the linear correction loses only \(O(F^2/W)\). Therefore the same rational center \(\mathcal C=a+b/a+c/a^2-b^2/a^3\) now has error \(O(F^2/W)\), without assuming bounded \(F\).

Take its polynomial part with \(F\) held symbolically fixed. To check uniformity, use the variable \(W\) and centered shape of span one. In that variable \(P=P_2W^2+P_1W+P_0\), with \(P_2\) bounded above and away from zero, \(P_1=O(1)\), and \(P_0=O(F^2)\); the centered sum zero is what removes a term of size \(F\) from \(P_1\). Also \(Q_j=O(F^{3-j})\) and \(H_j=O(F^{4-j})\). With \(F/W\) uniformly small,
\[
{1\over P}={1\over P_2W^2}\left(1-{P_1\over P_2 W}+O(F^2/W^2)\right).
\]
Consequently the linear-plus-constant part of \(Q/P\) differs by \(O(F^2/W)\), and the constant parts of \(FH/P^2\) and \(FQ^2/P^3\) each differ by the same amount. Their polynomial part is exactly the \(C_*(5m)\) from [R217](../twohundredseventeenth/five-adic-ray-obstruction.md). This proves the key estimate
\[
|C-C_*(5m)|\ll F^2/W.
\tag{1}
\]

## A 3-adic obstruction to the reconstructed core being integral

Write \(S=\sum p_i\), let \(\pi\) be the singleton, and use the actual centered coordinates \(z_i=p_i-S/3\). Put \(V'=\sum z_i^2, U'=\sum z_i^3, s'=\pi-S/3\). These are the values obtained by replacing the primitive coordinates by \(m\) times themselves, so the reconstructed core is evaluated at \(n=5\) in these coordinates. Since \(9\mid F\), the exact equation defining \(F\) gives \(S\equiv5\pmod9\). In particular every \(z_i\) has 3-adic valuation \(-1\). Also
\[
V'=\sum p_i^2-S^2/3,\qquad U'=3z_1z_2z_3,
\]
so their valuations are respectively \(-1,-2\), and that of \(s'\) is \(-1\). Using the explicit R217 coefficients with \(v_3(F)\ge2\), all terms of \(F C_*(5m)\) apart from the following three are 3-integral:
\[
F C_*(5m) = {25V'\over6}+{25s'\over3}-{125\over9} + \text{a rational integral at three}.
\]
For clarity, the terms removed here are \(-5F U'/(6V')\), \(25F/12\), \(-F^2/36\), \(-5F(s')^2/(2V')\), \(5F U's'/(3(V')^2)\), and \(-F^2(U')^2/(6(V')^3)\); the valuations above bound each below by zero. Thus
\[
9F C_*(5m)\equiv25\left({3\over2}\sum p_i^2-{S^2\over2}+3\pi-S-5\right)\pmod9.
\]
All the primes exceed three, so their squares sum to zero modulo three. At \(S\equiv5\pmod9\), the rest inside the bracket is \(3\pi\pmod9\), which is three since \(\pi\equiv1\pmod3\). Therefore \(9F C_*(5m)\equiv3\pmod9\), in contradiction to integrality of \(C_*(5m)\). This argument needed neither the highest-degree terminal coefficient nor its mod-625 nonidentity.

## From nonintegrality to wider spread

In primitive centered coordinates the denominator of the reconstructed core polynomial is \(O(F B^6)\) by the explicit R217 coefficients. At the integer dilation \(m\) a noninteger value differs from the true integer \(C\) by at least a constant times \(1/(F B^6)\). Combining with (1) forces \(W\ll F^3B^6\). Since \(W=mB\), this also gives the stated bound on \(m\). The variance estimate \(W^2\asymp FC\) then gives \(C\ll F^5B^{12}\); equivalently substituting \(F\ll W^2/C\) yields \(W\gg C^{3/5}B^{-6/5}\). The initially bounded range of cores is absorbed in the constants, as is the range \(W\ge\varepsilon C\) handled at the start.

The director derived the uniform growing-variance remainder and identified the 3-adic obstruction. Team Nonexistence independently audited the wide split, expansion, coefficient valuations, denominator and width deduction. The [exact replay](check-nonintegrality.py) compares the two rational formulas and confirms residue three modulo nine in 3,160 arithmetic controls. They are not examples of true terminal equations. Earlier exponent and scalar variance results are credited in their linked proofs.
