# Exact scale restrictions for the singleton cubic supplier at excess four

Consider an odd weird number of excess four of the form \(N=qCp^e\), where \(q\) is the unique odd-exponent prime and is a singleton, \(C\) is a square, and the distinct prime \(p\) supplies a factor three to the divisor sum. In particular \(p\equiv1\pmod3\), \(e\equiv2\pmod6\), and \(p,q\) are fresh to \(C\). At least one such \(p\) exists by [R224](../twohundredtwentyfourth/excess-four-cubic-supplier.md). Set

\[
S=\sigma(C),\quad D=2C-S,\quad t=Dp-2C,\quad U=p^e,\quad \delta=2CU-\sigma(CU).
\]

The singleton equation implies \(\delta(q+1)=2CU-4>0\). Thus \(CU\), and also \(C\), are deficient. As \(C\) is an odd square, both \(D\) and \(t\) are odd, so \(t\ne0\). Using \((p-1)\sigma(p^e)=pU-1\) gives

\[
(p-1)\delta=tU+S.
\]

Consequently a fixed \(C,p,e\) gives one exact \(q\) candidate. We record what the sign of \(t\) forces without bounding \(C\)'s rank or exponents. The identity also transfers the fixed-prefix elimination in [the earlier excess-42 work](../hundredthirtyfifth/e42-singleton-prefix.md): since \(\delta\mid CU-2\), eliminating \(U\) gives \(\delta\mid CS+2t=2Dp+C(S-4)\). Both identities are necessary; the inversion \((q+1)\delta=2CU-4\) still needs to be checked in a construction.

## Sign and exponent bounds

If \(t<0\), positivity gives \(U<S\) and \(Dp>2C(1-1/U)\). Since \(p\ge5\), this yields

\[
D>\frac{24}{25}(2C)^{1-1/e},
\qquad q+1>(p-1)U.
\]

For the last inequality, substitute \(\delta=(tU+S)/(p-1)\) and observe \(2CU-4-U(tU+S)=DU-tU^2-4>0\). Thus the negative sign forces a marked supplier below the threshold \(2C/D\), but an odd singleton larger than \((p-1)p^e-1\).

If \(t>0\), the even integer \(w=2C(p-1)-t(q+1)\) satisfies

\[
wU=S(q+1)+4(p-1)>0 .
\]

In particular \(w\ge2\) and \(q+1<2C(p-1)/t<Dp(p-1)/t\). As \(4(p-1)\le U\), the equality gives \(t p^{e-1}<2CS<4C^2\). Thus, on this sign, \(e\ge8\) implies \(p^7<4C^2\) and \(D^7>32C^5\), using \(Dp>2C\). The bound from the negative sign is stronger than \(D^7>32C^5\) for \(e\ge8\): raising the displayed negative bound to the seventh power gives a factor \((24/25)^7 2^{49/8}>32\) and a power \(C^{49/8}\).

In particular, **whenever \(D\le\sqrt C\), every marked cubic supplier has \(e=2\) and positive \(t\)**. This bound is on the particular square \(C\) obtained by removing that supplier. No such upper bound on \(D\) is known to hold for every candidate.

## The quadratic pole cannot stay bounded

At \(e=2\) the exact deficiency becomes \(\delta=t(p+1)+D\). Necessarily \(\delta\mid(Dp-t)p^2-4\), so by reducing \(tp\) modulo \(\delta\) we get

\[
\delta \mid R_{D,t}=(t^2+Dt+D^2)(t+D)^2+4t^3.
\]

In the positive-sign branch this integer is positive. Since \(\delta>tp\), the inequalities \(R_{D,t}\le16t^4\) for \(t\ge D\) and \(R_{D,t}\le16D^4\) for \(0<t<D\) prove

\[
t\ge D\Longrightarrow p<16t^3,\qquad
0<t<D\Longrightarrow p<16D^4 .
\]

At fixed \(D\) this enforces \(t\gg_D p^{1/3}\) for large \(C\), since \(p>2C/D\). The inversion also gives \(q\ll_D C^{5/3}\): when \(t<C\), one has \(p<3C/D\) and \(q+1<2Cp/t\ll_D C p^{2/3}\); when \(t\ge C\), directly \(p\le3t/D\) and \(q+1<6C/D\). This removes the arbitrarily close positive side of the pole \(p=2C/D\) at fixed deficiency without bounding the number of unmarked primes. Here \(3\mid t\) holds exactly when \(3\mid S\), by \(p\equiv1\pmod3\), and hence exactly when a second cubic supplier occurs in \(C\).

The elementary inversion was developed in [R223](../twohundredtwentythird/excess-four-paired-characters.md) and rederived by Team Existence, which identified split-prime conditions on the deficiency. The director derived the sign, exponent and variable-prefix resultant bounds. Team Nonexistence independently checked the signs, the parity saving in \(w\), both resultant bounds and the fixed-\(D\) height estimate. The [arithmetic replay](check-pole.py) checks both sign branches on exact deficient squares and the congruence/elimination identities separately from the analytic implications. This does not force \(D\le\sqrt C\), eliminate the surviving squares, or construct a witness.
