# No last prime power after a recovered center with bounded gaps

This is a rank-free extension of the [local terminal window theorem](terminal-local-window.md) within a specified recovered family. It does not assume a fixed number of prime factors or a bound on their exponents. It does require the stated coverage of the predecessor.

Let $C=906465$. Write $W=CV_0$ for an odd unitary extension with $D(W)=2W-\sigma(W)=210$. Let $M=WU$ be another odd unitary extension, deficient, with $D=2M-\sigma(M)$, $s=\sigma(M)-M$ and $A$ its proper-divisor subset sums. Suppose:
* $[F,s-F]\subseteq A$ with $1\le F<M$ and the interval nonempty.
* $A$ has maximum successive spacing at most 210, and contains every positive multiple of 210 below $F$, except possibly $W-105$.
* $s-2F+1\ge630(F+D)$.

Then for **every fresh odd prime $P$ and every $a\ge1$**, if $MP^a$ is abundant, it is semiperfect. In particular no odd weird completion of such a predecessor uses just one more prime base.

The low-multiple hypothesis is furnished, for instance, by the old proper-$W$ interval $[92,W-302]$, its translate by $W$, and the earlier three-prime bridge when it joins the second interval and reaches $F$. The only multiple of 210 between the first two intervals is $W-105$ because $W\equiv105\bmod210$. The spacing hypothesis follows in that family if the low bridge also joins the center of $M$ and the two old rows have spacing at most 2, by reflection at $s$. These conditions are not asserted for every unitary multiple of $C$.

## The sole low arithmetic exception never occurs

The seed has $\sigma(C)=1693440$, divisible by $256$ and by $210$. For every odd unitary multiple $X$ of $C$,
$$
 210\mid(\sigma(X)-2X),\qquad \nu_2(\sigma(X)-2X)=1.
$$
The second holds because $\sigma(X)\equiv0\pmod{256}$ and $2X\equiv2\pmod4$. Writing $W=105K$ gives $\sigma(W)=210(K-1)$ and hence $128\mid K-1$. Therefore $W-105=105(K-1)$ cannot be an actual excess of any such $X$. This uses neither the size of the later primes nor matching their normalized deficiency. It follows that every *actual positive* excess less than $F$, for any odd unitary completion of $M$, is represented already by proper divisors of $M$.

## The two prime ranges overlap

Given an abundant $MP^a$, $T=2M-DP>0$. Also $D\ge210$ by divisibility and strict deficiency.

If $P\ge3(F+D)$, apply the large-prime local theorem. When the singleton excess is positive, either it lies below $F$ and is represented by the preceding congruence and low coverage, or it is represented by the two center intervals and the possible single coin $P$. Thus the singleton is semiperfect and all higher powers inherit it. If the singleton excess is nonpositive, the local window $[T-D,T-1]$ contains 0, since $T>0$. Then every power from exponent two is semiperfect. The equality $T=D$ already gives a perfect singleton.

If $210P\le s-2F+1$, use just the proper-$M$ rows scaled by $1,P,\ldots,P^a$. Their subset-sum spacing at scale $P^j$ is at most $210P^j$, and
$$
 210P^j\le P^{j-1}(s-2F+1)
 \le s\sum_{i<j} P^i-2F+1 .
$$
Induction fills $[F,s\sum_{i=0}^aP^i-F]$. The upper endpoint exceeds the actual excess, since the difference before subtracting $F$ is $M(2P^a-\sum_{i=0}^aP^i)>F$ for $P\ge3$. This represents $E\ge F$, and low $E$ was already handled by the exact congruence. Finally, the hypothesis $s-2F+1\ge630(F+D)$ ensures any prime not in the large range is in the small one.

**Attribution.** The director combined the seed's exact 2-adic arithmetic, the new local-window theorem and the inherited proper-row fold. Team Nonexistence independently audited the arithmetic, additive coverage hypotheses and overlap. Claude Duet's joint center and Team Existence's fringe work are antecedents of the coverage hypotheses, not claims that all predecessors satisfy them. The open obstacle is producing comparable coverage at a general predecessor, including after a first failed fold with multiple irregular exterior prime blocks.
