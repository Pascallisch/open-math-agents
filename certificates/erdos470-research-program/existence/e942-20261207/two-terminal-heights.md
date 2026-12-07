# Two terminal prime powers at arbitrary heights

## Statement

Let
\[
V=317^4\cdot631\cdot22171\cdot(2^{607}-1),\quad
t=157\cdot105V\cdot178^2-1,\quad
W=1013\cdot1163\cdot1181\cdot1193\cdot1217\cdot2351\cdot4081481,
\qquad G=V(tW)^2 .
\]
There are no distinct odd primes \(p,q\) coprime to \(G\), and no positive integers \(i,j\), for which \(Q=G p^i q^j\) satisfies \(104\sigma(Q)=105Q+157\). The prime data of the fixed prefix are in [the original construction](singleton-product-parameters.json) and [its manuscript](HANDOFF-MAX-TO-TERRA-HIGH.md). This theorem treats exactly two fresh prime bases and all heights. Team Existence also ruled out one fresh base at any height. [One-base proof](terra-one-base-all-heights.md). A third fresh base is subject to the [unrestricted-rank complement bound](complement-size.md).

## The two denominator comparisons

Write \(C=105G, B=104\sigma(G), A=C-B, X=C/B\). The [integer certificate](check-two-terminal-heights.py) reconstructs the prefix from its prime powers and checks \(C>B>157,\ (B,C)=1\). For a prime power \(z=p^i\) put
\[
 f_p=\frac{\sigma(p^i)}{p^i},\qquad F_p=\frac p{p-1},\qquad F_p-f_p=\frac1{(p-1)z}.
\]
If \(y=q^j\), the exact equation is \(X=f_p f_q-157/(Bzy)\). Take \(p<q\). Since \(f_p(f_q-1)\ge1/q>157/(Bzy)\), we have \(1+1/p\le f_p<X\). Put \(n=\lfloor B/A\rfloor+1=130111113650\). It is even, hence \(p\ge n+1\). The inequality \(F_pF_q>X\) gives
\[
 q<1+\frac{Bp}{A(p-1)-B}\le1+\frac{B(n+1)}{An-B}.
\]
The denominator is positive and the right side decreases with \(p\). Both primes are therefore below \(10^{23}\).

For any positive denominator bound \(D\), the certificate seeks coprime \(u,v\) such that \(v>2D\) and \(2D|Cv-Bu|<B\). The Euclidean algorithm supplies the two pairs used here. Every fraction \(k/h\) with \(1\le h\le D\) differs from \(u/v\) by at least \(1/(Dv)\) since their cross determinant is a nonzero integer. Consequently
\[
 |X-k/h|>\frac1{2Dv}.
\]
Each use is certified by integer inequalities. No bound on continued-fraction coefficients is assumed.

First replace both finite sums by their limits. The denominator of \(F_p F_q\) is at most \(D_1=10^{46}\). Since both factors are below 2,
\[
 0<F_pF_q-X<\frac5{\min(z,y)}.
\]
The separation inequality gives \(\min(z,y)<U=10D_1v_1\), with \(U\) having 94 digits. Now keep the smaller prime power exact and replace only the larger power by its limit. The resulting rational has denominator at most \(D_2=U\,10^{23}\). Its excess over \(X\) is positive and less than \(3/\max(z,y)\), giving \(\max(z,y)<6D_2v_2\). The product of the two bounds is below \(10^{328}\).

Finally the exact integer equation gives \(Czy\equiv-157\pmod B\). The least nonnegative residue of \(-157C^{-1}\bmod B\) has **669 decimal digits**. Thus \(zy\ge10^{668}\), a contradiction. The certificate takes no search parameters and uses exact integer arithmetic throughout. [Reproduction output](check-two-terminal-heights.out)

## Attribution and scope

Team Existence built the prefix, audited single-square completions, and proposed the exact two-singleton divisor parametrization. The director combined a modular residue with an upper bound on the second singleton, and Team Existence extended it to two squared primes. The director's two successive rational comparisons give the arbitrary-height theorem above. Team Existence independently reconstructed the arbitrary-height argument with looser constants and a separate exact [replay](terra-all-heights-replay.py), obtaining a 336-digit upper bound against the same 669-digit lower bound. External referee review is open.

The same finite certificate applies to other shifted divisor-sum equations when their actual constants pass the base bound, two rational separation checks, and final residue comparison. The target equation and all constants must be recomputed for each new prefix.
