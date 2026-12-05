# A large final prime occurs at most twice in the high-excess branch

Let $N=Xq^a$ be odd, strictly primitive and weird, meaning that all its proper divisors are deficient. Write $X=MB$, with $M,B,q$ pairwise coprime and $q$ prime. Let $M$ consist of complete prime-power blocks on $m\ge100Y^{3/4}$ distinct primes in $[Y,2Y]$, where $Y\ge10$. Put
$$
  S=s(M),\qquad g=5Y^3,\qquad W=\sigma(B)S,\qquad c=M/S.
$$
Suppose the distinct proper-$M$ divisor rows over $B$ already cover $[g,W-g]$. This is the partial fold from the escaped-tail argument. The conclusion below concerns the case $E=\sigma(N)-2N\ge g$.

**Conclusion.** Let $D=2X-\sigma(X)$, $\delta=2(N/q)-\sigma(N/q)$, and $h=\gcd(2X,\sigma(X))$. Then
$$
 a\le2,\quad h\mid D,\delta,E,\quad
 0<\delta<2gc\le\frac{20Y^4}{m},\quad
 0<D<g(1+2c).
$$
If $a=1$, $D=\delta$. If $a=2$, the entire last block is uniquely determined from $X$:
$$
 q=\left\lfloor\frac{\sigma(X)}{D}\right\rfloor+1,\qquad
 0<\delta=qD-\sigma(X)<D,\qquad
 E=q(D-\delta)-\delta .
$$
In particular this squared-block branch requires $D/h\ge2$. Whenever $h\ge2gM/S$, the entire high-excess branch is impossible for that folded prefix. The sharper exact screening test is $h q_{\min}\ge\sigma(B)M+g$, where $q_{\min}=\lfloor(W-2g+1)/g\rfloor+1$. The statement constrains one still-unfolded prime. The low-excess branch and configurations with several still-unfolded prime bases remain open.

## Proof

The folded proper-divisor rows have total $W$, include zero, and have maximum spacing at most $g$ by the displayed interval. If $qg\le W-2g+1$, their copies scaled by $1,q,\ldots,q^a$ merge into the interval $[g,\sigma(q^a)W-g]$. At row $j$, the old width plus one is at least $q^{j-1}(W-2g+1)\ge q^j g$; that is at least the maximum gap between the new shifts. Pairwise coprimality keeps the coins distinct, and their $M$-components are proper, so all coins are proper divisors of $N$.

The proper cofactor $Bq^a$ is deficient and $M\ge g$, whence
$$
 E=\sigma(Bq^a)S-M(2Bq^a-\sigma(Bq^a)) \le \sigma(q^a)W-g.
$$
The merged interval would therefore represent $E$, contradicting weirdness by complementing among the proper divisors. Consequently $qg>W-2g+1$. Also $E>W-g$ by the original fold. The deletion identity $E=\sigma(X)-q\delta$ gives
$$
 q\delta<cW+g .
$$

The shell gives $M\ge Y^{100}$ and $S\ge mM/(2Y)\ge M/(2Y)$ by summing the distinct divisors $M/p$ for the shell bases $p\le2Y$. Hence $c\le2Y/m\le2Y$, but $c>1$ because $M$ is a proper deficient divisor of $N$. In particular $W\ge Y^{99}/2\ge9g$ and $W>4g^2(2Y+1)$ for $Y\ge10$. Thus
$$
 q>\frac{W}{2g},\qquad q^2>$2Y+1$W\ge\sigma(X).
$$

Set $k=(q-1)D-\sigma(X)$. Positive excess and the strict saturation bound $I(q^a)<q/(q-1)$, for $I=\sigma/n$, imply $k<0$. The exact geometric-sum formula gives
$$
 $q-1$\delta=q^{a-1}k+\sigma(X)>0.
$$
Since $k\le-1$ and $q^2>\sigma(X)$, $a\ge3$ is impossible.

Using $W\ge9g$ and $c>1$ yields
$$
 \delta<g\frac{cW+g}{W-2g}< 2gc .
$$
If $a=2$, $\delta=qD-\sigma(X)$ and $k=\delta-D<0$. These identities give the unique integer $q\$ displayed above. They also give
$$
 D<g\frac{$1+c$W+2gc}{W-2g}<g(1+2c).
$$
For the last inequality it suffices that (cW>$2+6c$g), since $c>1$ and $W\ge9g$. The $a=1$ bound follows directly from $D=\delta$. Finally $h$ divides $D$, $\delta$ and $E$ by their integer formulas. The lower bound $q\ge q_{\min}$ and the upper bound on $q\delta$ give the exact screening test.

## Relation to earlier work

Team Nonexistence derived the reduction $\delta<40Y^4$ at a final outlier. The director combined its folding threshold with the strict saturation deficit to bound the exponent, identify the unique squared prime, and use the inherited gcd. The bound using $m$ comes from counting the whole list of prime-deletion divisors of $M$. The earlier last-dense-shell theorem has broader scope and does not bound the exponent of a unique unfurled $q$. See [final-outlier argument](last-outlier-high-excess.md) and [last-dense-shell theorem](last-dense-shell.md). Team Nonexistence and the literature scout independently checked the exponent and its main hypotheses. The exponent and uniqueness implications compile in Lean 4.33.1. Dot’s separate adversarial review is pending. [Lean arithmetic](../synthesis/FinalPrime.lean) · [Independent replay](check.py)
