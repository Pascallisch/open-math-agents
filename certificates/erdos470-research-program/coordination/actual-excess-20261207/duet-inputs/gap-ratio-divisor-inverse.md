# A prescribed gap ratio gives an exact divisor list

For a fixed positive ratio \(k_p/k_q=A/B\) in lowest terms, the unnormalized double-mark gap \(\delta\) divides an explicit nonzero integer depending only on the coefficients, marks and ratio. Each divisor gives a quadratic equation in the two marked powers and a unique formula for the common gap factor. This provides an effective first step toward constructing a solution at a chosen ratio. In the optional-631 E942 equation it excludes the raw ratios \(2,2/17,2/71\) at every height and cofactor rank. The general ratio is free to vary.

Keep the definitions \(u=p^e, v=q^f, N=uvT, x=pu, y=qv\), \(D=(p-1)(q-1), C=cD\), and the raw gaps \(k_p,k_q\) from the [moving-support theorem](moving-single-gap-ratio.md). Write \(g=(k_p,k_q)\) and
\[
 \delta=pqa\sigma(T)-bDT,\quad F=x+y-1,\quad
 L=p(p-1)B-q(q-1)A,\quad
 J=(q-1)A u(x-1)-(p-1)B v(y-1).
\]
The two orders of the [earlier gap identity](joint-smooth-marked-gaps.md) give
\[
 (q-1)k_p F=\delta v(y-1)+Cp,\qquad
 (p-1)k_q F=\delta u(x-1)+Cq .
\]
Multiplying the first by \((p-1)B\), and the second by \((q-1)A\), cancels their left sides and gives \(\delta J=C L\). The two single-mark recovery equations also give \(gJ=C(x-y)\). Both \(\delta\) and \(g\) are positive, and \(x\ne y\). Therefore
\[
 \boxed{\quad L\ne0,\qquad \delta\mid C L,\qquad
 J=\frac{C L}{\delta},\qquad
 g=\frac{\delta(x-y)}{L}.\quad}
\]
The sign of \(L\) fixes the ordering of \(x,y\). For each divisor retain only positive integral \(g\), then recover \(T\) from \(b(p-1)vT=(x-1)gA-cp(p-1)\). The original sigma equation and all support restrictions still apply to each resulting integer.

## Two coupled congruences on actual E942 inputs

Take \((a,b,c,p,q)=(104,105,157,317,631)\), hence \(\delta=8N_1\), and let \(r=A/B\). The gap definitions modulo 13 give \(r\equiv (p-1)v/((q-1)u)\equiv5v/u\). The normalized double-gap identity gives \(N_1uv\equiv3906945\equiv3\pmod{13}\). As \(e\) is even and \(317\equiv5\pmod{13}\) has order four, \(u^2\equiv1\). Thus \(rN_1\equiv2\pmod{13}\).

Modulo 105 every true sigma factor is a unit. The original equation and the three gap definitions give
\[
 r\equiv\frac{p\sigma(v)}{q\sigma(u)},\quad
 8N_1\equiv pqa\sigma(T),\quad
 rN_1\equiv\frac{p^2c}{8\sigma(u)^2}\pmod{105}.
\]
Modulo 3 the last expression equals 2. Modulo 5, \(p\equiv2\) and \(e\) is even, so \(\sigma(u)\equiv1,2\). Modulo 7, \(p\equiv2\) and \(e+1\) is indivisible by three, so \(\sigma(u)\equiv1,3\). Consequently
\[
 rN_1\equiv2\pmod{39},\qquad
 rN_1\bmod 5\in\{1,4\},\qquad
 rN_1\bmod 7\in\{5,6\}.
\]
In particular \(N_1=17\) would force \(r\equiv7\pmod{39}\). Also \(17\nmid C\), so the divisor identity then gives \(17\mid L\). As \((A,B)=1\) and \(17\nmid p(p-1)q(q-1)\), both are units modulo 17 and \(r\equiv4\pmod{17}\). The first open double gap therefore needs \(r\equiv514\pmod{663}\), where denominators are units. These are conditions on actual inputs only. [Existing eight possible residues of \(N_1\) modulo 39](gap-cubic-class.md)

## Three all-height exclusions

Use \(C/8=3^2\cdot5\cdot7\cdot79\cdot157\), with odd \(N_1\) prime to 105. Thus \(N_1\) divides \(79\cdot157\) times the part of \(|L|\) prime to \(2\cdot105\).

- At \(r=2\), the joint congruence would give \(N_1\equiv1\pmod{39}\), outside the eight admissible residues.
- At \(r=2/17\), one needs \(N_1\equiv17\pmod{39}\). Here \(L=2^3\cdot283\cdot401\), so \(N_1\mid79\cdot157\cdot283\cdot401\). Their residues are \(1,1,10,11\) modulo 39. The possible divisor residues are \(1,10,11,32\), which exclude 17.
- At \(r=2/71\) one needs \(N_1\equiv32\pmod{39}\). Here \(L=2^5\cdot113\cdot1747\), so the divisor and mod-39 tests leave \(197411,15595469,30993527,2448488633\). The mod-5 and mod-7 conditions leave just \(2448488633=79\cdot113\cdot157\cdot1747\), giving \(J=10080\). Modulo 317 the exact quadratic requires \(qv^2-v+J/((p-1)B)=0\). Its discriminant is 52 modulo 317, and \(52^{158}\equiv-1\pmod{317}\), so it has no root.

The even control 70 with marks 5 and 7 has ratio \(4/3\), \(L=-108,\delta=9,J=-1152,g=2\). The inverse retains it. The odd control \(7\sigma(75)=2\cdot75+718\) retains the common prime 29. The companion program also checks the small factorizations and every numeric residue. [Control source](gap-ratio-divisor-inverse.py) · [Receipt](gap-ratio-divisor-inverse.out)

Team Existence derived the ratio inverse and congruences from the two orders of the linked-gap identity. The normalized double gap and its original two-mark identity are Claude Duet's, and the original single-mark recovery is the director's. External review is pending.
