# The 106-prime escape cannot have a square-scale terminal prime

This is a partial exclusion for the prior recovered fringe over $C=906465$, not a solution to Erdős 470(i). Write $W$ for the last fully processed prefix before the first late escape. It is a unitary multiple of $C$, with all its new prime bases at least 393401. Its proper divisor subset sums have radius $g=92$ and maximum spacing 2. In particular $W\ge W_0=140289176831443395$. Write $s=s(W)=\sigma(W)-W$, $D=W-s$ and $L=s-183$. A hypothetical weird completion has $D>0$, $210\mid D$, and first escaping prime $q>L/2$. Suppose there are exactly 106 remaining distinct primes, all fresh and of arbitrary positive exponents, with largest $P$.

**Result.** The remaining weird case must have
$$
 D=210,\quad q>L,\quad P<W^2/20,\quad 2W-302<E<F<W^2/200.
$$
Here $F=q(184+k)+92(r-q+1)$, with $r$ the second remaining prime and $k=\lceil(q-L)/(r-q)\rceil$. The positive lower bound for the actual excess exploits the seed and its exact gcd, not a fixed-residue approximation. In particular the entire square-scale terminal regime $P\ge W^2/20$ is excluded at rank 106.

## Reduce the geometry and recover a center

As in the 105-prime proof, saturation gives
$$
 \frac{D}{2W}<\sum_{\ell}\frac1\ell
              \le \frac1q+\frac{105}{r},\qquad
 106>\frac{D(W-D-183)}{4W}.
$$
The right side of the second inequality is increasing on the relevant range $D/W\le1-s(C)/C$. It forces $D=210$ or $420$ (the bound at 630 exceeds 106). If $D=420$ then $q<(106/210)W<L$ and $r<.51W$ since $q>.499W$. For $D=210$ and $q\le L$, the same bound gives $r<1.02W$ and $r-q<L$. In both cases the existing repeated-pair repair consumes two complete blocks, and the at-most-105 result excludes weirdness thereafter (or the remaining folds all pass). Thus only $D=210,q>L$ continues.

Here $L=W-393$, and $\sum1/\ell>105/W$. It follows that
$$
 W-393<q<(106/105)W,\qquad r<1.01W,\qquad p_{105}<2.001W.
$$
For the second inequality, use $1/q+105/r>105/W$ and $1/q<1/(W-393)$. For the third, use $104/(W-393)+2/p_{105}>105/W$. In particular $q,r\in(.999W,1.01W)$ and $\delta=r-q<L$. The bound on $q-L$ with $\delta\ge2$ gives $k\le W/210+197$, so $F<W^2/200$. Duet's initial three-row length exceeds $1.98W^2$, which is enough for all singleton full-coin offsets. For the fourth row use $2qr\le1.01W(q+r)$ while $\sigma(W)>1.999W$ and $2F<W^2/100$. Thus the center at radius $F$ is valid.

For both initial powers, the project repeated-row bound gives $G_q,G_r=\max(2,D,2q-\sigma(W))$ or its $r$ counterpart, each $<.021W$. Therefore $qG_r+2F-1<r s$ and the swapped inequality also holds. The added old full coin joins each time as in the previous theorem. At all later prefixes through $M=W\prod_{i=1}^{105}p_i^{a_i}$, the gap is at most $F$, $s$ of the prefix exceeds $.99W^3$, and every later $p_i<2.001W$. Hence the usual full-row fold carries the radius $F$ all the way through 105 blocks.

## Cap the last prime and force its leading deficit coefficient

If $P<W^2/20$ the bound that follows is already automatic. Suppose instead $P\ge W^2/20$. Write $p_i=W+c_i$ for the other 105 primes. The reciprocal sum gives for each one
$$
 \frac1{p_i}>\frac{105}{W}-\frac{104}{W-393}-\frac{20}{W^2}.
$$
Thus $-392\le c_i\le40892$, using odd parity, and $q<W$ since $105/q>105/W-20/W^2$ gives $q<W+1$ while $W$ is composite. The tighter offsets give $F<400W$. Put $x=1/W$ and
$$
 \log(I(M)/2)=A_2x^2+a x^3+b x^4+c x^5+\cdots .
$$
The quadratic and cubic coefficients are those of the previous shell proof, now with $|c_i|<41000$. The bounds $|a|<2\cdot10^{11}$ and cubic remainder less than $2\cdot10^{21}/W^4$ still hold. If $A_2\ge0$, the strict positive surplus (including the previous variance argument when $A_2=0$) proves $E(M)>M/W^3>F$; $M$ and its multiples are then semiperfect. Thus $A_2\le-1$. Its integer magnitude is at most 20, since the maximum terminal index increment is $\log(P/(P-1))<1/(P-1)$, whereas $A_2\le-21$ gives a larger deficit. Write $A_2=-k_0$, $1\le k_0\le20$; this $k_0$ differs from the original pair parameter $k$.

Already the log deficit of $M$ exceeds $1/(2W^2)$, so $P<2W^2+1$. With this cap, the center at radius $F$ folds through all powers of $P$: $P F\ll W^4$ while $s(M)\gg (W-393)^{105}W$. Either proved cap on $P$ thus suffices to obtain a full center for $N$, implying $E<F$ whenever $N$ is weird. That does not decide whether the exact excess can lie below $F$.

## Separate the exact terminal threshold from every integer

Denote by $n_j$ the count of the 105 bounded-offset blocks of exponent $j$, and $T_2=\sum c_i^2$. From $A_2=-k_0$,
$$
 \sum c_i=-5460+k_0-n_1.
$$
Distinct even offsets have variance at least $385840$. The formula for $a$ gives $a>200000$ and $T_2\le a+462825<4a$. The negative offsets have magnitude at most 392, so the positive offsets have total at most 41160; consequently $T_2\le41160^2+105\cdot392^2$ and $a<1.73\cdot10^9$.

For each block, the fourth log coefficient of its saturated ratio is $-c_i^3+(3/2)c_i^2-c_i+1/4$, and the fifth is $c_i^4-2c_i^3+2c_i^2-c_i+1/5$. The finite-exponent corrections to these two coefficients are
$$
 \begin{array}{c|rr}
 a_i &\text{fourth}&\text{fifth}\\ \hline
 1&-3c_i^2-1/2&4c_i^3+2c_i\\
 2&3c_i&-6c_i^2\\
 3&-1&4c_i\\
 4&0&-1\\
 \ge5&0&0
 \end{array}
$$
and the prefix contributes $-105^4/4$ and $-105^5/5$. In particular
$$
 \begin{split}
 b &\ge -105^4/4-T_2^{3/2}-3T_2-4\sum |c_i|-200>-a^2/50,\\
 c &\ge -105^5/5-6T_2^{3/2}-6T_2-7\sum |c_i|-105>-a^3/10000.
 \end{split}
$$
For the final inequalities use $T_2<4a$, $\sum|c_i|\le\sqrt{105 T_2}<21\sqrt a$ and $a>200000$. The same explicit formulas and $|c_i|<41000$ give $|b|<10^{16}$ and $|c|<3\cdot10^{20}$.

Set $d=b+k_0^2/2$, $e=c-k_0 a$ and $K=a^3+2k_0 a b+k_0^2 c$. The exact power series for $I(M)/2$, namely $(1-105x)\prod_i \sum_{j=0}^{a_i}(x/(1+c_i x))^j$, has integer coefficients. Thus $a,d,e$ are integers since
$$
 1-I(M)/2=x^2(k_0-a x-d x^2-e x^3+O(x^4)).
$$
The coefficient bounds above give
$$
 K>a^3(1-2k_0/50-k_0^2/10000)\ge .16 a^3>10^{15},
 \qquad K<6\cdot10^{27}.
$$

For the error, on the complex circle $|x|=10^{-6}$ the rational product for $I(M)/2$ has absolute value less than 2, since $|x/(1+c_i x)|<2\cdot10^{-6}$. Cauchy's estimate bounds the original series tail after degree five by $3\cdot10^{36}/W^6$. Write
$$
 \rho=\frac{2M}{2M-\sigma(M)},\qquad
 T=\frac{W^2}{k_0}+\frac{aW}{k_0^2}+\frac{a^2+k_0d}{k_0^3}.
$$
Multiplying $k_0 T$ by $B_0=1-a/(k_0W)-d/(k_0W^2)-e/(k_0W^3)+R_0$, where $|R_0|\le3\cdot10^{36}/W^4$, gives
$$
 W^2-k_0T B_0=\frac{K}{k_0^3 W}+\mathcal R,\qquad
 |\mathcal R|\le10^{39}/W^2 .
$$
Indeed put $\alpha=a/k_0,\ \beta=d/k_0,\ \gamma=e/k_0$. The terms left after the displayed inverse coefficient are $(\alpha\gamma+(\alpha^2+\beta)\beta)/W^2$, $(\alpha^2+\beta)\gamma/W^3$, and $-k_0T R_0$. These are bounded directly by the constants above. After division by $k_0 B_0$ we obtain, for $W\ge10^{33}$,
$$
 10^9/W<\rho-T<1/(2\cdot8000).
$$
The denominator of rational $T$ divides $k_0^3\le8000$, so this is a separation of $\rho$ from **every** integer by more than $10^9/W$, even in the event $T$ is an integer.

This lower bound on $W$ is automatic here. If $W<10^{33}$, then $C(393401)^5>10^{33}$ shows at most four extra distinct prime bases in $W$; hence $I(W)\le I(C)(393401/393400)^4<1.9$. This contradicts $I(W)=2-210/W$ with $W\ge W_0$.

If a terminal integer $P\le\lfloor\rho\rfloor-1$, its singleton already has excess $D_M(\rho-1-P)$, where $D_M=2M-\sigma(M)\ge M/W^2$. It exceeds $10^9M/W^3$ and hence $F$, so the centered divisor window proves semiperfection. If $P\ge\lceil\rho\rceil$ its saturated factor cannot make $MP^a$ abundant. In the only remaining case $P=\lfloor\rho\rfloor$, a singleton is deficient, but exponent two already gives
$$
 I(MP^2)/2-1=\frac{\rho-P-(\rho-1)P^{-2}}{\rho(P-1)} .
$$
The main term in the numerator is $>10^9/W$ and the correction is $<800/W^2$, using $P\ge W^2/20$ and $\rho<2W^2$. Thus the actual excess of $MP^2$ exceeds $10^9M/(40W)>F$, and it is semiperfect, as are its later multiples. This completes the square-scale terminal exclusion.

## Exact bottom of the surviving excess band

Team Existence observed that the two old rows $P(W)$ and $W+P(W)$ cover every multiple of 210 between 210 and $2W-302$, with only the possible exception $E=W-105$. In fact $W=105K'$ for odd $K'$, and $\sigma(W)=210(K'-1)$. If that exception were the exact excess of $WU$, its normalized equation would give $(K'-1)(2\sigma(U)-1)=2K'U$, hence $(K'-1)/2\mid U$. This divisor is greater than one and less than every tail prime $q>W-393$, impossible. Thus a weird $N$ can only lie in the stated remaining band $2W-302<E<F$.

**Attribution and scope.** The director combined the rank geometry, center propagation, integer-coefficient separation and cutoff. Team Nonexistence independently found the forced negative second coefficient and audited the terminal case split and expansion. The literature scout independently audited the terminal inverse and priority. Team Existence supplied the exact primary-row gap contradiction. This result leaves open ranks at least 107, the rank-106 moderate-prime regime $P<W^2/20$, earlier geometries outside the recovered fringe, and the original general question.
