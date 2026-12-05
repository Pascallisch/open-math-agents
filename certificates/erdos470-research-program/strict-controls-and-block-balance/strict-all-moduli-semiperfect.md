# Strictly primitive semiperfect controls for every finite modulus

Let $X=40005$, $A=13335$, $B=13312$, and $E_*=2X\cdot23=1840230$. Write $I(n)=\sigma(n)/n$. For every positive integer $M$ and every fixed integer $k\ge22$, there are infinitely many odd integers $N=XU$ such that:

1. $U$ is square, all its prime divisors exceed $E_*$, and $\gcd(U,\sigma(N))=1$. The output primes outside the fixed $X$ split modulo 23. The valuations of $\sigma(U)$ at $3,5,7,127$ are exactly $2,1,1,1$.
2. The normalized true excess matches the target congruence, $B\sigma(U)/A-U\equiv23\bmod M$.
3. $N$ is strictly primitive abundant: every proper divisor is strictly deficient. It is also semiperfect.
4. There is a scale $R$ tending to infinity with $R/2<P^+(N)\le R$ for which
   $$
   \frac1{4R^k}<\log(I(N)/2)<\frac1{2R^k}.
   $$
   Nevertheless the true absolute excess tends to infinity: in particular it is not $E_*$ for large $R$. Although the fixed integer $E_*$ is not a proper-divisor subset sum of $N$, the actual excess is a proper-divisor subset sum.

This combines the project's prior finite-difference construction of strictly primitive squares (the literature scout's result in 'rough-primitive-squares.md'), the preceding every-modulus split-output completion, and the prior dense-shell interval. It is a prescribed-prefix, simultaneous transfer of those results, not a new prime-distribution theorem.

## Keep the tuned prefix deficient

Use the already certified three-supplier seed and the finite modular tuning stage, with the positive modulus enlarged to include 23. The finitely many tuning primes can be taken so large that the resulting $H=XU_1$ is still deficient. It already has the congruence, output splitting and gcd properties. Fix $h$ divisible by $23M$ and append primes $p\equiv-1\bmod h$ to exponent 22. Each such block has $p^{22}\equiv\sigma(p^{22})\equiv1\bmod M$. Its output primes are 1 modulo 23, since its base is neither 0 nor 1 modulo 23 and any other divisor of $\Phi_{23}(p)$ has order 23. Thus its outputs cannot equal a fixed or new tail input, nor disturb the four old valuations. Take fresh bases beyond all fixed output primes too. This preserves $\gcd(U,\sigma(N))=1$.

## Extend the prime log-index net at a positive translated target

The fixed-progression finite-difference argument uses the weight $w(x)=\log(1+x^{-1}+\cdots+x^{-22})$. For every fixed order $j$, its $j$th derivative has sign $(-1)^j$ and magnitude comparable to $R^{-j-1}$ on $[R/2,3R/4]$. For each of the orders $1,\ldots,k$ in disjoint fixed-proportion subintervals there, the prior argument builds disjoint prime boxes of the same shape, by repeated pairing and pigeonholing start gaps. Opposite parity selections in each box give binary switches with individual weight difference $O((\log R)^{C_j}R^{-j-1})$ and total switch length $\gg (\log R)^{G_j}R^{-j}$ for any preassigned fixed $G_j$. These bounds come from integrating $w^{(j)}$ over the corresponding box of offsets; no unproved prime-tuple hypothesis is used.

Choose successive $G_{j+1}>C_j+2$. The finest differences are $o(R^{-k})$; each coarser difference is smaller than the total available length at the next finer scale. Adding those binary switches in this order retains a net of successive gaps $<1/(10R^k)$. The baseline weight used by the boxes is $O(1/\log R)$. The individually optional primes first in $[R/6,R/5]$ and then in $(R^\gamma,R^\beta)$ preserve the spacing, since each new option is smaller than the total preceding length. Choose fixed $0<\gamma<\beta<1$ so that $\log(\beta/\gamma)/\varphi(h)>\log(2/I(H))$. Mertens in the fixed reduced progression supplies at least this required total in the limit. The net therefore hits the prescribed interval centered just above the fixed positive target $\log(2/I(H))$. Primes are larger than $R^\gamma$ and at most $R$; the order-one boxes retain one prime from each pair, so retain $\gg R/\log R$ bases in $[R/2,3R/4]$. This is the same proof as the earlier finite-difference theorem with a translated target and $k$ tiers instead of 22.

For any new $p\le R$, decrementing its exponent loses
$$
 \log\frac{I(p^{22})}{I(p^{21})}>
 \frac{1-1/p}{p^{22}}>\frac1{2R^{22}}.
$$
Each fixed base decrement loses a fixed positive quantity, also larger than the chosen log overshoot for large $R$. Since $k\ge22$, each one-exponent decrement is strictly deficient. Monotonicity under divisibility gives full strict primitivity.

## Recover the actual excess, not the congruence target

Let $Q$ be the product of all order-one reserve prime powers, $C=N/Q$, and $S=\sigma(Q)-Q$. The reserve contains $\gg R/\log R$ bases in $[R/2,3R/4]$. By the earlier dense-shell theorem its proper divisors represent every integer in $[g,S-g]$ for $g=5(R/2)^3$ (take $R$ even). Also $Q$ grows faster than any power of $R$, $S\ge Q/R$, and $P^+(C)\le R$, so $S>(R+2)g$ for large $R$.

Here is the cofactor fold explicitly. Each divisor $d$ of $C$ gives a disjoint row of proper divisors of $N$ using $d$ times the proper divisors of $Q$. The row can supply zero, $d S$ or $d t$ for every integer $g\le t\le S-g$. In increasing order of $d$, suppose the joined rows supply $[g,S D-g]$, where $D$ is the sum of the previous row scales, as well as zero and $S D$. The next scale satisfies $d\le P^+(C)D$ since dividing $d$ by a prime factor gives a smaller divisor. The interval translates as $t$ varies have spacing $d$ and interval length $S D-2g\ge d-1$. The first and last translates meet or touch the zero and full-$dS$ translates because $(d+2)g\le SD+1$. Thus the new interval is $[g,S(D+d)-g]$. Starting with the row of scale 1 gives $[g,S\sigma(C)-g]$.

The actual excess $E=\sigma(N)-2N>N/(2R^k)$ by the chosen positive log surplus. This is eventually larger than $g$, since even $Q$ grows exponentially in $R$. Strict primitivity makes the proper cofactor $C$ deficient; hence
$$
 E=S\sigma(C)-Q(2C-\sigma(C))\le S\sigma(C)-Q\le S\sigma(C)-g .
$$
So $E$ is represented by distinct proper divisors and the complementary proper divisors sum to $N$. By contrast any divisor at most $E_*$ lies in $X$, and $\sigma(X)=79872<E_*$. The fixed target is absent from the divisor sums even though the true excess is present.

A diagonal choice of $k\to\infty$ and $M=j!$ shows that along semiperfect strictly primitive controls, true excesses tend to $E_*$ in every fixed modulus and the relative excess decreases faster than every fixed inverse power of the largest base. At the same time the absolute excess tends to infinity. This does not propagate to a rate in absolute height, a modulus depending favorably on that height, or an exact odd weird witness.

The literature scout independently checked the fixed-prefix transfer, all split-output and gcd assertions, exponent decrement and the dense-shell recovery. The present direct row proof confirms the endpoint arithmetic.
