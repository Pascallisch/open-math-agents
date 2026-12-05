# Repeated-pair repair and the 105-prime limiting shell

This strengthens the close-pair work over $C=906465$. The original Erdős problem remains open. Write $P(W)$ for the set of sums of distinct proper divisors of $W$, $s(W)=\sigma(W)-W$, and $\Delta(P)$ for the maximum spacing of a finite set, or zero for a singleton. Use the inherited radius $g=92$. The exact $C$ certificate has $s(C)=786975$, $[g,s(C)-g]\subseteq P(C)$, and lower missing values $2,14,17,70,73,85,88,91$, with no two at distance two. Also $\gcd(2C,\sigma(C))=210$.

**Conclusions.**

1. At a deficient prefix $W$ which is a unitary extension of $C$ and retains $[g,s(W)-g]\subseteq P(W)$ and $\Delta\le2$, put $L=s(W)-183$. Every fresh pair $L/2<q<r$, $q\le L$, $r-q\le L$ restores the same interval radius after appending **both powers with any positive exponents**. This covers the entire previous $q\le786792$ rectangle over $C$ without the earlier extra restriction on $\delta=r-q$ and without requiring singleton blocks.
2. In that initial-pair family, a weird completion must at the first later failed fold have **at least 106 further distinct primes**, every one greater than $60898145508610371$. This replaces 53. It does not rule out longer far tails or arbitrary first-pair geometry.

## 1. Close pairs and repeated exponents

Write $s=s(W)$, $\sigma=W+s$, $D=W-s>0$. Then $s/W\ge786975/906465>.868$ and $210\mid D$. The seed makes $\sigma(W)$ even while $W$ is odd, so $L$ is even. The old low attainable values persist from $C$, so the low missing set of $W$ is contained in that of $C$. Reflections and the given center show there are no two missing values at distance two. A two-gap $t,t+2$ in $P(W)$ therefore has $t-1\in P(W)$, because $1$ is always attainable.

Begin with singleton $q,r$. In the whole-row set $[g,s-g]+qP(W)+\{0,r\}$, one-gap jumps in the $q$ offsets already join since $q\le L$. At a two-gap, relative to $qt$, the singleton $r$ supplies extra offsets $\delta$ and $q+\delta$ via $q(t-1)+r$ and $qt+r$. If $\delta\le q$, the ordered offsets $0,\delta,q+\delta,2q$ have all gaps $\le L$; if $\delta>q$, use $0,\delta,2q$, which also works. These rows yield at least $[g,qs+s-g]$.

For the center, Duet's three-row Lemma J has $k=0$ and $F=184q+92(\delta+1)<368q$, since $L<2q$ and $L$ is even. Adding full singleton coins requires $\max(q-1,\delta-1)W\le(1+q+r)s-2F+1$. The right side is at least $(q+r)(s-368)+s+1$, which exceeds $rW$ since $r<3q$ and $s/W>.868$, $W\ge C$. For the crossed product row, $2qr\le(4s/3)(q+r)$ since $q\le s,r\le2s$. Hence $2qr\le\sigma(1+q+r)-2F+1$ by $\sigma-4s/3=W-s/3>2W/3$ and $2F<368(q+r)$. The whole-row overlap gives $[F,s(Wqr)-F]$. The low interval reaches $F$, and reflection yields radius $g$.

We use two local gap facts to raise either exponent. For finite sets $A,B$ starting at zero, $\Delta(A+B)\le\max(\Delta(A),\Delta(B)-\max A)$: thicken by an interval of that width to see the translated spans join. Let $Y(H)=P(H)+\{0,H\}$ denote all divisor subset sums. Then $\Delta(Y(H))\le\max(\Delta(P(H)),H-s(H),0)$. Define
$$
 G_r=\max(2,D,2r-\sigma).
$$
For any $b\ge1$,
$$
 \Delta(P(Wr^b))\le r^{b-1}G_r,\qquad s(Wr^b)\ge r^b s.
$$
Induct using $P(Wr^b)=Y(Wr^{b-1})+r^b P(W)$, $\sigma(Wr^{b-1})\ge r^{b-1}\sigma(W)$ and $2Wr^{b-1}-\sigma(Wr^{b-1})\le r^{b-1}D$.

Now if $N=Wp^a r^b$ has a center of radius $f$, raising $p$ uses the disjoint addition of $p^{a+1}P(Wr^b)$ and then $\{0,N\}$. It suffices for the first that
$$
                         pG_r+2f-1\le r s.
$$
Indeed $p^{a+1}\Delta(P(Wr^b))\le p^a r^{b-1}(pG_r)\le s(N)-2f+1$. The resulting centered interval has length at least $s(N)+p^{a+1}s(Wr^b)-2f+1$. The new row alone has total $p^{a+1}s(Wr^b)\ge p(s/W)N>2N$, so the added coin $N$ joins if $2f-1\le N$. The upper endpoint after both additions is $s(Np)-f$.

For $f=g$, $G_q=D$ since $q\le L<s$, and $rD\le3qD$, with $q(s-3D)>183$. For raising $q$, if $G_r=D$ the overlap is immediate from $q\le r$. Otherwise
$$
 \frac{qG_r}{r}=q(2-\sigma/r)\le2L-\sigma/2=s-D/2-366.
$$
This also leaves more than 183 units of overlap. Hence both exponents raise in any order, preserving the radius. Low holes still only disappear and high holes reflect the low ones. The max-gap facts extend the earlier project's *core-pair-repair* argument for more specialized seeds. A director's exact replay and the literature scout's 539 small checks distinguish these sufficient overlap inequalities from automatic persistence of an arbitrary center.

## 2. First failure with at most 105 remaining primes

First fold primes normally whenever $2p\le s(W)-183$ using the earlier arbitrary-power rule. If a hypothetical weird completion encounters a first failed fold, call that prime $q$, write $t$ for the remaining number of distinct primes, and let $W$ be its preceding processed prefix. It is deficient: a nondeficient prefix with the center already has its positive excess represented (multiples of 210 exceed $g$), or is perfect, and in either case its multiples are semiperfect.

The earlier rank inequality gives
$$
 t>\frac{D(W-D-183)}{4W}.
$$
The present $W\ge W_0=140289176831443395$, $D/W\le1-s(C)/C$, and $D$ is a multiple of 210. The right side increases with $D$ throughout that range. If $t\le105$, exact comparison at $D=630$ excludes every $D\ge630$, leaving $210$ or $420$. By relative abundance,
$$
 \frac{D}{2W}<\sum_{p\mid N/W}\frac1p\le \frac1q+\frac{t-1}{r}
$$
where $r$ is the next remaining prime (the lower bound already gives more than one). Also $q>L/2>.499W$ in these two deficiency cases. For $D=420$, $q< W/2<L$, and $r<.51W$, so the proved pair repair applies. For $D=210$ and $q\le L$, $r<1.02W$ and $r-q<L$, so again repair applies. This consumes both complete prime blocks. The next failure, if any, still satisfies the same invariant and has no larger remaining count. It remains to treat $D=210$ and $q>L$.

## 3. The limiting shell at $q>L$

Here $L=W-393$, and $t>105L/W$ forces $t=105$. Abundance also gives $q<W$. If all remaining prime bases are $p_i=W+c_i$, then
$$
 \frac1{p_i}>\frac{105}{W}-\frac{104}{W-393},\qquad -392\le c_i\le40872 .
$$
For the upper bound solve the displayed inequality and use $W\ge W_0$, then use even parity. The $c_i$ are distinct even integers. In particular all prime bases are between $.999W$ and $1.001W$.

In this case set $k=\lceil(q-L)/(r-q)\rceil\le197$, so the J radius $F=q(184+k)+92(r-q+1)<400W$. The three-row overlap follows from $(1+q+r)s-2F+1>1.99W^2$ versus $W\max(q,r-q)<1.001W^2$. The fourth-row overlap follows from $2qr\le1.001W(q+r)$ and $\sigma>1.999W$. Thus there is a center of radius $F$ at the singleton pair, though the small fringe need not be filled. Raise both exponents by the preceding top-row rule at radius $f=F$: $G_q,G_r<.003W$, and both $pG_{\rm other}+2F-1\le {\rm other}\cdot s$ inequalities hold. Since $F<400W$ and every later prime is $<1.001W$, at every subsequent prefix $Z$ the bounds $s(Z)\ge qr\,s(W)>.99W^3$, $\Delta(P(Z))\le F$ and $s(Z)/Z>.999$ imply both standard fresh-prime overlap conditions. The final center of radius $F$ therefore exists for all exponents.

Now use the **actual** abundance. Let $b_j$ count tail exponents equal to $j$. Expanding $\log(I(N)/2)$ in $1/W$ gives
$$
 \log(I(N)/2)=\frac{A_2}{W^2}+\frac{A_3}{W^3}+R,
$$
where
$$
 A_2=-5460-\sum_i c_i-b_1,\qquad
 A_3=-385840+\sum_i c_i^2-\sum_i c_i+
               2\sum_{a_i=1}c_i-b_2.
$$
Indeed use $\log(1-105/W)$ from the prefix and $\log(1+c_i/W)-\log(1+(c_i-1)/W)+\log(1-(W+c_i)^{-a_i-1})$ from each block. The ordinary logarithms have total remainder at most $422\cdot41001^4/W^4$. For the finite-exponent logarithms, exponent 1 adds $-W^{-2}+2c_i W^{-3}$ with remainder at most $(48c_i^2+32)/W^4$; exponent 2 adds $-W^{-3}$ with remainder at most $(48|c_i|+128)/W^4$; exponent at least 3 has absolute value at most $32/W^4$. These follow from the Taylor remainder on $|c_i/W|<1/2$ and $|\log(1-u)+u|\le2u^2$. In total $|R|<2\cdot10^{21}/W^4$ and $|A_3|<2\cdot10^{11}$.

If integer $A_2<0$ the expression is negative, contradicting abundance. If $A_2>0$ its leading term dominates. If $A_2=0$, distinct even offsets force variance $\sum (c_i-\bar c)^2\ge105(105^2-1)/3$ by the pairwise difference formula. Also $\sum c_i=-5460-b_1$. Hence $\sum c_i^2\ge669760$, and $c_i\ge-392$ gives $A_3\ge206955$. In either positive case the displayed error bounds imply $\log(I(N)/2)>1/(2W^3)$. Consequently the actual excess satisfies $E>N/W^3>400W>F$ because there are 105 tail primes above $W/2$. As $N>F$, the full center represents $E$ and $N$ is semiperfect.

With the shell case closed, every failed fold with at most 105 remaining primes either yields an immediate semiperfect completion or rejoins two full blocks and reduces the remaining count. The iteration excludes all such weird candidates. The minimum $W_0$ and $s(X)$ at the first late failure give the unchanged lower cutoff $60898145508610371$ for the remaining primes. Nothing here excludes 106 or more such primes.

Priority: the double-shift low repair is Team Existence’s contribution expanding Duet’s central bridge; the director extended the bound to either exponent, then used deficiency divisibility, saturation and the limiting-shell Taylor test. The literature scout checked the gap formula, code controls and priority; Team Nonexistence independently checked the threshold forcing, the arithmetical shell expansion and the full repeated-row argument with its hypotheses. The project’s earlier max-gap core folded some repeated-pair families under stronger constraints. In particular, do not cite this work as a proof that a restored center is always exponent-stable or that the complete original problem is solved.
