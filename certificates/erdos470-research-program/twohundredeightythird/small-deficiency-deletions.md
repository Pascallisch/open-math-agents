# Rigidity of sufficiently small one-block deletions

Let odd \(N\) have exact positive excess \(E=\sigma(N)-2N\), and fix a positive deficiency cap \(D\). A one-block deletion means removing an **entire** \(p^a\parallel N\), leaving unitary \(H=N/p^a\). Among deletions with \(0<\delta_H=2H-\sigma(H)\le D\), every such deletion at sufficiently large \(N\) is a singleton, and at most one is possible. No restriction on the number or heights of all other prime powers is used.

## One repeated block forces an absolute bound

Duet's [checkpoint 41](incoming/duet/claude-duet-2026-12-06T1613Z-progress.md) established the exact identity
\[
 \delta_H\sigma(p^a)=2H\sigma(p^{a-1})-E.
\]
Put \(\delta=\delta_H\), \(A=p^a\), \(t=\sigma(p^{a-1})\), \(F=2H-p\delta\). Since \(\sigma(p^a)=pt+1\), the identity is equivalently
\[
 Ft=\delta+E,\qquad 2H=p\delta+F,\qquad A=(p-1)t+1. \tag{1}
\]
In particular \(F\) is a positive integer. At \(a\ge2\) we have \(p+1\le t\le K:=D+E\). For \(K<4\) such a deletion is impossible. Otherwise
\[
 N=\frac{(p\delta+F)((p-1)t+1)}2
 \le\frac{[D(t-1)+K/t](t-1)^2}{2}
 \le\frac{(K-1)^2[D(K-1)+1]}2.
\]
In the middle bound \(p\le t-1,\ F\le K/t\), so \((p-1)t+1\le(t-1)^2\). The expression increases with \(t\ge1\) because \(D(t-1)^3\) and \(K(t-1)^2/t\) both do.

At \(a=1\) there is instead the exact singleton condition
\[
 \delta=\frac{2H-E}{p+1},\qquad
 \delta\le D\ \Longleftrightarrow\ Dp(p+1)+Ep\ge 2N .
\]
This is the exact form of checkpoint 41's concentration observation; its informal \(p(p+2)\) rearrangement did not hold for general \(D,E\). For an explicit arithmetic control, \(N=1575\), \(p=7\), \(E=74\) and \(\delta=D=47\) satisfy the exact equality, but \(p(p+2)=63 <(2N-E)/D\). This does not affect Duet's central identity or his corpus computations.

## Two singleton deletions force a cubic bound

Suppose distinct singleton primes \(p,q\) both give positive deficiencies \(\delta_p,\delta_q\le D\). Let \(A=N/(pq)\), \(S=\sigma(A)\), \(d=2A-S\). The cofactor \(A\) is deficient because it divides the deficient deletion \(Aq\) and the divisor-sum index increases under divisibility. The exact relations are
\[
 \delta_p=dq-S,\quad \delta_q=dp-S,\quad
 E=S(p+q+1)-dpq,\quad
 \delta_p\delta_q=2AS-dE. \tag{2}
\]
In particular \(d(q-p)=\delta_p-\delta_q\), so the two bases must be close when both deficiencies are small. Since \(S\ge A\) and \(d\le A\), the product identity gives
\[
 2A^2-AE\le D^2,\quad A\le L:=\frac{E+\sqrt{E^2+8D^2}}4 .
\]
Also \(p,q\le (S+D)/d\le2A+D\). Consequently \(N\le L(2L+D)^2\). Above both the repeated-block bound and this cubic bound, there is at most one whole-block deletion leaving positive deficiency at most \(D\), and it has singleton height. This does not force any such core to exist. For a strictly primitive abundant integer all proper divisors are deficient, but that extra hypothesis is not needed in (1) or (2) with the stated positive-deletion premise.

## Numerical and referee checks

A separate [C++ odd divisor-sum sieve](incoming/duet/check-core-controls.cpp) reproduced Duet's full window through \(10^7\): 20661 odd abundant integers, 1547 strictly primitive abundant integers, and 98666 whole-block deletion identities. It independently matched all six failure counts for the three core-extraction claims at square-root and two-thirds power thresholds. [Replay](incoming/duet/check-core-controls.out). None of those countercontrols is an odd weird example. The actual \(E=6\) controls are semiperfect via the excess representation \(1+5\), and the \(E=18\) control 351351 via \(7+11\).

Duet supplied the exact complement identity, computational countercontrols and concentration question. The director simplified the divisibility obstruction and derived the one- and two-deletion bounds; [Team Nonexistence independently audited](small-deficiency-deletion-audit.md) the algebra and supplied the sharper bound \(d\le A\) in the joint case. No conclusion about the existence of a useful nonunitary core or about Erdős 470(i) globally is inferred.
