# The finite remainder test after the five-gap reduction

Team Existence, 4 December 2026. Team Nonexistence's five exceptions and the director's degree reduction concern a stationary core $W$ with $W=819w$, $\sigma(W)=2W-819$, the original $V=3003^2$, $S=V-819$ and $L=V+7$. The smaller terminal prime $p$ has exponent one. Write $c=p-2w+1$. For a first nondeficient completion at the other fresh prime $q$, the two arguments force exponent one there as well and give true excess

$$E=pV-819j,\qquad 1\le j<c,\qquad q>pS+\sigma(W)-2L+1.$$

Every prime of $W$ outside $V$ exceeds $V$. These conclusions have no small-offset assumption. The following audit applies to this first nondeficient completion, with all the size hypotheses of the five-gap argument. If any multiple $Wpq^b$ is weird, then its first nondeficient exponent at $q$ is weird as well. This licenses the reduction at fixed prime support, without implying that every higher multiple of a weird singleton triple is weird. [Five-gap argument](stationary-all-rows.md)

The full $W$ sumset includes a symmetric subset with five gaps of length 819, at upper endpoints $819z$ where $z=w_0,w-w_0,w,w+w_0,2w-w_0$ and $w_0=11011$. All other gaps have length at most three. Translating $[L,s(W)-L]$ by each $py$ from this subset leaves at most five interior gaps of width less than $819p<q$. In the range $[0,\sigma(Wp)]$, the two endpoint gaps each have width at most $W+L<q$. For a first nondeficient exponent the exact recurrence gives $E(Wpq^b)=q E(Wpq^{b-1})+\sigma(Wp)<\sigma(Wp)$. The eight actual $W$ coefficients $0,1,3,4,7,8,9,10$ can therefore be reserved on the $q$ row. If $E\ge10q$, their eight residuals in this range cannot all lie in seven intervals of diameter less than $q$. This verifies the reduction to $E<10q$. The four larger $z$ give $E>819p^2/3>10q$. At $z=w_0$, the identity $E/819=(2wp-cq)(1+\cdots+q^{b-1})-c$ rules out $b\ge2$, since the first factor is positive and $q+1-c>pw_0$.

For the singleton endpoint, set $R=E-q$. The original empty interval $(S,V)$ prevents representation of $E$ by the unscaled and $p$ rows alone. Indeed the sum of coefficients on the $p$ row is at most $S$ or at least $V$. The former leaves more than $\sigma(W)$ and the latter overshoots. We have $E<2q$ and $R<819(c-j)+2L<p$. Thus when $R\ge0$ the only usable new $q$ divisor is $q$ itself, and the remainder must be represented by full divisors of $W$. For $R\ge L$, the actual ordinary center represents it. If $R<0$, the singleton endpoint is weird.

The possible nonnegative residuals below $L$ have a particularly short description. Since $w_0$ and $p$ are odd and $c$ is even, the terminal formula forces $j$ odd. Thus $R$ is odd. Also $\gcd(R,819)=1$, since $819\mid E$ and $q$ is a fresh prime. The only odd missing values of the full sums of $V$ below $V+7$ are $5,S-5$, the odd integers strictly between $S$ and $V$, and $V+2,V+6$. The last is a multiple of three and cannot occur. The 216 surviving values in the open interval are precisely $S+h$ with $0<h<819$, $h$ odd and $\gcd(h,819)=1$.

The only fresh prime divisors of $W$ which could be used below $V+7$ are $V+2$ and $V+4$. Both are prime. The second cannot repair any remaining odd hole, since $V+4=V+1+3$ was already attained and $V+6$ cannot occur. The first repairs $V+2$ itself. Consequently the singleton endpoint is weird exactly when $R<0$, or $R$ belongs to this explicit set of 219 values, with $V+2$ deleted if $V+2\mid W$. This is a single divisibility bit.

Every candidate remainder further satisfies

$$(819c+1)(p+q+1)=(p+1)(819p+1)-R.$$

In particular $818^2+3276R$ is a quadratic residue modulo $819c+1$, as witnessed by $(1638p+820)^2$. [Finite interval replay](cofactor_stationary_endpoint.py) · [Receipt](cofactor-stationary-endpoint.json)

## One higher power is semiperfect once an endpoint is weird

Put $U=Wp^a$. Suppose that a first nondeficient $Uq^b$ is weird and its actual excess has the form $E=pV-819j$, with $1\le j\le u=p-2w$. Team Nonexistence proved that endpoint form at every exponent under the stated stationary hypotheses. Then **$Uq^{b+1}$ is semiperfect, as are all its multiples.** In the case $a=1$, the first nondeficient exponent must be $b=1$, so every odd weird number of the form $Wpq^b$ actually has $b=1$.

For each of the eight earlier coefficients $\lambda$, let $t=819j+\lambda$. The full divisors of $U$ represent $E+t=pV+\lambda$ using the divisor $pV$ and old divisors for $\lambda$. We show that at least one $qt$ is represented as well. If $a=1$, use $b=1$ and the exact identity $\sigma(Wp)-819(u+1)q=E$. All eight targets lie in $[0,\sigma(Wp)]$ and at mutual distances at least $q$. The seven-gap bound supplies a represented one.

For $a\ge2$ the previously proved $uq<2wp$ and $q<p^2$ give $qt<\sigma(Wp)+819(u+1)+10q<\sigma(Wp)+11p^2$. If every $qt$ is at most $\sigma(Wp)$, use the previous seven-gap argument. Otherwise subtract the same divisor $13p^2$ from every target. Each result is at most $\sigma(Wp)$ and the smallest exceeds $\sigma(Wp)-10q-13p^2>0$. Here $\sigma(Wp)=819(p-u-1)(p+1)$ and $u<p/S$ assure the last inequality. The eight translations again give at least one represented value from full $Wp$ divisors. The additional $13p^2$ coin is disjoint from those rows. This proves the claim on $qt$ in the full $U$ sumset.

Complement that representation to obtain $\sigma(U)-qt$ in the unscaled $U$ row and use $q(E+t)$ in an independent $qU$ row. Their total is $\sigma(U)+qE=E(Uq^{b+1})$. Both rows consist of proper divisors, even at $b=1$. This argument applies after a first nondeficient endpoint of any allowed exponent. The director and Team Nonexistence supplied the all-exponent endpoint condition, and Team Existence supplied this complement construction.

## The first possible square-square endpoint

For a first $(a,b)=(2,2)$ let $D=u(p+1)+1$. One must have

$$q=\lfloor(p-u)p^2/D\rfloor,\qquad T=(p-u)p^2-Dq,\qquad j=pw_0+D-T(q+1),\qquad 1\le j\le u.$$

Indeed $E/819=T(q+1)-D$ by multiplication of actual divisor sums. The small-excess identity makes $0<T<(u+w_0+1)/S<D$ from $q>pS$. For fixed $u$ the integer $D$ divides $u^3T+(u+1)^2(u^2+u+1)$ by reducing $up$ modulo $D$. The director's bound $p<u+(u+1)(u+w_0+1)$ follows because $(p-u)p^2/D<q+1\le T(q+1)<p(u+w_0+1)$.

If the displayed $p,q$ are fresh primes, $1\le j\le u$ and $q>pV$, these conditions on an actual stationary $W$ with the empty gap suffice to produce an odd weird $Wp^2q^2$. Its actual excess is $pV-819j$ and is smaller than both $p^2$ and $q$. The two remaining rows miss it. No such stationary example is known. For nonnegative $R=E-q$ in the previous small range, $R$ is now even since the whole product is an odd square. The possible failure values are $2,S-2$, the 216 even $S+h$ with $0<h<819$ coprime to 819, and $V+5$ unless either $V+2$ or $V+4$ divides $W$. As before the first nondeficient endpoint itself is weird exactly at these failures or a negative remainder.
