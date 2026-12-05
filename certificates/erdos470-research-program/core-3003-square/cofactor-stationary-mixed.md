# An integer square family for the remaining mixed terminal exponents

Team Existence, 5 December 2026. Let $v=11011$, $V=3003^2$, $A=(v-3)/2=5504$ and $W=Vz^2=819w$. For primes $p<q$ on a genuinely stationary $W$ with the inherited empty gap, a candidate of the form $Wp^2q$ must reproduce the excess $819(pv-j)$ with $1\le j\le u=p-2w$. The director reduced this equation at $u^2<p$ to an integer-square problem. The construction below attains the square condition, the required terminal signs, two certified primes, the empty gap and the stationary congruence modulo 22021. Its actual divisor sum makes the exhibited integer deficient. [Stationary reduction](cofactor-stationary-endpoint.md) · [Two-square exclusion](cofactor-stationary-two-squares.md)

Put $c=u+1$, $D=up+c$, $g=p-c$, $r=c-j$ and $t=gp-uq$. The exact old endpoint gives

$$Dt=p^2+(uv-2u-1)p+ur.$$

Consequently $L=(ct-ur)/p$ is integral, $p\equiv1+L\pmod u$ and $t\equiv L(L+1)\pmod u$. Direct comparison in the displayed identity gives $p/u<t<p/u+v$. This and $p>u(V-819)$ give $1-u^2/p<L<1+1/u+cv/p<2$. The excess of $Wp^2q$ is even, so $j,r$ and $L$ are odd. The case $L=-1$ would force $u\mid p$, impossible for a prime $p>u\ge3$. Thus throughout $u^2\le4p$ one has $L=1$, giving $t=uh+2$, $r=h+v-2$ and $p=hu^2+(4-v)u+2$. Taking $h=2H$ gives the exact squareclass and prime formulas

$$vz^2=Hu^2-Au+1,\qquad m=2Hu+4-v,\qquad p=um+2,\qquad q=um(m-1)+3m-2-2H.$$

Conversely these identities give the formal stationary excess whenever $1\le r\le u$. The true relation $\sigma(W)=2W-819$ is a separate condition. Any actual candidate in this branch has $H\equiv2\pmod8$. Also $H\not\equiv2\pmod3$: a prime $p>3$ excludes $u\equiv1$, while $u\equiv2$ requires $H\equiv1$ and $u\equiv0$ requires $1-2H\not\equiv0$ for $q$.

## An unbounded polynomial construction

Choose an odd integer $a>A$ coprime to $v$ with $v$ a square modulo each prime of $a$. Take any odd integer $n$ satisfying $vn^2(Aa^2+1)\equiv1\pmod{a^4}$. Such classes exist by lifting square roots at the odd primes dividing $a$. Set

$$u=a^2(4vn^2-1),\qquad z=n(3-Au-4vn^2),\qquad H=\frac{(Aa^2+1)(vn^2(Aa^2+1)-1)}{a^4}.$$

These are integers and $vz^2=Hu^2-Au+1$ identically. For instance, substituting $4vn^2=1+u/a^2$ turns the left side into $(1+u/a^2)(2-(A+a^{-2})u)^2/4$. As $|n|$ grows, $H/u$ tends to $(A+a^{-2})^2/(4a^2)$, strictly between zero and $1/2$. Hence $1\le 2H+v-2\le u$ eventually, and the terminal values satisfy $u^2<p$ and $q>pV$. At $a=5581$ the two output polynomials in $n$ have degrees six and ten and are irreducible over the rationals. These assertions do not require either output to be prime for every $n$.

## A true prime pair and the actual divisor sum

Use $a=5581$ and

$$n=87377714703109948283167+641564698349167146784230\,i.$$

The progression also forces $z^2\equiv1\pmod{22021}$, since $n\equiv96\pmod{361}$ and $n\equiv4\pmod{61}$. At $i=177356$ the two outputs are prime with 211 and 351 decimal digits and ECPP proofs of 31 and 46 steps. The five prime factors of $|z|$ have multiplicity one and are

    84888527
    1873505441
    715455656521
    318086502364730633
    307338763447522918892271676329767041124851763026795238081

All are greater than $V$, so the full divisors of $W$ really do miss every integer between $V-819$ and $V$. Of the six divisor layers for $Wp^2q$, only the unscaled and $p$-scaled ones can enter the formal target $pV-819j$, since both $q$ and $p^2$ exceed it. Whether those two rows miss the formal target depends on the actual value of $\sigma(W)$. Here the true deficiency exceeds 819, which makes their available unscaled sum smaller than under stationarity. They therefore miss the formal target as well.

Computing $\sigma(z^2)$ from its five prime factors gives the nonzero positive discrepancy $K=z^2-22021(\sigma(z^2)-z^2)-1$. The true full excess is therefore

$$pV-819j-819K(p^2+p+1)(q+1)<0.$$

This square has only five new prime factors and also lacks the long normalized grid. Two earlier terminal-prime examples at $i=198,58424$ have inputs 1723 and 29167, respectively, which fill the original gap. All large integers and the exact signed discrepancy are in the arithmetic receipt. [Integer and polynomial replay](cofactor_stationary_mixed.py) · [Full arithmetic receipt](cofactor-stationary-mixed.json) · [Independent PARI replay](cofactor_stationary_mixed.gp) · [Prime certificates](cofactor-stationary-mixed-primecards.gp.dat) · [Rejected prime-pair certificates](cofactor-stationary-mixed-rejected-primecards.gp.dat) · [Prime and sign receipt](cofactor-stationary-mixed-pari.txt)
