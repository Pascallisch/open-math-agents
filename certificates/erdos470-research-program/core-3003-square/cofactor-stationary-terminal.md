# Two singleton primes on a stationary deficient-perfect core

Team Existence, 4 December 2026. Put $V=3003^2=9018009$, $\gamma=819$, $S_0=V-\gamma=9017190$ and $w_0=V/\gamma=11011$. Let $W=Vz^2$ with $\gcd(z,V)=1$, $W=\gamma w$ and **actual** $\sigma(W)=2W-\gamma$. Assume $w\ge4V^2$. Suppose the proper divisors of $W$ represent every multiple of $\gamma$ through their sum $s=W-\gamma$, and every integer in $[L,s-L]$. Suppose some prime $t\mid z$ satisfies $S_0-13<t\le2(S_0-13)$ and $L\le V+t+7$. The director's cluster construction and the aligned strengthening give these hypotheses on the indicated choices of $W$ whenever stationarity holds. [Cluster construction](prime-clusters.md) · [Prior two-prime reduction](core-410-cardinality.md)

Let $p<q$ be fresh odd primes and put $d=p-(2w-1)$. Suppose $d>0$ and $d^2<p$. Then **$Wpq$ is weird if and only if all primes of $z$ exceed $V$ and**

$$q=\left\lfloor\frac{p(2w-w_0)}{d}\right\rfloor.$$

Thus each permitted $p$ gives one possible second prime. The terminal exponents are both one. A stationary $W$ with $z>1$ satisfying the assumptions remains unknown.

## What the three divisor rows imply

Write $k=2w-1$ and $H=(\sigma(Wpq)-2Wpq)/\gamma=k(k+1)-(p-k)(q-k)$. The full divisors of $W$ represent every $\gamma a$ for $0\le a\le k$ by using the proper divisors and optionally $W$. Their distinct multiples by $1,p,q$ furnish three independent rows of proper divisors of $Wpq$. In particular, if $H>0$ has remainder at most $k$ on division by $p$, the first two rows represent the exact excess, since $H<k(k+1)<pk$.

Otherwise $H=pn-r$ with $1\le r<d$, and direct substitution gives

$$d(q+1)=p(2w-n)+r.$$

If $H\ge q$, put $v=q\bmod p$. For some $1\le a\le d-1$ one has $d(v+1)=ap+r$. From $p>d^2$ it follows that $d\le v<p-d$. Therefore $(H-q)\bmod p=p-r-v$ is between zero and $k$. The first two rows represent $\gamma(H-q)$, and the third represents $\gamma q$. This proves that weirdness requires $H<q$. Substituting in the displayed identity gives

$$p((d+1)n-2w)<(d+1)r-d<p,$$

so $n\le2w/(d+1)\le2w/3$.

Let $F$ be the sumset of the full divisors of $W$. If the open interval $(\gamma(n-1),\gamma n)$ contains any $x\in F$, write $x=\gamma n-j$, $1\le j<\gamma$. To represent $\gamma H$ with the $1,p$ rows, the remaining amount is $pj-\gamma r$. Its distance from $2wj$ is at most $\gamma(d-1)$. Since $\gamma$ is odd, the values $2wj$ are at distance at least $w$ from $W$. They also lie at least $2w$ from each endpoint $0,2W$. The assumptions give $d\le2\sqrt w$, $\gamma d\le w/w_0$, $L<3V$ and $w>L+\gamma d$. Accordingly $pj-\gamma r$ belongs to $[L,s-L]$ or $W+[L,s-L]$, both contained in $F$. Such an interior $x$ excludes weirdness.

## The only possible empty interval

Because $n\le2w/3$, the upper endpoint $\gamma n$ is below $s-L$. An aligned interval with $\gamma n-1\ge L$ therefore contains an element of $F$ in its interior. Below $L$, use the full divisors of $V$, with sumset $F_0$, and the separate divisor $t$. Thus $F$ contains $F_0$ and $t+F_0$. The only gap of length $\gamma$ between consecutive points of $F_0$ is $(S_0,V)$. All other gaps have length at most three. Translation by $t$ makes the gap endpoints nonmultiples of $\gamma$. The two ranges $[0,V+S_0]$ and $[t,t+V+S_0]$ overlap by at least 845. They contain every length-$\gamma$ interval with upper endpoint at most $L+1$ in at least one of the two ranges. It follows that the only possible empty aligned interval is $(S_0,V)$, and $n=w_0$. [Actual divisor intervals of V](core-fold.md)

This interval is empty precisely when every fresh prime factor of $z$ exceeds $V$. Indeed in that case only the divisors of $V$ can contribute to any amount below $V$. If a fresh prime $b<V$ exists, then $S_0+b$ is in the open gap whenever $b<\gamma$. For $\gamma\le b\le V-8$, the translate $b+[7,S_0-7]$ meets the gap. For $V-7\le b<V$ the singleton $b$ suffices.

Since $p(2w-w_0)$ is odd and $d$ is even, its remainder modulo $d$ is nonzero. The equation for $q+1$ at $n=w_0$ therefore gives exactly the stated floor. Conversely take this $q$ and put $r=d(q+1)-p(2w-w_0)$. Then $1\le r<d$, $H=pw_0-r>0$ and the true excess is $pV-\gamma r$. As $Vd\le 2V\sqrt{w}\le w$, the floor formula gives $q>pV>\gamma H$. Hence a divisor involving $q$ cannot be used. If $x$ is the sum of the unscaled coefficients chosen on the $p$ row, the actual gap gives either $x\le S_0$ or $x\ge V$. In the first case the required unscaled remainder is at least $\gamma(p-r)>\gamma k=\sigma(W)$. In the second case $px$ exceeds the target. The excess has no representation and the abundant odd integer $Wpq$ is weird.

## First admissible distance and actual controls

The values $d=2,8,12,14$ make $p$ divisible by $3,7,11,13$, respectively. For $d=4,6,10$ the requisite odd $q$ would force $r\equiv-p(2w-w_0)\pmod{2d}$, whose possible least nonnegative residues over $w=w_0z^2$, $\gcd(z,3003)=1$, are respectively $5$, $11$ and $11,19$. Each exceeds $d-1$. At $d=16$ the residue is always one. The first possible pair is therefore

$$p=2w+15,\qquad q=\frac{(2w+15)(2w-11011)-15}{16}.$$

The stationary condition on the square $B=z^2$ is the exact equation $B-22021(\sigma(B)-B)=1$. For actual $W=V$ it holds, and the same formula gives primes $p=22037$, $q=15165587$. Here $w=w_0$ is below the theorem's size range. The true positive excess $198729863514$ is represented, since its normalized value is $17905+10322p+q$.

Two larger calculations have certified prime outputs and an empty original gap. In the first take $M=\operatorname{lcm}(22021,1,\ldots,43)$ and $z=1579M-1$. Its exact stationarity discrepancy $B-22021(\sigma(B)-B)-1=(z+1)(z-22022)$ is nonzero and divisible by $M$. A 55-digit and a 109-digit prime occur at the prescribed terminal formulas. This one-prime extension also lacks the full normalized divisor grid.

The second uses 12 actual squared primes between 9028609 and 12596011 in the director's cluster plus $3957834329^2$. Every new prime is $-1$ modulo $44042$. Thus $W$ and $\sigma(W)$ both give the correct stationary congruence modulo $44042$. The cluster supplies the whole normalized grid and the ordinary central interval at $L\le V+7$. Both persist after attaching the thirteenth prime $b$ twice. Indeed the full proper-divisor sumset of the preceding factor $U$ has largest gap at most $\gamma$ and center $[L,s(U)-L]$. To adjoin $b$, append the coin $U$ after or before the $b$-scaled list of proper divisors as follows. Translate the center by the $b$-scaled list first, possible because $b\gamma\le s(U)-2L+1$. Append $U$ next, since $U\le(1+b)s(U)-2L+1$. To raise the exponent to two, the new batch consists of $Ub$ and $b^2$ times the original proper divisors. The previous width is at least $b(s(U)-2L+1)$, which suffices for $b^2\gamma$. The remaining coin fits by the same inequality. Low $\gamma$-multiples persist and reflection gives the full grid on each complete proper-divisor list. The prescribed 193-digit and 384-digit outputs are prime. The exact stationarity discrepancy is positive, and the true product is deficient. [Python arithmetic and interval replay](cofactor_stationary_terminals.py) · [Exact results](cofactor-stationary-terminals.json) · [Independent prime-certificate verifier](cofactor_stationary_terminals.gp) · [Complete PARI prime certificates](cofactor-stationary-terminal-primecards.gp.dat)
