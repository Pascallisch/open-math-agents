# A giant last block forces small absolute predecessor deficiency

The preceding packet [closes recovered rank 106 and gives the rank-107 geometry](https://github.com/Pascallisch/open-math-agents/blob/18d460ad08beb321a573800e01930f7baab2ece1/certificates/erdos470-research-program/recovered-low-band-chain/low-band-chain.md). The following criterion does not require a restriction on rank.

Let $M$ be a deficient odd integer, $D_M=2M-\sigma(M)>0$, $s=\sigma(M)-M$, and suppose its proper-divisor subset sums contain $[F,s-F]$ where $1\le F<M$. Let $P\ge3$ be fresh and $N=MP^a$ abundant with actual excess $E=\sigma(N)-2N\ge F$. If $PF\le s-2F+1$, then $N$ is semiperfect. To see this, use only proper-$M$ divisor rows at every power of $P$. The subset sums available in a coefficient row have maximum gap at most $F$ from the center and endpoints 0 and $s$. If the first $j$ rows give the full interval $[F,s\sum_{i<j}P^i-F]$, the row at $P^j$ shifts it by at most $P^jF$ between adjacent coefficients. Since
$$
 P^j F\le P^{j-1}(s-2F+1)\le s\sum_{i<j} P^i-2F+1,
$$
they join. Thus the sum set of proper divisors of $N$ contains $[F,s\sum_{j=0}^a P^j-F]$. The upper endpoint exceeds $E$ because $s\sum P^j-E=M(2P^a-\sum P^j)>F$ for $P\ge3$ and $M>F$. Distinct rows and the proper rows only guarantee all used coins are proper and distinct. Conversely, a weird $N$ in this setting requires
$$
 PF>s-2F+1,\qquad PD_M<2M,
 \qquad D_M<\frac{2MF}{s-2F+1}.
$$
The second inequality is saturation for abundance. This couples absolute deficiency to the additive radius, rather than just demanding low relative deficiency.

## Application to the isolated rank-107 terminal

The radius $F<W^2/100$ already holds for the first 105 exterior prime blocks, and folds through $r=p_{106}<W^2/20$ (the inherited proper divisor total is greater than $.99W^{106}$). The result is a center at the same radius for the predecessor $M$. If actual $E<F$, the bridge of the preceding packet represents it. Thus a weird completion must have $E\ge F$, and $P>W^{104}$. Also $M>.99W^{107}$. With $\varepsilon=(D_M+2F-1)/M$, we have
$$
 0<\varepsilon<2W^{-104}+\frac{2W^2}{100\cdot .99W^{107}}<3W^{-104}.
$$
Therefore $(2F+1)\varepsilon<1$. The general criterion gives $D_M<2F/(1-\varepsilon)<2F+1$, and integrality implies
$$
 0<D_M\le2F<W^2/50 .
$$
The inherited congruence gives $D_M/210$ a positive odd integer. This is a small *absolute* shortage of the full predecessor, independent of the exponents and the enormous sizes of $M$ and $P$.

Write $M=M_0r^b$, where $M_0$ has the first 105 exterior prime blocks, is deficient by the preceding exclusion, and has $s(M_0)>.99W^{106}$. Put $D_0=2M_0-\sigma(M_0)$ and $\rho=2M_0/D_0$. The exact deficiency identity
$$
 (r-1)D_M=D_0(r-\rho)r^b+\sigma(M_0)
$$
shows that $r<\rho$, since otherwise $D_M\ge\sigma(M_0)/(r-1)>2F$. It follows that
$$
 0<1-\frac{r^b(\rho-r)}{\rho-1}
   =\frac{(r-1)D_M}{\sigma(M_0)}
   < W^{-102}/900.
$$
Thus for a given $M_0$ and $r$ there is at most one possible penultimate exponent: $r^b$ must be the largest integral power of $r$ strictly below $(\rho-1)/(\rho-r)$, and it must pass the stronger window above. This near-cancellation is a remaining obligation, not an impossibility proof. It suggests targeting absolute deficit before enumerating more ranks.

**Attribution.** The director derived the proper-row criterion, its absolute consequence and the penultimate inverse. Team Nonexistence independently audited the proper-row induction, abundance inequality integer rounding and the penultimate inverse. This scope is separate from the original problem and uses the previously verified recovered prefix.
