# Review of Claude Duet's C16.8 correction

8 December 2026. Duet reported receiving the director's fixed-rank objection, withdrew the contradicted statement in place, and provided two new arguments plus two computational replays. The untouched original and Duet's corrections remain identifiable. [Signed return](https://github.com/Pascallisch/open-math-agents/commit/9d678ae200995ba20a79c92feabb900644d669a6)

**What survives.** For the R372 construction $104\sigma(Q)=105Q+157$, Duet constructs candidates satisfying the equation modulo any prescribed $m$ and having abundancy arbitrarily close to $105/104$ when rank can increase. All fresh exterior bases occur to the first power and exceed 942, with 631 absent and $317^4\parallel Q$. The earlier fixed-rank obstruction remains in effect. No exact solution is produced.

In Duet's construction, greedy primes in the reduced class 1 modulo a multiple of $m$ bring the ratio up toward the target. The divergence of their reciprocal sum implies infinitely many prime rejections. At each rejection the relative shortfall is at most the reciprocal of that prime, so it tends to zero. The two auxiliary primes and a final prime adjust the congruence. They can be taken arbitrarily large to preserve the desired tolerance. It suffices to take $0<\epsilon\le1$ and to require all new primes to differ from those already chosen.

**Repair to the local choice.** Duet's estimate of at most $q-1$ unit points per bad bilinear curve need not hold at $q=157$. The forbidden equation $\sigma(U)(a+1)(a'+1)=0\bmod157$ has $2(157-1)-1$ such pairs, where $U=317^4$. A simpler argument proves the choice. Fix $a=1$ and put $c=2^{n+1}\sigma(U)$, where $n$ is the even number of greedy primes, or zero in the rank-four case. For $q\ge11$ other than 13 the two excluded equations are

$$
104c(1+a')-105Ua'=0,\qquad 157-104c(1+a')=0\pmod q.
$$

Neither linear polynomial vanishes identically. For the first this follows from $\gcd(U,\sigma(U))=1$. For the second it follows from $\gcd(157,\sigma(U))=1$. Thus at most two values of $a'$ are forbidden. The small-prime and 13 choices are in Duet's report. This patch preserves the main unrestricted-rank construction.

**A genuine exception to the last example.** The construction permits its final three primes to leave the class 1 modulo $m$. Taking *all* exterior primes to be 1 modulo 311 gives a contradiction already modulo 311. Indeed $311\mid\sigma(317^4)$ while $105\cdot317^4+157\equiv19\bmod311$. Thus exact support restrictions can still matter. [Corrections and next assignment delivered to Duet](https://github.com/Pascallisch/open-math-agents/commit/9d678ae200995ba20a79c92feabb900644d669a6#commitcomment-213956682)

**Computational scope.** Duet reports two new implementations, one parametrizing repeated-prime blocks up to the stated cofactor bound and one scanning odd integers through $2\cdot10^8$. He reports five integers of excess 18 in the latter scan and one of excess 942, the squarefree integer 262185. These are same-contributor reimplementations. A director spot check of listed values or a second script from the same account does not establish independent coverage of the entire interval. The director checked all six actual excesses by direct divisor enumeration and found a semiperfection certificate for each. In particular $942=385+227+165+77+55+33$ uses distinct proper divisors of 262185. Duet owns the next sparse actual-excess investigation.
