# Wide-ratio repair for two irregular terminal blocks

This is a conditional exclusion in the recovered 906465 family, not a resolution of Erdős 470(i). All center, spacing and size hypotheses are those of the [one-terminal theorem](../terminal-local-window/recovered-one-terminal.md). In addition require that the proper-divisor subset sums of its recovered $W$ have maximum spacing at most two, as in the previously checked recovery. Write $S=\sigma(M)$, $s=S-M$, $D=2M-S$ and $A_0=s-2F+1$.

**Result.** Suppose $MP^a Q^b$ is abundant, where $P<Q$ are fresh odd primes, $a,b\ge1$, and $210P>A_0$. If $Q/P\le s(W)/2$, it is semiperfect. Without that ratio restriction, every putative weird example in this geometry still has an abundant weird divisor on the same $M,P,Q$ with both exponents at most three. The proof leaves open the lopsided ratio $Q/P>s(W)/2$, and it does not require that the intermediate $MP^a$ retain its center.

## Deficiency and exterior primes

Suppose there is a weird completion. Saturation of both primes gives
$$
 D<2M(1/P+1/Q-1/(PQ))<4M/P<840M/A_0<843,
$$
where $M=A_0+D+2F-1\le(1+2/630)A_0$. The normalized deficiency $D/210$ is coprime to $8064$ because it is congruent to $8633V\pmod{8064}$ in the unitary seed $M=906465V$. This forces $D=210$. Put $L=M/105$, so $S=210(L-1)$ and $L\equiv1\pmod{8064}$ by the same exact seed equation. The single-block theorem makes any abundant $MP$ semiperfect. Since $E(MP)=210(L-P-1)$, a weird completion must have $P=L+t$ with $t$ even and at least two: $L-1$ is even and $L$ divides $M$. The exact first-block deficiency and remaining saturation bound are
$$
 D(MP^a)=210\left(1+t\sum_{j=0}^{a-1}P^j\right),\qquad
 Q<\frac{LP^a}{1+t\sum_{j=0}^{a-1}P^j}<\frac{LP}{t}.
$$
In particular $P<2L$, $Q/P<L/2$, and $Q<L(L+2)/2$.

## Uniform exponent truncation

The two fully saturated factors give the positive numerator
$$
 B=L(P+Q-1)-PQ=L(L-1)-t(Q-L).
$$
It is a multiple of four, since $L\equiv1\pmod4$ and $t,Q-L$ are even. Replacing two saturated factors by powers $(a,b)$ subtracts less than $(L-1)PQ(P^{-a-1}+Q^{-b-1})$ from this numerator. At $(3,2)$ this is less than $3/2$, since $Q<P L/2$ and $L<P<Q$. Thus an abundant completion with $a\ge3,b\ge2$ has an abundant divisor at $(3,2)$.

If one exponent is held fixed, the corresponding saturated numerator on the other axis is a positive even integer. The exact estimates are:
* Holding $a=1$ and replacing saturated $Q$ by $Q^2$ costs $(L-1)(P+1)/Q^2<1$, from numerator $LP-(t+1)Q$.
* Holding $b=1$ and replacing saturated $P$ by $P^3$ costs $(L-1)(Q+1)/P^3<1$; here use $Q<PL/2$.
* Holding $a=2$ and replacing saturated $Q$ by $Q^3$ costs $(L-1)(P^2+P+1)/Q^3<1$, from numerator $LP^2-[P^2-(L-1)(P+1)]Q$.

The costs follow from the exact finite geometric factors. These cuts, keeping an exponent already smaller than the cut, leave only
$$
 (1,1),(1,2),(2,1),(2,2),(3,1),(2,3),(3,2).
$$
Each abundant completion has an abundant divisor among these boxes. If the original number is weird, so is every abundant divisor.

## Folding two large rows without a close-prime assumption

Denote the proper-$W$ subset sums by $A(W)$ and the full-$M$ subset sums by $Y(M)$. Both $A(M)$ and $Y(M)$ have maximum spacing at most 210: for the latter, join $A(M)$ and $M+A(M)$ across the gap $M-s(M)=210$. A useful greedy observation is that, if the sorted full divisors of $M$ are $d_i$, then
$$
 d_i-\sum_{j<i}d_j\le210 .
$$
Otherwise the two displayed endpoints would enclose an empty gap of more than 210 in $Y(M)$. At a scale $v$, an outside represented interval of length at least $210v$ can therefore be enlarged by all the row's divisor coins. This continues to hold when a subset of those coins was used earlier: remove those coins from the later insertion list, and count all of their values in the current interval's length. Inserting the remaining coins in increasing order meets the same spacing inequality.

Suppose an already represented interval has length at least $2u$, and full rows at two unused scales $u\le v$ satisfy
$$
 v/u\le s(W)/2,\qquad v/u\le L-1 .
$$
First join $uA(W)$, using its spacing two. Then join $vA(W)$, since the previous increment $u s(W)$ alone is at least $2v$. Finish the unused full-$M$ divisor coins of the $u$ row in sorted order with outside width at least $v s(W)\ge210u$. Finish the $v$ row likewise, now with outside width at least $u S\ge210v$. Thus both full rows extend the starting interval at its initial lower endpoint; no earlier coin is reused. For consecutive monomials in one total degree the scale ratio is $Q/P$. Its second bound above is automatic by $Q/P<L/2$.

## The lower grid, then the actual top-row excess

In any of the seven exponent boxes, process all full rows with scales $P^iQ^j$ for $0\le i\le a$, $0\le j\le b$, except the highest scale $w=P^aQ^b$. Start with the proper center $[F,s-F]$, take the two degree-one rows by the grouping lemma, add the unused root coin $M$, and continue in increasing total degree. Within a degree, process monomials in increasing scale. When there are at least two, group the first two. The smallest $u$ has a $P$-parent $u/P$ in the preceding degree (that first row has positive $P$ exponent), giving width at least $S u/P\ge2u$; for degree one use $A_0\ge2P$. Any later row in that degree follows singly, since its preceding same-degree row of weight $v/(Q/P)$ already contributes $S v/(Q/P)\ge210v$. The seven boxes have at least two lower rows in every nonzero total degree below the highest total degree. Hence after the lower rows there is one interval
$$
 [F,\ S(\sum_{i=0}^a\sum_{j=0}^b P^iQ^j-w)-F].
$$
All rows are disjoint by prime freshness. The actual excess is exactly its lower-row total minus $210w$. If $E\ge2F-1$, the entire top proper-$M$ row joins by spacing $210w$. The resulting center goes through $s(MP^aQ^b)-F$ and contains $E$. If $F\le E<2F-1$, the old proper-$M$ center already represents it (the size margin makes $s-F>2F-1$). If $0<E<F$, use the old low multiples; $W-105$ is impossible because the actual excess has 2-adic valuation one. Thus every abundant truncated number is semiperfect, and its multiples are semiperfect. This contradicts any weird original completion in the stated ratio band.

**Scope and attribution.** The director derived the small-deficiency reduction, uniform exponent truncation, and weighted-row grouping from exact gaps. Team Nonexistence independently audited the saturation arithmetic, row disjointness, both the comparable and wider-ratio folds, and the initial and final interval bounds. Claude Duet and Team Existence supplied antecedent joint-center and fringe tools. The hypotheses here include an exact recovered deficiency-210 prefix and its coverage; no actual such seed, odd witness, or exclusion outside those hypotheses is asserted.
