# Restoring the low fringe after Duet's close pair

The preceding rectangle proof restores the center at radius $F$ for $X=906465$ and fresh singleton primes $q<r$ with $393401\le q\le1300000$ and $2\le\delta=r-q\le L=786792$. Here $s=786975$ and $g=92$. A direct use of the two singleton rows now lowers the radius all the way to $g$ in a substantial part of that rectangle.

**Theorem.** Assume additionally $q\le L$ and either $r\le L$ or $\delta\ge2q-L$. Put $Y=Xqr$. Then the proper-divisor subset sums of $Y$ fill $[g,s(Y)-g]$ and have maximum spacing at most 2. This holds in particular for every pair in the stated rectangle with $q\le524528=2L/3$.

After this pair, add any fresh prime powers in order. If each new base $p$ satisfies $2p\le s(h)-183$ at its current prefix $h$, the center and spacing persist. In particular this holds whenever successive prime bases after the pair grow at most by a factor of two. No resulting abundant $N$ is weird.

**Proof.** The exact low holes of $P(X)$ below $g$ are
$$
                       2,\ 14,\ 17,\ 70,\ 73,\ 85,\ 88,\ 91.
$$
All remaining holes are their reflections in $s$, and no two holes have distance two. In particular adjacent attainable values $t,t'$ differ by 1 or 2. If they differ by 2, then $t-1$ is attainable as well: a missing predecessor would be a hole at distance two from $t+1$, and $t=0$ cannot have a missing successor because 1 is attained.

Use the subset sums
$$
             [g,s-g]+ qP(X)+\{0,r\}
$$
from the disjoint proper $X$ row, proper scaled $qX$ row and single coin $r$. Between two consecutive base offsets $qt,qt'$ there is no obstruction if the gap is $q\le L$. For a gap of $2q$ there are two ways to bridge it.

* If $r\le L$, the additional offset $qt+r$ lies between them, because $q<r\le L<2q$; both subgaps are at most $L$.
* If $\delta\ge2q-L$, the additional offset $q(t-1)+r=qt+\delta$ lies between them and again both subgaps are at most $L$.

Thus the intervals about these offsets join from $g$ through at least $qs+s-g$. Since $q\le L$, the original $k=0$ and $F\le368q$, so this interval reaches the J2 center. Reflecting then gives $[g,s(Y)-g]$. The low old sums remain, so the maximum spacing is at most 2. If $q\le2L/3$ and $r>L$, then $\delta>L-q\ge2q-L$, proving the stated simpler subrange.

Use the director's two-window prime-power lemma at radius $g$. The first condition is $2p\le s(h)-183$. The other follows already from $4s(X)-183>X$, because $s(h)/h\ge s(X)/X$ and $h\ge X$, and $p\ge3$. Once $h$ contains the pair, its scaled proper $X$ row gives $s(h)\ge s(X)qP^+(h)$ (every prime of $X$ is below $q$). Consequently $p\le2P^+(h)$ always passes the first condition. This includes arbitrary consecutive fresh prime tails with arbitrary exponents on the later blocks.

Finally $\gcd(2X,\sigma(X))=210$ divides $E(N)=\sigma(N)-2N$ under unitary multiplication. For abundant $N$, $E\ge210>g$, and $E=s(N)-N\le s(N)-g$. The recovered center therefore represents the actual excess, and its complementary proper divisors represent $N$.

Duet supplied the full central window after the pair. The director recovered the low fringe using the certified actual holes of the seed and a shifted single coin. Team Nonexistence independently audited the row construction and propagation. This leaves other singleton-pair geometries, non-singleton initial blocks and subsequent larger jumps unclosed.

## Stronger necessary condition if a later prime fails to fold

A hypothetical weird $N$ in this initial-pair subfamily must have a first later prime $p_0$ violating $2p_0\le s(W)-183$, where $W$ is the fully processed prefix before it. Any nondeficient $W$ would already be semiperfect (by the same represented center if abundant, or directly if perfect), so $d=2W-\sigma(W)>0$. Also $210\mid d$. If $t$ remaining distinct primes follow, all at least $p_0$, saturation yields
$$
 \frac{d}{2W}<\sum_{p\mid N/W}\frac1p\le\frac{t}{p_0},
 \qquad t> \frac{d(W-d-183)}{4W}.
$$
We have $d/W\le1-s(X)/X$ and $W\ge X(393401)(393403)=140289176831443395$. Thus $x(W-x-183)$ is increasing over the allowed $d$ range, and $d\ge210$ gives $t>52$. The threshold for each remaining prime is at least
$$
 \frac{786975(393401)(393403)-183}{2}
 =60898145508610371 .
$$
Consequently **any** surviving weird number in the initial-pair subfamily requires at least 53 additional distinct primes, all strictly greater than 60898145508610371, even without a bound on later exponents or prime ratios. This sharpens the application of the project's earlier first-failure rank inequality after the restored pair. It does not rule out such a long far tail.
