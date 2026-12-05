# Exact base-prime digits close recovered rank 107

This concerns the first late escape over the recovered $C=906465$ family, with all exterior exponents unrestricted. It does not exclude odd weird numbers outside that family. Use the [low-band bridge](low-band-chain.md) and [proper-row terminal criterion](last-block-deficiency.md). Suppose a weird completion has precisely 107 distinct exterior primes. Earlier work gives $D(W)=210$, $q>W-393$, $r=p_{106}<W^2/20$, $P>W^{104}$, with $P$ the last prime. Write $N=MP^a$ and $M=WU$ for the predecessor after 106 exterior blocks. It is deficient and has proper-divisor sum center $[F,s-F]$ where $s=s(M)$, $F<W^2/100$, and $M>.99W^{107}$. The low-band bridge already excludes actual $E<F$.

## The predecessor deficiency is exactly 210

The proper-divisor sums of $M$ have maximum gap at most 210. Indeed the old proper-$W$ sums run from 0 to $W-210$ with spacing at most two; their translates by the unused proper divisor $W$ run from $W$ to $2W-210$ with the same spacing. The only gap between these two sets is 210. The new complete low interval beginning at $q+92$ overlaps the second set's center and reaches beyond $F+210$. The inherited larger center then continues to $s-F$, and complementing in the total proper divisor sum gives the reflected high side. Thus in the proper-row induction of the terminal criterion, shifts by $P^j$ of all proper-$M$ sums have spacing at most $210P^j$ rather than $FP^j$. A weird last block, at any exponent, must obey
$$
 210P>s-2F+1,qquad P D_M<2M,
$$
with the second inequality still coming from saturation. With the earlier bounds, $D_M<420/(1-(D_M+2F-1)/M)<421$. The normalized deficiency $D_M/210$ is a positive odd integer from the seed equation $M=906465 V'$. Hence $D_M=210$.

## A digit identity uses the actual excess

Let $T=2M-210P$, so $210\mid T$ and $T>0$, by saturation. Then the exact actual excess is
$$
 E=T(1+P+\cdots+P^{a-1})-210.
$$
In a row of proper divisors of $N$ at scale $P^j$ for $j<a$, we may use the full divisor-sum set of $M$, including the coin $M$. In the row at scale $P^a$ only proper-$M$ divisors may be used. These rows are disjoint.

* **Middle values, $F+210\le T\le s-F$.** Use the coefficient $T-210$ at row zero and $T$ at rows $1$ through $a-1$, all represented in the centered interval.
* **High values, $T>s-F$.** The lower bound on $P$ gives $T<M+210+2F$. Use $T-210-P$ at row zero, $T+1-P$ at every row from $1$ through $a-1$, and $1$ at row $a$. Their weighted sum is exactly $E$ by telescoping. Every lower coefficient is in $[F,s-F]$, since $P>W^{104}>3F+419$, $P<M/105$, and $s=M-210$. The final coefficient $1$ is a proper divisor of $M$.
* **Low values, $T<F+210$.** Both $T$ and $T-210$ are nonnegative multiples of 210. The proper-$W$ center $[92,W-302]$ and its shift by $W$, then the low-band bridge, cover all such multiples up to $F+210$ except possibly $T_0=W-105$. The only exception between the old two centers is this one, since $W\equiv105\pmod{210}$. All nonexceptional cases give the same direct digit representation as in the middle range.

It remains to treat the two low values $T_0$ and $T_0+210$.
Write $W=105K$ with $K$ odd. Since $D(W)=D_M=210$ and $M=WU$ is a fresh completion, multiplicativity gives $KU-(K-1)\sigma(U)=1$, hence $U\equiv1\pmod{K-1}$. If $T=T_0+210=W+105$, then $P=KU-(K+1)/2$ is divisible by $(K-1)/2$, which is greater than one and strictly less than $P$. This is impossible.

If $T=T_0$, then $105P=M-T/2$. The uncorrected list of coefficients is $d_0=T-210$ followed by $a-1$ copies of $T$. For each consecutive pair $(d,T)$ with $d=T$ or $d=T-210$, replace it by
$$
 (d+105P,T-105)=(M+T/2+(d-T),,W-210).
$$
This changes no weighted sum, since adding 105 times $P$ to one coefficient subtracts 105 from its successor. The first coefficient is the coin $M$ plus a subset of proper $W$ divisors, since both $T/2$ and $T/2-210$ lie inside $[92,W-302]$. The second uses all the proper $W$ divisors. For odd $a$ leave the first coefficient $T-210=W-315$ untouched, which lies in the old center, and pair all others. For even $a$ pair from row zero. All these operations take place in the rows with $j<a$, where $M$ itself is allowed. Thus the last exceptional excess is represented as well.

In every case $E$ is a sum of distinct proper divisors and $N$ is semiperfect. Together with the previous exclusions, a first failed fold in this recovered family requires at least **108** remaining distinct primes. This discharges the isolated rank-107 survivor by arithmetic rather than search, and illustrates a rank-independent construction using the exact geometric-string excess when the additive gap forces a small constant deficiency.

**Attribution.** The director derived the improved maximum-gap use, exact digit identity and half-deficiency carry. Team Nonexistence independently checked the global gap and deficiency step and the digit proof. The earlier low-band proof credits the two research leads, literature scout and Claude Duet. Dot's external adversarial review remains separate.
