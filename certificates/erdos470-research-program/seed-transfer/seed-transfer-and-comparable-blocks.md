# Transfer to other odd seeds and grouping any number of comparable blocks

This is a conditional theorem about divisor sums, not a resolution of Erdős 470(i).

## Seed and low-excess hypotheses

Let $h\ge5$ be odd, $d_0=2h$, and $W=hK$ odd, with $K\equiv1\pmod4$, $W>\max(100d_0,d_0^2/2)$, and $2W-\sigma(W)=d_0$. Write $s_W=W-d_0$. Assume the proper-divisor subset sums $A(W)$ have maximum spacing two or less and contain $[g,s_W-g]$ for $1\le g\le h$. Let $M=WU$ be an odd unitary extension with $U>1$, $D=2M-\sigma(M)>0$, $S=\sigma(M)$, $s=S-M$. Suppose $A(M)$ has maximum spacing at most $d_0$, contains $[F,s-F]$, and contains the interval $[W+g,F]$ when nonempty. The old $W$ row and $W+A(W)$ are available in $A(M)$, since $W$ is a proper divisor of $M$. Assume the size condition
$$
 A_0=s-2F+1\ge3d_0(F+D).
$$

Every actual excess of an odd unitary completion of $M$ is a multiple of $d_0$ with 2-adic valuation exactly one, since $\sigma(W)=d_0(K-1)$ is divisible by 8 and the completed integer is odd. In the low range below $F$, the two old rows and the low interval cover all positive multiples of $d_0$ except possibly $W-h$: $W$ is an odd multiple of $h$, and $g\le h$ places the other multiples in the old centers. That possible exception is divisible by four since $K\equiv1\pmod4$. Thus every **actual positive** excess below $F$ is represented already. All positive **odd** multiples of $h$ below $F$ also lie in $A(M)$: the endpoints $W-d_0,W$ themselves are represented, and no odd multiple of $h$ lies strictly between them.

The genuine old gap $(W-d_0,W)$ is empty of full-$M$ subset sums if and only if every prime of $U$ exceeds $W$. If a fresh odd prime $u<W$ is itself in the interval, it fills it; if $u\le s_W$, the old interval $[s_W+1-u,W-1-u]\cap[0,s_W]$ has at least $\min(u,2h-1)\ge3$ integers and so meets $A(W)$ by spacing two. Add that sum to $u$. Conversely, no divisor using a new prime above $W$ can contribute to a sum below $W$.

## Arbitrarily many comparable terminal bases

The grouping argument below needs only the additive hypotheses, $D\ge d_0$, and the inherited low-excess coverage. Let $r\ge2$ fresh prime bases $p_1<\cdots<p_r$ have arbitrary positive exponents $a_i$. Write $R=p_r/p_1$. Suppose
$$
 s_W\ge D,\qquad A_0\ge2p_1,\qquad S\ge2p_1,\qquad R\le\min(s_W/2,S/D).
$$
Then every abundant completion by these blocks is semiperfect.

Proof: $Y(M)=A(M)\cup(M+A(M))$ has maximum spacing $D$, because the seam between the two copies is $D$. In its sorted divisor list, each next value exceeds the sum of its predecessors by at most $D$ (otherwise these two endpoints delimit a larger subset-sum gap). Hence outside width at least $Dv$ permits completion of an unused or partly used full divisor row at scale $v$, following the increasing coin order and counting its already used coins in the interval width.

To start two unused rows of weights $u\le v\le Ru$, use an interval of length at least $2u$. Add $uA(W)$ and then $vA(W)$, using spacing two and $us_W\ge2v$. Finish the $u$ row using $vs_W\ge Du$ and finish the $v$ row using $uS\ge Dv$. The selected coins of the two rows are disjoint. This constructs the entire span with the initial lower endpoint unchanged.

Process the bounded monomials $\prod_i p_i^{e_i}$ by increasing total degree, excluding only the final highest monomial $w=\prod_i p_i^{a_i}$. Every nonzero lower degree has at least two monomials. Its bounded composition vectors are connected by moves transferring one unit to a different coordinate still below its cap. Each move changes weight by a factor of at most $R$, so adjacent weights in the sorted degree list have ratio at most $R$: a greater gap would separate the connected graph. Group the first two weights. At degree one the original width is at least $2p_1$; then add the unused root coin $M$ after those two full rows. At later degrees the minimum weight $u$ uses $p_1$ (otherwise transfer a unit into that coordinate), and its completed parent $u/p_1$ supplies width $S u/p_1\ge2u$. Append all further rows of the degree singly: the preceding row at scale $v'$ supplies $Sv'\ge Dv$. Thus the lower rows span $[F,S\sum_{v<w,\,v\text{ in grid}}v-F]$; here the sum means every monomial except the top.

If the actual excess $E\ge2F-1$, the top proper-$M$ row joins, since the lower total is $E+Dw\ge2F-1+d_0w$, and its spacing is at most $d_0w$. If $F\le E<2F-1$ the lower interval already contains it. If $E<F$ use the inherited low sums. This proves the claim with no bound on $r$ or the exponents.

**Predecessor repair, even when deficient.** The same lower-row construction is independent of abundance. It recovers the proper center after multiplying by the selected comparable cofactor $B$ whenever
$$
 S(I(B)-1)\ge d_0+(2F-1)/B,\qquad I(B)=\sigma(B)/B .
$$
This is just the top-row overlap, divided by $B$. Low represented sums persist, and reflection yields the same maximum spacing $d_0$ in the new proper center. If the new predecessor is deficient, its size condition is inherited too: its deficiency $D'$ satisfies $D'\le BD$ by monotonicity of $I$, and $(3d_0+1)D'+(3d_0+2)F\le MB+1$ follows from the original inequality and $F\ge1$.

## Transfer of the one- and two-terminal conclusions

For one fresh prime power, either $d_0P\le A_0$ and the proper-row fold works (small excess handled above), or $P\ge3(F+D)$ and the exact local-window theorem handles it. In the latter range an abundant singleton is semiperfect by low coverage or the center theorem. If the singleton is deficient, the window $[T-D,T-1]$ contains 0 whenever a higher power is abundant. The two ranges overlap by the size hypothesis.

For two fresh primes $P<Q$ with $d_0P>A_0$, saturation implies
$$
 D<4M/P<4d_0 M/A_0\le4d_0+8/3 .
$$
The normalized deficiency $k=D/d_0=KU-(K-1)\sigma(U)$ is odd. Thus $k=1$ or $3$. If $k=3$, the same two-prime reciprocal inequality gives $P<4M/(3d_0)$ and $Q/P<3$. All the arbitrary-block grouping margins hold: $s_W>D$, $A_0,S\ge2P$ and $S/D>3$. This closes the whole unmatched $k=3$ branch without requiring any mod-3 seed exclusion.

If $k=1$, set $L=M/h$. The one-terminal theorem forces $P=L+t$ with even $t\ge2$ as before, and $L\equiv1\pmod4$ because $KU-(K-1)\sigma(U)=1$. The formulas
$$
 D(MP^a)=d_0(1+t\sum_{j<a}P^j),\qquad Q<LP/t
$$
hold exactly. If $Q/P\le s_W/2$, the general grouping proof applies directly: $S/D=L-1>Q/P$, $A_0,S\ge2P$. Otherwise the finite-box inverse proof transfers with $210$ replaced by $d_0$ and $105$ by $h$. Here are the numerical and arithmetic dependencies of that transfer:
* The saturation numerator $L(P+Q-1)-PQ$ is still a positive multiple of four, and the three axis truncations use only $Q<LP/t\le LP/2$, the even positive axis numerators and $P>L$. Hence the same seven exponent boxes suffice before the low-window deletions.
* Lopsidedness implies $W-d_0<L=WU/h$, so $U>h-1$ and $U\ne h$ by coprimality. Thus $U\ge h+2$, $P>W$ and $M\ge4W$. The reserved-coin interval has $0<\eta=d_0(t+1)+2F-1<P$, since $t<2L/s_W$, $s_W>99d_0$ and $L\ge6(F+d_0)$. The only possible large-gap right endpoints in $Y(M)$ are still $W,M-W,M,M+W,2M-W$. Shifts by $Q$ and $3Q$ give the same five-window contradiction because $3Q/P<3M/d_0\le .3M$.
* The repaired first-three-row interval has outside $Q$ width at least $S(P+1)-7Q-2F+1\ge d_0 Q$; use $d_0\ge10$, $Q<LP/2$, and $S=d_0(L-1)$. Its radius can be taken to be $F+4Q$. The higher degree-row inequalities are $S Q\ge d_0P^2$, $S P^2\ge d_0(t+1)Q$ and $S P Q\ge d_0Q^2$, exactly as before. Thus every needed higher exponent box either has represented excess or reduces to the same low five windows.
* The positive normalized excess is a multiple of $d_0$ and has valuation one. The two lateral parts of the first window are represented by odd multiples of $h$, leaving exactly the genuine gap $(PW-d_0(t+1),PW)$. Above-first-exponent coins cannot enter that target since $P>W$ and the screen gives $E<F+Q<2Q$. The deletion of $(1,2)$ as a minimal new case uses the $d_0$-multiple square surplus and the two offsets. The deletion of $(2,3)$ uses $D(MP^2)<d_0P^2$ and $E>d_0(Q^2-P^2)>3Q$, a contradiction. In each remaining box the non-singleton derivative bound uses only $d_a\ge d_0\ge10$, $E<PW<3Q$ and $b\le3$; the singleton derivative is constant.

Thus the exact at-most-five second-prime inverses, including actual gap and low-$Q$-coin tests, transfer to every seed satisfying the displayed hypotheses. There is no assertion that the required extension $M$, or any passing inverse, exists.

## Comparable folding without requiring the divisor 3

The arbitrary-block grouping itself does not require spacing two or a divisor 3. If the old proper-$W$ spacing is at most an integer $\delta$, replace the starting width $2u$ by $\delta u$, the interval-ratio condition $s_W/2$ by $s_W/\delta$, and the two margins $A_0,S\ge2p_1$ by $A_0,S\ge\delta p_1$. The full-row spacing $D$ and residual-coin conditions are unchanged. Indeed $uA(W)$ joins at width $\delta u$, its contribution $us_W$ permits the $vA(W)$ row, and the same sorted residual lemma completes both. The minimum monomial still has its $p_1$ parent and receives width $S u/p_1\ge\delta u$. The low-excess certificate remains a separate hypothesis. This does not transfer the lopsided proof, whose two offsets include $3Q$ and whose reserved-coin screen uses stronger fringe geometry.

## One multi-block consequence without ranking M

Suppose the first failed fold has $r$ remaining fresh bases with $2\le r\le d_0/4$. Put $\epsilon=2/(3d_0)$; then $M/A_0\le1+\epsilon$. Saturation gives $k<2r(1+\epsilon)<2r+1$, with $k$ odd. In the maximal band $k=2r-1$, the ratio of smallest to largest new prime is greater than
$$
 \frac{2r-1}{2(1+\epsilon)}-(r-1)\ge\frac5{16}.
$$
Also $p_1<4M/(3d_0)$, $s_W>D$ by the bound on $r$, and $S/D\ge 2W/d_0-1>199$ from monotonicity of the index. These imply the arbitrary-block grouping margins. Hence the whole maximal normalized-deficiency band is excluded at arbitrary exponents and predecessor rank.

Even without 3 in the old seed, that same maximal band is excluded by the spacing-$\delta$ version if $\delta\le d_0/2$ and the low-excess certificate holds. Specifically $p_1<4M/(3d_0)$ gives $\delta p_1<2M/3<A_0,S$, and $s_W/\delta>198>R$. This is a rank-free exclusion for an explicitly quantified band, not a restriction on the number of distinct primes in all odd candidates.

**Evidence and attribution.** The director derived the seed transfer, composition-slice fold and band bound. Team Nonexistence independently audited the row induction, roughness-free old-gap test, span conditions and maximal band. Team Existence found and verified real alternate seed controls, including multiple new $h$ values; those are controls, not actual recovered extensions or odd weird witnesses. Claude Duet's earlier joint and half-deficiency carries are antecedents. No broader conclusions follow without the predecessor coverage hypotheses.
