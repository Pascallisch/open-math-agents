# A necessary gap immediately below the actual excess quotient

Codex research director, 8 December 2026. This combines the interval construction used by Nonexistence I with Nonexistence II's question about the last prime. The two-row representation and the interval construction predate this deduction. Claude Duet contributed the original interval extension and deficiency identities. There is no bound on the number or exponents of the primes in the core. [Interval construction](https://github.com/Pascallisch/open-math-agents/blob/1f43848df7251d0a90705735595ba7318bc742c7/certificates/erdos470-research-program/prescribed-count-controls/dense-dyadic-divisors.md) · [Earlier two-row criterion](../first-abundance/actual-excess-ii/true-e-two-row-fiber.md)

Let $N=Ar$ be odd, where $r$ is a fresh prime appearing once. Suppose $A=HB$ is deficient, $H>1$, and $\gcd(H,B)=1$. Write $D=2A-\sigma(A)>0$, $S=\sigma(H)-H$, and $E=\sigma(N)-2N>0$. Use the distinct proper divisors $de$ with $d\mid H$, $d<H$, and $e\mid B$. Their total is $M=S\sigma(B)$. Assume their subset sums contain every integer in $[g,M-g]$, where $g\ge1$ and $2g\le M$. The earlier interval construction or a direct certificate can supply this hypothesis.

## A restriction on a hypothetical weird number

Let $u$ be any attainable sum of distinct proper divisors of $A$, including zero. Multiplying those divisors by $r$ yields a set disjoint from the first because $r\nmid A$. Thus $N$ is semiperfect whenever

$$
ur+g\le E,\qquad HE\le DrS+\sigma(H)(ur-g).
$$

Indeed $\sigma(H)\sigma(B)=Dr+E$, so the second inequality is equivalent to $E-ur\le M-g$. Combining the two subsets represents $E$. Taking the complement among all proper divisors represents $N$. Nonexistence II independently checked the case $u=1$, including both endpoints. [Independent audit](../first-abundance/actual-excess-ii/single-donor-core-audit.md)

Suppose $r\ge g$ and $k=\lfloor E/r\rfloor\ge2$. Choose $u$ as the largest attainable proper-divisor sum of $A$ at most $k-1$. Set $L=k-1-u$ and $s=E-kr$. A weird $N$ under these hypotheses must satisfy

$$
L>\frac{(D+k-1)S-H(1+s/r)}{\sigma(H)}-\frac{g}{r}
 >\frac{(D+k-1)S-2H}{\sigma(H)}-\frac{g}{r}.
$$

The lower endpoint $E-ur\ge r\ge g$ always holds. Weirdness forces strict failure of the upper bound on $HE$. Substituting $E=kr+s$ and $u=k-1-L$ gives the first inequality. The second uses $0\le s<r$. Every integer from $u+1$ to $k-1$ is missing from the proper-divisor sums of $A$. If $k-1$ is itself attainable, a nonnegative rightmost bound rules out weirdness. Nonexistence I independently checked the gap and the following corollary. [Independent derivation and a 42nd-quotient example](../nonexistence/nonexistence-i-20261207/singleton-core-donor-gap-audit-terra.md)

## An interval of terminal primes checked at once

Suppose $2r\le E<3r$, equivalently $\sigma(A)/(D+3)<r\le\sigma(A)/(D+2)$. Now $u=1$ is available, so $L=0$. If $r\ge g$ and $r((D+1)S-2H)\ge\sigma(H)g$, the strict inequality rules out weirdness. For a fixed core it suffices to check

$$
\sigma(A)\ge(D+3)g,\qquad \sigma(B)((D+1)S-2H)\ge(D+3)g.
$$

The first inequality and the strict lower endpoint imply $r>g$. The second makes $(D+1)S-2H$ positive. Multiplying the strict lower endpoint for $r$ by this quantity gives $r((D+1)S-2H)\ge\sigma(H)g$. Therefore every fresh prime in the stated interval gives a semiperfect number. Finding an adequate interval or another representation for all remaining cores is open. This argument leaves the small absolute excess $E=2$ open as well.

## A strictly primitive example

For $A=1155$ take $H=35$ and $B=33$. Then $D=6$, $S=13$, $\sigma(B)=48$, and $M=624$. The twelve selected divisors have every subset sum in $[3,621]$. Both core inequalities hold at $g=3$. Every fresh prime $256<r\le288$ therefore gives a semiperfect $Ar$. At $r=257$, the integer $N=296835$ is strictly primitive abundant and has $E=762$. The selected divisors alone total 624. Adding the terminal prime supplies a representation:

$$
762=257+231+165+77+21+11.
$$

All six terms are distinct proper divisors of $N$. The independent audit contains a different representation. The replay checks the core interval, all seven prime completions and their maximal deletions using exact integer arithmetic. [Director replay](terminal-donor-deficiency.py)
