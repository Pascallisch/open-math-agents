# Effective exact-excess classification of a fixed core with a fresh Mersenne tail

Fix an odd positive core \(H\), and a positive integer excess \(E\). Consider \(N=HT\), where \(T\) is a product of arbitrary many **distinct fresh Mersenne primes**, each to exponent one. No cutoff on their lengths, rank or size is imposed.

For nonempty \(T\), all exact solutions of \(\sigma(N)-2N=E\) can be effectively enumerated, except for one explicitly recognized case: if \(H\) is perfect and \(E=2H\), the exact solutions are all permitted singleton tails. Each of those numbers is semiperfect. In particular for any fixed deficient \(H\), the whole exact-excess question for these tails has a finite decision procedure. This extends the [previous excess-two Mersenne discussion](../seventeenth/forced-mersenne.md) to arbitrary fixed positive excess, without claiming that the binary-shift technique is new.

## Binary normalization

Write \(\sigma(H)=2^b S\) with \(S\) odd. If the chosen primes are \(p_i=2^{j_i}-1\), their lengths \(j_i\) are prime and at least two. Let \(L=\sum j_i\). By freshness and the singleton heights,
\[
\sigma(HT)=S2^{b+L}.
\]
A nonempty solution has \(E\equiv2\pmod4\), since \(b+L\ge2\) and \(HT\) is odd. Write \(E=2m\), \(m>0\) odd, and put \(J=L+b-1\ge1\). The exact equation is
\[
HT=S2^J-m .
\]
The empty tail \(T=1\) is tested directly and is not subject to the preceding parity restriction.

## Off the equality of odd parts

Suppose \(m\ne S\). Take any tail prime \(p=2^j-1>m\). Reduce \(J\) modulo \(j\) to get \(r\in[0,j-1]\). Since \(p\mid HT\), there is an integer \(k\) with
\[
S2^r-m=k(2^j-1),\qquad 0\le k<S.
\]
For the lower bound the left side is greater than \(-p\), and for the upper bound \(2^r\le2^{j-1}<p\). Also \(2^r\mid m-k\), and \(m=k\) is impossible: it would give \(S2^r=m2^j\) with odd \(S,m\) and \(r<j\). Hence \(2^r\le|m-k|<m+S\). Therefore every such \(p\) is a prime divisor of a member of the finite nonzero list
\[
S2^r-m\qquad (r\ge0,\ 2^r\le m+S).
\]
No member vanishes, since oddness would force \(r=0\) and \(S=m\). In particular all possible tail primes are at most \(S(S+m)\). More efficiently, factor the displayed list and add the finitely many Mersenne primes up to \(m\); filter by freshness, test subsets in this finite menu, and compute the exact divisor-sum identity. This is a certificate independent of any bound on the number of input primes.

## Equality of odd parts

Suppose \(m=S\). Then
\[
HT=S(2^J-1).
\]
Bang–Zsigmondy supplies a primitive prime divisor \(r\) of \(2^J-1\) with \(\operatorname{ord}_r(2)=J\), except for \(J=1,6\). These two exceptions are put in the exact menu. If a primitive divisor is not a factor of \(H\), it is one of the selected primes in \(T\), so it equals \(2^j-1\) with order exactly \(j\), hence \(j=J\). Now \(J=L+b-1\). If the tail has any other prime, \(L\ge J+2\), contradicting \(b\ge0\). Thus \(T=2^J-1\) is a singleton, \(L=J\), \(b=1\), and cancellation gives \(H=S\). This makes \(H\) perfect and \(E=2H\).

If \(H\) is not perfect, the only possible values of \(J\) are therefore
\[
\{1,6\}\cup\{\operatorname{ord}_r(2):r\text{ prime},\ r\mid H\}.
\]
For each \(J\), compute the sole possible \(T=S(2^J-1)/H\) and test integrality, positivity, freshness and squarefree Mersenne support, and \(J=b-1+\sum j_i\). This does not require estimating how many Mersenne primes exist. If \(H\) is perfect and \(E=2H\), then the original equality is directly \(\sigma(T)-T=1\), precisely a prime \(T\) among the nonempty tails. Those results are semiperfect by scaling the proper-divisor representation of the perfect core, or by the excess certificate consisting of all divisors of \(H\) in \(N\).

## Exact controls and caveat

The [integer replay](check-general-mersenne-tail.py) compares the finite menus with direct products for small fixed cores and targets. The control \((H,T,E)=(1275,7,6)\) is off the equality of odd parts and has a tail prime larger than \(E/2\). The resonance control \((135,7,30)\) realizes the exception \(J=6\). The resonance control \((585,7,546)\) realizes \(J=4\), with primitive prime 5 already in the core. All are semiperfect. These examples disallow dropping either the exception or the core-order list.

The theorem is for a **fixed** core and actual fixed excess, not for arbitrary non-Mersenne singleton blocks or moving cores without a separate bound. It may be combined with an independently bounded menu of non-Mersenne blocks to finish a Mersenne-only remainder at exact \(E\). It does not assert a solution of the general odd weird problem.

Director's exact generalization and finite replay. [Team Nonexistence independently checked](general-mersenne-tail-audit.md) the two branches, Zsigmondy exceptions, the perfect-core case and the separate empty-tail test.
