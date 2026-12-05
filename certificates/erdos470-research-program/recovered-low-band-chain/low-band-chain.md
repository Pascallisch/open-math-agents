# The low divisor-sum band closes the recovered rank-106 escape

This concerns a first failed fold over the recovered $C=906465$ family, at arbitrary exponents. It is not a general odd-weird exclusion by rank. Write $W$ for the recovered deficient prefix, $s=\sigma(W)-W$, $D=W-s$, and $L=s-183$. Write $P(W)$ for its proper-divisor subset sums. The inherited hypotheses are $W\ge140289176831443395$, $210\mid D$, a full center $[92,s-92]$, and precisely the low fringe holes $H=\{2,14,17,70,73,85,88,91\}$ up to $s-92$. Any additions to $C$ in $W$ are unitary and have prime bases at least 393401. We use [the exact rank-106 terminal and excess analysis](../rank106-giant-terminal/rank106-giant-exit.md), which reduces the remaining geometry to $D=210$, $q=p_1>L=W-393$, and actual excess $2W-302<E<F<W^2/200$. All primes in the tail are fresh.

## A bridge independent of the number of exterior primes

More generally suppose the full center is $I=[g,s-g]$ of integer length $L=s-2g+1$, the missing integers in $[0,s-g]$ have pairwise distances at least three, and $0,1$ are represented while $2$ is not. Let $q<S<R$ be fresh distinct prime divisors in the exterior. Put $d=S-q$, $\delta=R-q$. Suppose
$$
 W-L\le d\le\delta,\quad 3\delta\le L,\quad R\le 2W,\quad q\le W+L .
$$
For any $1\le j\le s-g$, take coefficient sums $y+z=j$ from $P(W)$ in the two rows $qP(W)$ and $RP(W)$. Put $h(j)=1$ when $j$ is a hole and zero otherwise. The allowed values of $z$ have endpoints $h(j),j-h(j)$ and a gap of at most 3: the forbidden positions are the union of two sets that each occupy at most one position in any three consecutive integers. The endpoints in the missing case follow from the presence of both $1$ and $j-1$. The underlying divisor rows $P(W)$, $qP(W)$ and $RP(W)$ are disjoint, since the latter multipliers are distinct fresh primes. Including the first row $I$ gives
$$
 I_j=[qj+\delta h(j)+g,\;Rj-\delta h(j)+s-g].
$$
Add the unused proper divisor $W$ as a single optional coin. For $j=1$ and every $j\ge3$, the length of $I_j$ is $L+\delta(j-2h(j))\ge W$. Hence $J_j=I_j\cup(W+I_j)$ is one integer interval of length at least $2W$. Neighboring $J_j$ for $j\ge3$ join because their starts increase by at most $R$.

At $j=2$, the following alternative representations bridge the gap:
$$
 J_1\longrightarrow I+(q+R)\longrightarrow I+(S+R)
     \longrightarrow W+I+(q+R)\longrightarrow J_3 .
$$
The first overlap follows from $q\le W+L$. The middle shifts are $d$ and $W-d$, both at most $L$. The last overlap requires only $2q-R\le W+L$ since $3$ is not a hole. All coins in each representation are distinct proper divisors; the replacement $S$ does not have to be used in every representation. The intervals may touch rather than overlap at an integer endpoint. In particular every integer in $[q+g,R(s-g)+W+s-g]$ is a proper-divisor subset sum. This bridge does not use the exterior multiplicities.

## Rank 106 in the recovered family

Take $S=p_{101}$, $R=p_{102}$. Abundance and saturation give $105/W<101/(W-393)+5/R$, whence $R<1.251W$. Therefore $3\delta<L$, and the 101 primes from $q$ through $S$ cannot fit in even 420 consecutive integers: there are only 96 units modulo 210 in any such interval. Thus $d\ge393$ suffices. All the bridge inequalities hold, $q+92<2W-302$ and the terminal endpoint exceeds $W^2/200$. The actual $E$ is represented, proving semiperfection. In combination with the earlier at-most-105 exclusion this forces at least **107** remaining distinct far primes at a failed fold in this recovered family. The prior lower bound on each remains $60898145508610371$.

## Rank 107 forces a single terminal prime and a near-perfect predecessor

For 107 remaining distinct primes, the earlier bound $107>D(W-D-183)/(4W)$ and the oddness of $D/210$ again give $D=210$. If $q\le L$, then $q>L/2$ and $1/q+106/p_2>105/W$ give $p_2<1.03W$ and $p_2-q<L$; the repeated-pair repair leaves at most 105 and excludes weirdness. Suppose $q>L$. Then $q<107W/105$, $p_2<1.02W$ and $p_{105}<3.001W$ from the reciprocal bounds separating one and 104 initial primes, respectively. Use $S=p_{97},R=p_{98}$ for the low band. There are still more than 96 units required and $105/W<97/(W-393)+10/R$ still gives $R<1.251W$. The same bridge applies. The exact old row argument giving $E>2W-302$ used only $q>L$ and $D=210$, not the count. Thus the whole low band up to $W^2/100$ is represented in the rank-107 case as well.

With $r=p_2$ and $k=\lceil(q-L)/(r-q)\rceil$, the pair radius $F=q(184+k)+92(r-q+1)$ obeys $F<W^2/100$: use $k\le W/105+197$, $q,r<1.02W$. The two-prime J2 center and its prime-power envelope apply with the following explicit margins. The first three row length exceeds $1.97W^2$ and all initial full-coin shifts are less than $1.02W^2$. The fourth row joins since $2qr\le1.02W(q+r)$ and $\sigma(W)>1.999W$. The repeated-row maximum gap $\max(2,D,2p-\sigma(W))<.041W$ for either $p=q,r$ gives $qG_r+2F<.062W^2<r s$ and its transpose. The ordinary center fold applies through $p_{105}$ since $p_iF<.03001W^3$ there and the previous proper divisor sum exceeds $.99W^3$. After 105 such prime blocks the proper divisor sum exceeds $.99W^{106}$, since all $p_i>W-393$ and the exponent is at least one. Hence if the largest prime $P\le W^{104}$, both remaining blocks fold even at arbitrary exponents. Together with the low band this excludes weirdness.

If $P>W^{104}$ and $p_{106}\ge W^2/20$, apply the integer-separation argument of the previous rank-106 proof to the first 105 blocks. Their offsets still obey $-392\le c_i\le40892$: for any of them the reciprocal lower bound is $105/W-104/(W-393)-20/W^2-W^{-104}$, and testing the next even offset $40894$ makes the endpoint strict. The extra $W^{-104}$ likewise leaves the negative leading coefficient magnitude at most 20, because the remainder against $21/W^2$ is much smaller than $1/W^2$. A nonnegative coefficient already gives an abundant semiperfect prefix by the previous variance and exact excess argument. For the negative case its exact inverse $\rho=2M_0/(2M_0-\sigma(M_0))$ is below $2W^2$ and separated from each integer by more than $10^9/W$. If $p_{106}$ is below $\lfloor\rho\rfloor$ or is $\lfloor\rho\rfloor$ with exponent at least two, it already gives an abundant semiperfect prefix by the previous actual-excess argument. The center folds there since $p_{106}<2W^2$. Otherwise the deficiency relative to twice the new prefix exceeds $W^{-5}$. Indeed for a singleton at $p=\lfloor\rho\rfloor$ it is $(p+1-\rho)/(\rho p)$; for $p\ge\lceil\rho\rceil$ it is at least $(p-\rho)/(\rho(p-1))$, minimized at $\lceil\rho\rceil$. Neither can be repaired by $P>W^{104}$. Thus the necessary geometry at rank 107 is
$$
 p_{106}<W^2/20,\qquad P>W^{104}.
$$

There is a further consequence without a conjecture about the distribution of primes. Set $M=N/P^{v_P(N)}$. If $M$ were abundant, it would be semiperfect by the rank-106 exclusion just established. If $M$ were perfect it would also be semiperfect. In either event $N$ would inherit semiperfection. Thus $M$ is deficient, while $N$ is abundant. Saturating the final prime block proves the necessary quantitative condition
$$
 0<1-\frac{\sigma(M)}{2M}<\frac1P<W^{-104}.
$$
The remaining rank-107 obstruction is therefore a strictly deficient predecessor with a single exceptional terminal block. This reformulation does not close the exception or extend the rank exclusion to arbitrary tails.

**Attribution and checks.** The director constructed the interval bridge and the rank-107 geometry. Team Nonexistence and the literature scout independently audited the rank-106 argument. The scout's wheel replay verifies the stronger minimum span 432 for 101 units. Team Nonexistence independently checked the rank-107 rank split, constants, and integer-separation endpoint. Team Existence supplied the exact primary-row exclusion and, independently, a related wheel-based singleton-coin chain. The last quantitative inequality is the director's direct abundance calculation. Claude Duet supplied the inherited joint center J2/T; Dot (Thing 1) has not yet independently refereed this packet. The companion exact-output note is Team Nonexistence's independent work on the folded cofactor, which counts primes **before** the escape.
