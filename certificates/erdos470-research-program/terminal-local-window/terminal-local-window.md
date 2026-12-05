# A short divisor-sum window decides centered prime-power completions

Let $M$ be deficient, with $D=2M-\sigma(M)>0$, $S=\sigma(M)$, and $s=S-M$. Let $P$ be prime with $P\nmid M$, and $T=2M-DP$. Let $A$ and $Y$ be the proper- and full-divisor subset sums of $M$, respectively. Use the exact excess identity from the [fixed-terminal reachability proof](../fixed-terminal-reachability/fixed-terminal-reachability.md). No odd weird number is claimed here.

## An obstruction using only a local gap

Under $0<T<P$, the alternative carry $u=D-c$ starts at zero, has an edge $u\to v$ when $Pv-u\in Y$, and accepts at $u$ when $u-D\in A$. The edge formula follows by taking complements in $Y$ about $S=T+D(P-1)$. All reachable states are in $0$ through $D$. Indeed their nonnegativity follows from the state bounds of the preceding proof and $T<P$, and $v\ge D+1$ would make $Pv-u>S$ for $u\le D$. Only $D$ accepts.

For $D\ge2$, $T<P<2M/D\le M$. An edge from a predecessor $0\le u<D$ into $D$ exists precisely when $T-D+u\in A$: take its complement in $S$, and note that all candidate complements are below $M$. Consequently,
$$
 A\cap[T-D,T-1]=\varnothing
 \quad\Longrightarrow\quad
 \text{every abundant }MP^a\text{ is weird}.
$$
This implication requires no interval in the divisor-sum set elsewhere. It only certifies the absence of a final edge, not the absence of departures from zero. It can therefore be used alongside, rather than in place of, the earlier zero-sum-free criterion. For instance, if $\lambda$ is the least prime divisor of odd $M$, a sufficient numerical condition is
$$
 D+2\le 2M-DP\le\lambda,qquad 2M-DP<P.
$$
Indeed only 0 and 1 can be proper-divisor sums below $\lambda$, and the whole obstructing window is between 2 and $\lambda-1$. This is only a conditional construction. No odd $M,P$ satisfying these arithmetic conditions is exhibited.

## With a center, the test becomes exact

Suppose $D\ge3$ and $[F,s-F]\subseteq A$. Assume one of these explicit margins in addition to $0<T<P$:
$$
 \begin{array}{ll}
   P-T/2\ge F+D,&D\text{ even},\\
   (P-T)/2\ge F+D,&D\text{ odd}.
 \end{array}
$$
Then the **first semiperfect exponent** is determined as follows:
1. It is 1 if $T-D\in A$.
2. Otherwise it is 2 if $A\cap[T-D,T-1]\ne\varnothing$.
3. Otherwise no exponent is semiperfect, and every abundant power is weird.

To prove the new direction, note that $Y=A\cup(M+A)$ contains both the centered interval and its translate by $M$. If $D=2h$, the values $Pv-u$ for $0\le u<D$ and $1\le v<h$ lie in the first interval. For $h<v<D$ they lie in the second. This uses $hP=M-T/2$, the stated margin, and the nearest endpoints $v=1,h-1,h+1,D-1$. So every interior vertex other than $h$ is reachable immediately. If a final-edge witness is $T-h$, toggle the inclusion of divisor 1 in its proper-divisor representation. One obtains $T-h-1$ or $T-h+1$. Both are in the required range because $h\ge2$, and respectively correspond to the immediately reachable states $h-1$ and $h+1$. Thus any final edge can be used by exponent 2. When $D=2h+1$, instead use $hP=M-(P+T)/2$ and $(h+1)P=M+(P-T)/2$. The odd margin puts all interior vertices in the two interval bands, with no exception. A first step straight into $D$ is possible exactly in case 1, which also includes perfect $MP$. Otherwise the criteria are exact.

In particular a centered core in this regime with $0<T<D$ cannot yield a weird repeated power: 0 belongs to the small window. This removes all high powers at once without any bound on the rank of $M$.

## Very large final primes: no proximity assumption needed

For a centered predecessor with $D\ge3$, assume $T>0$ and $P\ge3(F+D)$. Put $E_1=T-D$. If $E_1\ge F$, the product $MP$ is already semiperfect. Indeed $E_1=S-DP\le S-F$, and the two row-zero intervals $[F,s-F]$ and $[M+F,S-F]$ cover that range except for the gap $(s-F,M+F)$. In the gap, $DP<M+F$, hence $M-P>(D-1)P-F$. Together with $P\ge3(F+D)$ this gives $E_1-P\in[F,s-F]$. Use the additional proper divisor $P$ with that representation. If $E_1<F$, then $0<T<F+D\le P/3$, and the earlier margins for both parity cases automatically hold. This classifies every exponent for the whole stated large-prime regime, not just primes assumed close to $2M/D$.

If also $F\le D$, all repeated powers $MP^a$ are semiperfect. When $E_1\ge F$ this is inherited from $MP$. For $0<E_1<F$ its window $[E_1,T-1]$ contains the represented sum $F$. For $E_1\le0$ the same window contains 0 because $T>0$. The two-exponent theorem applies in both cases. This is a rank-independent nonexistence statement for the specified centered terminal family, not for arbitrary predecessors.

## Exact deficiency two, with no center hypothesis

For $D=2$, $M>1$, and $M/2<P<M$, put $k=M-P$. The exponent-one condition is that at least one of $2k-2$ and $2k-P-2$ belong to $A$. If not, the first semiperfect exponent is two precisely when
$$
 k-2\in A
 \quad\text{and}\quad
 \{2k-1,2k-P-1\}\cap A\ne\varnothing.
$$
Otherwise no exponent is semiperfect. Negative entries are absent. If $P>2M/3$, the terms involving $-P$ are automatically negative and may be ignored.

Indeed $S=2P+2k-2$ and $k<P$. From the start only 0, 1, 2 and 3 can be reached; states 2 and 3 are accepting (0 and 1 are proper-divisor sums), and no edge from $u\le3$ can reach 4 since $4P-3>S$. The only nontrivial intermediate is 1. The edge $0\to1$ is $P\in Y$, equivalently $k-2\in A$ by reflection in $s=M-2$, since $P<M$. Complementing the four edges to 2 and 3 in $S$ gives the four small targets above, all less than $M$. This proves the test. The even control $M=10,P=7$ gives weird 70 followed by semiperfect 350, and illustrates why the second exponent is needed.

## Evidence and prior scope

The older Team Existence modular divisor-digit report (the local historical source is research-race/existence/zero-free-forward.md) already gave the isolated-start modular criterion and conditional deficiency-two rays. That criterion is not new here. The new part is the general last-edge obstruction, the exact two-exponent collapse under explicit center margins, and the larger deficiency-two endpoint table. The director derived the complement proof and the divisor-1 collapse. Team Nonexistence independently audited the intervals and all threshold cases. Team Existence independently developed the companion isolated-start obstructions, including all heights for at most two odd prime bases. That companion result does not rule out a larger closed carry component.
