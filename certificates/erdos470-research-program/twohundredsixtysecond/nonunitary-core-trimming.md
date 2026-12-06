# Trimming a deficient core without assuming a unitary divisor

Let \(M\) be a proper deficient divisor of an odd integer \(N\), set \(T=N/M>1\), \(d=2M-\sigma(M)>0\), \(E=\sigma(N)-2N\), and use the signed relative gain
\[
\theta=\frac{I(N)}{I(M)}-1=\frac{d+E/T}{2M-d}>0,
\qquad I(n)=\sigma(n)/n.
\]
Unlike [R261](../twohundredsixtyfirst/quantitative-deficiency-delete.md), here the two parts can share primes.

1. Count the multiplicity of every fresh prime in \(T\), but count each prime shared with \(M\) once. If this mixed count is \(k\), and \(j\) is the number of shared primes, then
   \[
   N\ge (2/3)^j\theta^{-k}.
   \]
   In particular if \(\theta<2/(3\sqrt N)\), then the change is either a fresh singleton or an extension of exactly one previously present prime.
2. More generally, if \(M>1000\Delta^3\) for \(\Delta=d+\max(E,0)/T\), there is **at most one shared prime**, no matter how many fresh primes enter.
3. Put \(B=d+|E|\). A change involving just one already present prime always has \(N\le B^4\). Consequently for \(N>B^4\) and \(M>(3/2)B\sqrt N\), the quotient must be a fresh singleton. There is no unitary hypothesis on the input. More broadly, if also \(M>1000B^3\) but not the square-root threshold, there is at least one fresh prime in the quotient. For a strictly primitive abundant \(N\) one may fill any shared heights to obtain a proper unitary divisor with no worse relative gap.

These are conditional, arbitrary-rank statements. They do not assert the existence of a deficient divisor meeting those size hypotheses in a hypothetical least odd weird number.

## Exact gain in each prime block

Suppose an exponent changes from \(a\ge0\) in \(M\) to \(a+b\) in \(N\), where \(b\ge1\). Its local factor is \(1+x_p\) with
\[
x_p=\frac{1-p^{-b}}{p^{a+1}-1}.
\]
The product expansion gives \(\theta\ge\sum_{p\mid T}x_p\), and each \(x_p\le\theta\). If \(a=0\), then \(x_p\ge1/p\), so the full fresh power \(p^b\) costs at least \(\theta^{-b}\) in the size of \(N\). If \(a\ge1\), then \(x_p\ge (2/3)/p^{a+1}\) since \(p\ge3\), so the divisor \(p^{a+1}\) costs at least \(2/(3\theta)\). All these chosen prime powers are disjoint factors of \(N\). This gives (1), and if \(k\ge2\) the claimed small-gain threshold contradicts it.

The minimum of \(\theta\) among all proper divisors is attained at some \(N/p\), since every proper divisor divides such a number and \(I\) is increasing under divisibility. For a full prime-power block \(p^e\parallel N\) the one-step gain is
\[
x_p=\frac{1-1/p}{p^e-1},\qquad
\frac{2}{3p^e}\le x_p\le\frac1{p^e}.
\]
Thus with \(Q=\max_{p^e\parallel N}p^e\) the best possible gain is between \(2/(3Q)\) and \(1/Q\). For a strictly primitive abundant number all these divisors are deficient. Power-sized gains are possible along a family exactly when some full prime-power blocks are power sized, up to these constants and choice of exponent. If \(Q=N^{o(1)}\), then no proper divisor gives such a power gap even allowing overlap. Also in the primitive case the deletion corresponding to \(Q\) gives \(E<2N/Q\).

## At most one overlapping prime for a sufficiently large core

Assume two shared primes \(p,q\) exist with old exponents \(a,b\ge1\) in \(M\). Put \(C=3\Delta/2\) and \(A=M/(p^a q^b)\). Since \(2M-d=\sigma(M)\ge M\), \(\theta\le\Delta/M\), so both \(p^{a+1},q^{b+1}\ge M/C\). Their product gives
\[
A^2p^{a-1}q^{b-1}\le C^2.
\]
In particular \(A\le C\), and \(p^{a+1}\le p^2C^2/A^2\) gives \(p\ge A\sqrt M/C^{3/2}\), with the same bound for \(q\).

The divisor \(A\) is deficient with integral deficiency at least one. If \(m=\min(p,q)\), saturation of the two prime blocks gives
\[
0<I(M)-I(A)\le 2\left[(1+1/(m-1))^2-1\right]\le8/m
\]
for \(m\ge3\). It follows that
\[
1\le A\left(2-I(A)\right)
\le Ad/M+8A/m\le C\Delta/M+8C^{3/2}/\sqrt M .
\]
For \(M>1000\Delta^3\) and \(\Delta\ge1\), the last side is less than \(0.467\). This contradiction proves (2), using no condition on the other changed primes.

## An exact identity when only an old block changes

Suppose \(M=A p^a\), \(N=A p^{a+b}\), \(a,b\ge1\) and \(p\nmid A\). Let \(K=2A-p(2A-\sigma(A))\). For any height \(i\),
\[
(p-1)(\sigma(Ap^i)-2Ap^i)=Kp^i-\sigma(A).
\]
Subtract at heights \(a+b\) and \(a\) and divide by \(p-1\) to get
\[
K p^a\sigma(p^{b-1})=d+E .
\]
Here \(K\ne0\), because \(K=0\) would give \(p\mid2A\) and hence \(p\mid A\). Therefore \(p^a\sigma(p^{b-1})\le B\), and \(p^{a+b}\le pB\). The equality at height \(a\) implies \(A\le\sigma(A)=Kp^a+(p-1)d\le pB\). Thus \(N\le p^2B^2\le B^4\).

The first corollary in (3) now follows by \(\theta\le B/M\). For the second, \(M>1000B^3\) implies the at-most-one-overlap bound. If no fresh prime occurs the quotient must be the pure overlap case just excluded. Whenever there is a fresh prime, let \(M'\) contain the full powers in \(N\) of the primes already present in \(M\). Then \(M\mid M'\), \(M'\mid N\) is unitary and proper, and \(I(M')\ge I(M)\). In a strictly primitive abundant number (or a deficient number), \(M'\) is deficient. The relative \(\theta\) at \(M'\) is at most that at \(M\), so a power gap obtained from a nonunitary slice with a fresh complement can already be used in the unitary reduction. This replacement is not claimed to preserve the absolute deficiency.

Director's derivation and [First-Abundance independent audit](nonunitary-trim-audit.md). The obstruction remaining after this comparison is the small-full-block regime and the additive exact-target step, not a missing fixed-rank computation.
