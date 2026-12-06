# Ordered two-powered excess-six cases and a three-power freeze

The numerical target is an odd integer of excess six with 5 absent, equivalently an odd weird integer of excess six. Every proper divisor of such an abundant input is deficient by the earlier [strict primitivity reduction](../threehundredtwentieth/fixed-excess-primitive-split.md). We take three marked prime bases \(p<q<r\), fresh to an odd square core \(m^2\). This report's powered exponents are odd and at least three.

## 1. The exact pair endpoint after a fixed core

Let the last two blocks of an odd deficient core \(B\) be \(q^b r^a\), with fresh odd \(q<r\), odd \(a,b\ge3\), and \(X=q^b\). Write \(S=\sigma(B)\), \(d=2B-S>0\), \(A=dq-2B\ne0\), \(K=2B(q-1)\), \(C=S+(q-1)E\), and \(P=1+r+\dots+r^{a-1}\). Require \(D=(AX+S)/(q-1)>0\) and \(D+E>0\). The final powered block gives
\[
 (2BX-Dr)P=D+E,\qquad
 X[(K-Ar)P-A]=SrP+C .
\]
If \(A<0\), deficiency and \(X\ge q^3\) force \(q\) to be the unique integer \(\lfloor2B/d\rfloor\), as in R324, and \(X<S/(-A)\).

For \(A>0\), positivity of \(2BX-Dr\) gives \(r<K/A\). Let \(R\) be the greatest odd integer strictly below that ratio and \(J=K-AR>0\). For \(r<R\), oddness implies \(K-Ar\ge J+2A\). With \(P\ge13\),
\[
 X\le\frac{13SR+|C|}{13J+25A}.
\]
At the only exceptional base \(r=R\), the exact product identity is
\[
 (JX-SR)(JP-A)=ASR+JC .
\]
At any solution both factors are positive, the first from \(2BX-Dr>0\), the second from the preceding exact equation when \(|E|\le S\). The factor product thus shows the function \(X(P)=(SRP+C)/(JP-A)\) is strictly decreasing on \(JP>A\), even if \(C\) is negative. Let \(P_*\) be the first all-one base-\(R\) geometric sum of odd length at least three with \(JP_*>A\). Then \(X\le\lfloor X(P_*)\rfloor\). This checks the exceptional base without factoring the resultant or scanning any other last prime. For positive \(C\), a conservative early filter is \(X\le(2SR+2C/13)/J\) whenever the first allowed sum already satisfies \(JP_3\ge2A\).

At \(E=6\), each interior \(X\) determines \(r=\lfloor2BX/D\rfloor\) uniquely because \(0<(2BX-Dr)/D\le(D+6)/(13D)<1\). Check the terminal height by all-one digits, or at \(R\) recover \(P=(AX+C)/(JX-SR)\). The finite endpoints have no preset height cutoff. Team Existence independently derived the factor-free exceptional branch and supplied a [signed sharp control](existence/saturated-odd-endpoint.md). Team Nonexistence audited the formula, signed side, native products and guarded GMP fallbacks.

## 2. Smallest or middle singleton, complete through \(m\le10^8\)

For \(N=m^2p q^b r^a\) freeze \(B=m^2p\). Ordered saturation gives the first gate \(s_0(p+2)(p+4)>2m^2p(p+3)\) with \(s_0=\sigma(m^2)\). Then \(d(q^2-1)<S(2q+1)\), which gives \(q<2S/d+1\). The [complete compiled run](singleton-first-two-powered.cpp) covers 51,773 negative-side and 188,181,242 positive-side q states at this core bound. It tests 23,141 interior powers, 35,758 exact exceptional menus and 17,365 endpoint heights, with no candidate or open interval. All six wide windows were checked over their odd-integer superset. [Output](two-powered-1e8.out)

For \(N=m^2p^a q r^b\), let \(s_0=\sigma(m^2)\), \(d_0=2m^2-s_0\), and \(A_0=d_0p-2m^2\). The first gate is \(s_0p(p+4)>2m^2(p-1)(p+2)\). If \(A_0<0\) the unique base \(p=\lfloor2m^2/d_0\rfloor\) and finite power \(X<s_0/(-A_0)\) permit the R323 ordered singleton-plus-power inverse after freezing \(X\). If \(A_0>0\), the singleton \(q\) is strictly below \(2s_0p/A_0\) and above the pole of \(m^2p^3\), since the prefix abundancy ratio increases with \(X\). Freeze \(q\) into \(B'=m^2q\), apply the fixed-core pair method to the powered \(p,r\), and require \(r>q\), not only \(r>p\). Team Existence independently checked the cutoff, transfer to an arbitrary core and strict order. The [complete compiled run](middle-singleton-two-powered.cpp) covers 459,936,897 singleton q positions, 49,923,672 interior power tests and 19,868,038 exceptional power tests, including all 21 wide q windows. No candidate or open interval. [Output](middle-singleton-1e8.out)

## 3. Largest singleton: two earlier powers and a final linear equation

For fixed fresh \(p<q\) after \(B\), write \(X=p^a,Y=q^b,\ \alpha=(p-1)(q-1),\ K=2B\alpha,\ G=K-Spq\), \(C=SpX+SqY-S\). Here \(S=\sigma(B)\), and \(G\ne0\) by reducing mod \(q\). The proper-prefix deficiency is \(\alpha D=GXY+C\).

If \(G<0\), \(D>0\) gives \(X<2Sq/(-G)\) or \(Y<2Sp/(-G)\). If \(G>0\) and positive excess \(E\), singleton \(r\) satisfies
\[
r+1=\frac{KXY-\alpha E}{GXY+C}< K/G.
\]
Set \(R\) to the greatest even integer strictly below \(K/G\) and \(k=K-GR>0\). Thus
\[
kXY\le RSpX+RSqY+W,\quad W=\max(0,\alpha E-RS).
\]
Divide by \(XY\), and use \(X\ge p^3,Y\ge q^3\). One of the two terms must account for at least half \(k\), so one of the two powered heights is explicitly bounded. In implementation, if \(k>\lceil RSp/q^3\rceil\), one can bound \(X\) alone by \((RSq+\lceil W/q^3\rceil)/(k-\lceil RSp/q^3\rceil)\), and symmetrically for \(Y\). Floor any rational upper bound at the final step. Once one power is fixed, the other has the R324 exact middle-power/last-singleton inverse regardless of which was fixed. No scan of \(r\) is required.

For the numerical case \(N=m^2p^a q^b r\), let \(A_0,d_0,s_0\) have their earlier meanings. The first gate is \(s_0p(p+2)(p+5)>2m^2(p-1)(p+1)(p+4)\) by order and saturation. If \(A_0<0\), use the unique first floor and cap its height, then use the R324 bound for q. If \(A_0>0\), \(q\) is above the first \(p^3\) pole and satisfies \(q<2s_0p/A_0+1/2\). Apply the two exact arms above. Team Nonexistence audited the two signs, the finite branch after fixing either power and the endpoint scope.

The [full largest-singleton run](singleton-last-two-powered.cpp) through \(m\le10^8\) checks 463,134,266 q positions including 21 wide intervals, and then 1,363,512 last geometric heights across the frozen branches. The native cap is guarded by exact GMP when needed. The run found no candidate and left no open interval. [Output](singleton-last-1e8.out)

Combining these three runs with [R323](../threehundredtwentythird/ordered-excess-six.md) and [R324](../threehundredtwentyfourth/smaller-powered-endpoints.md) gives the bounded but complete statement: **an odd weird integer of excess six with exactly three primes of odd exponent and remaining square factor \(m^2\), \(m\le10^8\), must have exponent at least three at all three of those primes**. A larger square core, the case of three repeated markings, other excesses, and the unrestricted question are open.

## 4. A portable freeze with all three bases powered

Suppose now \(B p^a q^b r^c\), for fixed \(B,p,q\), deficient \(Bp^aq^b\), fresh \(p<q<r\), odd \(a,b,c\ge3\), and \(E>0\). Use \(X,Y,\alpha,K,G,C\) as above and \(P=1+r+\dots+r^{c-1}\). The exact identity is
\[
 XY[(K-Gr)P-G]=C(rP+1)+\alpha E .
\]
When \(G<0\) the same proper-deficiency split bounds one early power. If \(G>0\), the final positive remainder implies \(r<K/G\). Let \(R\) be the greatest odd integer less than \(K/G\) and \(k=K-GR>0\).

* For \(r<R\), use \(r\le R-2\), \(P\ge13\), divide by \(P\) and multiply by 13. This gives
  \[
  (13k+25G)XY\le(13R+1)(SpX+SqY)+\alpha E .
  \]
* For \(r=R\), the actual \(P\) satisfies \(kP>G\) by positivity. Fix the first odd-length all-one sum \(P_*\), length at least three, with \(kP_*>G\). After dividing by \(P\) and multiplying by \(P_*\), monotonic upper/lower replacements give
  \[
  (kP_*-G)XY\le(RP_*+1)(SpX+SqY)+\alpha E .
  \]

In both arms all constants depend only on \(B,p,q,E\), not the last base or height. Dividing by \(XY\) caps at least one early geometric power by the same two-arm argument as for the singleton. Thus the final prime does not have to be scanned before a finite early-height freeze. This applies at arbitrary fixed core rank but does not give a global bound on all \(B,p,q\). Team Nonexistence independently audited the proof. The three-powered family has not been traversed under this new lemma.

The director's independent exact controls check 21 actual signed pair cases, 9,620 actual positive-excess final-singleton cases and 37,877 actual positive-excess three-powered cases, covering all three arms of the last freeze. A distinct Python script reconstructs all **48** wider windows across the three numerical runs from their exact integer endpoints. [Signed pair controls](signed-pairs.out) · [Singleton controls](singleton-last-controls.out) · [Three-powered controls](three-powered-controls.out) · [Wide endpoint reconstruction](wide-endpoints.out)
