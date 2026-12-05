# A common divisor of a seed and its divisor sum forces many large prime divisors

Write $s(H)=\sigma(H)-H$. Let $H$ be odd and deficient, $F=s(H)$, and let $A(H)$ be the sums of distinct proper divisors, including zero. Suppose $c,L$ are positive integers with $H\ge c$, $F\ge 2c$, and

* $[c,F-c]\cap\mathbb Z\subseteq A(H)$, and successive values in $A(H)$ differ by at most $L$.
* $4F-2c+1\ge H$.
* Some $g\mid\gcd(H,\sigma(H))$ has every positive multiple below $c$ in $A(H)$. This last condition holds automatically for $g\ge c$.

Let $N=HM$ be odd weird with $\gcd(H,M)=1$. There is a proper prefix $W$ starting with $H$ and including all prime powers of $M$ below a certain prime. It is deficient. Every one of the $t$ remaining primes $p$ satisfies
$$
  p>\frac{s(W)-2c+1}{L}\ \ge\ \frac{F-2c+1}{L},\qquad
  t>\frac{(2W-\sigma(W))(s(W)-2c+1)}{2LW}
  \ \ge\ \frac{g(F-2c+1)}{2LH}.
$$
The construction applies equally to primitive and imprimitive odd weird integers.

## Proof

Assume a processed prefix $W$ retains these additive properties. Write $F_W=s(W)$ and $A=A(W)$. If a fresh $p$ passes $pL\le F_W-2c+1$, first use the disjoint rows of the old proper divisors scaled by $1,p,\ldots,p^e$. At row $j$ the center already covered has length $F_W(1+\cdots+p^{j-1})-2c+1\ge p^{j-1}(F_W-2c+1)$. Offsets in $p^j A$ have maximum spacing $p^j L$. Hence the new centers join from $c$ through $F_W(1+\cdots+p^j)-c$. The old low sums persist and the high fringe reflects the low one.

The additional proper divisors $W,pW,\ldots,p^{e-1}W$ still have to be included. Since $s(W)/W\ge F/H$, the original $4F-2c+1\ge H$ implies $4F_W-2c+1\ge W$. As $p\ge3$, the center after the first stage has length at least $p^{e-1}((1+p)F_W-2c+1)\ge p^{e-1}W$. Each additional coin fits this length, and each extends the center by its value. We now cover $[c,s(Wp^e)-c]$. All old obtainable low values persist and the full bag is symmetric, so no spacing exceeds $L$. The condition on $g$ persists as well, since $g\mid Wp^e,\sigma(Wp^e)$.

Every processed prefix stays deficient. A perfect prefix represents itself. For an abundant prefix its positive excess $E=\sigma(W)-2W$ is a multiple of $g$ and satisfies $E\le s(W)-c$. The lower fringe and the center therefore represent $E$; complementing the selected proper divisors represents $W$. Multiples of a semiperfect number are semiperfect, by scaling every summand. Consequently an odd weird completion must encounter a first failing prime.

Put $d=2W-\sigma(W)>0$. For the remaining primes, abundance and multiplicativity give
$$
 \frac{d}{2W}<1-\prod_{p\mid N/W}(1-1/p)\le\sum_{p\mid N/W}\frac1p.
$$
Each remaining prime is at least the first failing prime, and $g\mid d$. Finally $(s(W)-2c+1)/W\ge(F-2c+1)/H$. This proves both inequalities.

## An explicit family on 3 and 7

For $H=3^a7^b$, $a\ge4$, $b\ge2$, the full proper sums have just the lower holes
$$
  2,5,6,14,15,18,23,26,42,45,54,126,135
$$
and their reflections in $s(H)$. Thus $c=136$, $L=3$; there are never three consecutive holes. For completeness, direct subset sums at $3969$ give the stated fringe and $s(3969)=2928$. When a new coin greater than 135 is at most $s-271$, it joins the middle to its translate, preserves the lower fringe, and creates just its upper reflection. At all subsequent rectangles $s(H)-271\ge 2H/3$. For $H\mapsto3H$, add the new row through $3H/7$ and then $H$. For $H\mapsto7H$, add the new row through $7H/27$, then $7H/9,H,7H/3$. At each addition the current interval is long enough, as checked by summing the displayed previous bounds. The new row's smallest element is at least 243 or 343, respectively. This reproduces the literature scout's earlier rectangle proof.

For any $j\ge1$, suppose the **exact** exponents satisfy
$$
  6\cdot7^j\mid a+1,\qquad 3^{j+1}\mid b+1.
$$
Then $g=21^{j+1}$ divides both $H$ and $\sigma(H)$. The factors in $\sigma(7^b)$ supply $3^{j+1}$ by the lifting-the-exponent formula, and in $\sigma(3^a)$ the identity $v_7(3^6-1)=1$ supplies $7^{j+1}$. Hence $g>135$. Every such odd weird $N$ has at least $\lceil g/6\rceil$ distinct primes greater than $(s(H)-271)/3$.

Indeed $d\le(1-2928/3969)W$ and $W\ge3969$, so $x(W-x-271)$ increases up through $x=d$. Since $d\ge g$, the sharper preceding bound gives $t>g/6-g(g+271)/(6W)>(g-1)/6$. Here the exponents already imply $H\ge3g^2$ and $g\ge441$. For $a=41,b=8$ the common divisor is 441. A candidate then needs at least **74 distinct primes greater than 52564888457611266891346976**. This number is the floor of the rational prime threshold. [Exact integer checks](check_common_gap.py)

## Seed supports whose smallest prime is arbitrarily large

Fix any finite set $P$ of at least two odd primes, second smallest $p_2$, with $2-1/p_2<J=\prod_{p\in P}p/(p-1)<2$. The previously established finite rectangle criterion gives a constant $c=c(P)$ such that all sufficiently large exponent vectors have the full proper center above. One may take $L=c$ because zero and the center occur and the full bag is symmetric. The criterion and its finite verification are in the accompanying [proper rectangle proof](rectangular-criterion.md). It uses Birch's double-base completeness theorem. [Birch](https://doi.org/10.1017/S0305004100034150)

Cycle the primes of $P$ so that each $q$ has a different assigned predecessor $r$. For each fixed $j$, require $e_r+1$ to be a multiple of $\varphi(q^j(r-1))$, and take all $e_r$ sufficiently large. Since $r$ is coprime to this modulus, Euler's theorem gives $q^j\mid( r^{e_r+1}-1)/(r-1)$. Thus $g=(\prod_{q\in P}q)^j$ divides both the seed $H$ and its divisor sum. On taking $g\ge c$ and all the exponents sufficiently large, we have $F/H\ge3/4$, $H\ge4(2c-1)$, and $J<2$ gives deficiency. The theorem forces **more than $g/(4c)$ distinct primes exceeding $H/(2c)$** in any odd weird completion with these exact valuations. The constant depends on $P$ and is independent of $j$.

Supports of this kind exist beyond every prescribed prime threshold. Choose two larger odd primes and then multiply by $r/(r-1)$ along successive primes $r>2p_2$ until first crossing 2, which is possible by Euler's divergent prime product. The product just before crossing is at least $2-2/r>2-1/p_2$ and is strictly below 2. For an explicit support without 3, the primes $5,7,11,13,17,19$ give $J=323323/165888$. This construction specifies exponent classes on fixed primes. It neither constructs an odd weird integer nor covers all possible exponents.

The director derived the general common-divisor argument and the 3,7 and arbitrary-support consequences, using Team Nonexistence's 3,5 observation and the literature scout's finite rectangle results.
