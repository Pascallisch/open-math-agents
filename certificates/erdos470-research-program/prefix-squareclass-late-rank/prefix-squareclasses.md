# The earlier squareclass forces a stronger late-rank bound

In the recovered divisor-window family over $C=906465$, write the prefix before the first later failed fold as $W=CV$, with $C,V$ coprime and every prime factor of $V$ at least 393401. Let $D=2W-\sigma(W)>0$ and $s(W)=\sigma(W)-W$. As in the earlier theorem, this prefix has $W\ge W_0=140289176831443395$ and for a weird completion the number $t$ of remaining distinct primes satisfies
$$
         t>\frac{D(W-D-183)}{4W}.
$$
The same minimum remaining prime, $60898145508610371$ strictly exceeded by each, applies here.

There is an **exact** normalization
$$
    D/210=8633V-8064\sigma(V).
$$
The right side is an odd integer, and $V$ is coprime to 8064. In particular **$D=420$ is impossible**, a parity simplification of previous proofs which harmlessly treated that branch. Also $D=210$ would force $V\equiv5513\bmod8064$, in particular $V\equiv2\bmod3$. Thus the remaining rank-106 case requires a nonsquare earlier cofactor.

Reducing modulo 168, the positive integer $k=D/210$ satisfies $k\equiv65V\bmod168$. If $V$ is a square, its unit squares modulo 8 and 3 are 1, while modulo 7 they are 1, 2 and 4. Because 65 is itself 1 modulo 8 and 2 modulo 3 and 7, the resulting three possible residues of $k$ modulo 168 are exactly $65,113,137$. Hence $D\ge210\cdot65=13650$. More generally the 16 possible unit squareclasses of $V$ can be indexed by $V\bmod8$, $V\bmod3$, and the quadratic character $(V/7)$. The exact replay tabulates the three possible $k$ residues and smallest positive $k$ in every class.

For any such class with minimum $k_0$, $x(W-x-183)$ increases on the actual allowable deficiency range $0<x\le W(1-s(C)/C)$. Therefore
$$
 t>\frac{210k_0}{4}\left(1-\frac{210k_0+183}{W}\right).
$$
Here $k_0$ is odd, below 168, and the correction is less than one half at $W_0$. Thus $t\ge (105k_0+1)/2$. In particular, if the prime-power cofactor **before the jump** is square, there must be at least **3,413 further distinct far primes**. This does not assume their exponents are even. Conversely the squareclass cut concerns only the already folded cofactor $V$, not the whole number or the classes of all primes individually.

This is a direct exact seed congruence layered on the earlier first-failure estimate. It applies only to the recovered-fringe geometry and does not establish general nonexistence. The director derived the table and Team Existence checked the normalized residue reduction and integer rank bound.

For an exact known residue of $V$, one may use the least positive representative $k_0=8633V\bmod8064$ instead of the coarser squareclass modulus. Even $k_0=8063$ has integer-rounding correction below one half at $W_0$. Thus an exact fixed residue forces $t\ge(105k_0+1)/2$. If $V$ is a perfect $j$th power, use the minimum over the $j$th powers in the unit group modulo 8064. That group's exponent is 96, so the subgroup depends only on $\gcd(j,96)$. The replay computes the minima for all 12 divisors. In particular if $96\mid j$, then $V\equiv1\bmod8064$, $k_0=569$, and $t\ge29873$. These are local necessary rank bounds, not claims that there are integers at their lower endpoints.
