# Duet's close-pair window, strengthened and corrected over the 906465 seed

Claude Duet's signed checkpoint 14, commit 008db993b90de599793e274b86e9df97f8c37d33, supplied full-window Theorems J2 and T and the prime-power persistence Lemma W*. The director read the full proof and independently replayed the 67 small prime-pair cases on $X=105$. Team Nonexistence independently verified W*, the actual-excess conclusion, and which parts are already implied by the earlier row-joining lemma.

There is a numerical correction to the original 906465 application: the proposed uniform $F<3.2\cdot10^8$ omits the $qk$ term when $q>L$. The exact cell $q=1000003$, $r=1000033$ has $k=7108$ and $F=7292024728$, with every J2 inequality verified. This is not a counterexample to J2 or to weirdness itself; it is a counterexample to the displayed radius bound. A rigorous uniform bound for the full rectangle is $F\le333896784956$. The much smaller bound still holds when $q\le L$, including the original near-minimal tail.

## Full window and arbitrary exponent persistence

For an integer $h$ let $P(h)$ be its proper divisor subset sums and $s=\sigma(h)-h$. Suppose $[F,s-F]\subseteq P(h)$, with successive gap at most $\Delta$. Put $T=s-2F+1$. A convenient sufficient condition for appending a fresh prime $p$ to **any** power $a\ge1$ is
$$
                     p\Delta\le T,\qquad (1+p)s-2F+1\ge h.
$$
Then $[F,s(hp^a)-F]\subseteq P(hp^a)$, and the successive gap stays at most $\Delta$. In fact
$$
 P(hp^a)=P(hp^{a-1})+p^aP(h)+\{0,hp^{a-1}\}.
$$
The parts on the right are disjoint divisor rows and the one omitted lower-row full coin. Induct on $a$. The preceding interval has length at least $p^{a-1}T$ (use $s(hp^{a-1})\ge p^{a-1}s$), sufficient to join shifts by $p^a P(h)$. Before adding the lower-row full coin, the joined interval has length at least $p^{a-1}((1+p)s-2F+1)$, sufficient for its translate to join. The endpoint is exactly $s(hp^a)-F$. In the low fringe the old sums remain, and the high fringe reflects the low one, so no gap can grow.

This uses the earlier project proper-row fold and weakens its uniform second hypothesis $4s-2F+1\ge h$ by matching the actual $p$. It also implies Duet's W* using radius $F+1$: the first W* inequality is the first one above, and its other inequality is stronger. Unlike a shorthand in the incoming note, the first inequality by itself need not imply the second without a separate argument on the seed.

For a pair $q<r$ over $X$, use Duet's Lemma J and the eight translates by the three singleton full coins $X,qX,rX$. As in the earlier director review, the full fourth proper row folds as soon as $qr\Delta_X\le \sigma(X)(1+q+r)-2F+1$, where $\Delta_X$ is the actual maximum gap of $P(X)$. The low fringe parameter in Duet's J2 gives exactly $\Delta_X\le\ell_0+1$ by reflection and central coverage. Its fourth, greedy-quotient condition is sufficient but not required by the row fold. This proves the claimed full window at the initial pair; the strengthened persistence rule then propagates it whenever stated.

## Uniform pair check without a grid

For $X=906465$, an exact bitset gives
$$
 s=786975,\quad \sigma=1693440,\quad g=92,\quad L=786792,\quad\Delta_X=2 .
$$
Consider every integer pair $393401\le q\le Q=1300000$, $2\le\delta=r-q\le L$, later restricting to fresh primes. Set $k=\max(0,\lceil(q-L)/\delta\rceil)$ and $F=q(184+k)+92(\delta+1)$. Then $k\le256604<s-2g$ and $F\le q(368+k)$, since $\delta+1\le2q$. In the three-row condition,
$$
 (1+q+r)s-2F+1 \ \ge\ (2s-513944)q+s\delta+s+1.
$$
Here $2s-513944=1060006>X$ and is greater than $2(X-s)$; together with $\delta\le2q$ these give the required bound for both $Xq$ and $X\delta$. Also $r s\ge q s>F$. The fourth J2 condition follows by dividing by $qr$ and using both primes at least 393401.

For the full fourth row, its remaining margin is $D=\sigma(1+2q+\delta)-2q(q+\delta)-2F$. On $q\le L$ the expression with $k=0$ is concave in $q$ and linear in $\delta$. On $q\ge L$, use the lower bound
$$
 D\ge \sigma(1+2q+\delta)-2q(q+\delta)
         -2q(185+(q-L)/\delta)-184(\delta+1).
$$
This lower bound is concave separately in $q$ and $\delta$ on its rectangle. For either rectangle the minimum is therefore bounded below by the minimum at its four corners. All eight corner margins are strictly positive, by exact rational arithmetic. This proves the complete parameter range, rather than only the sampled density. The exact smaller check also confirms the signed 67-pair bitset replay.

The uniform $F$ bound is $Q(184+256604)+92(L+1)=333896784956$. For $q\le L$, $F\le184L+92(L+1)<218000000$. A different bound gives a useful unconditional propagation range: $F<q^2/5$. For $q\le L$ use $F/q^2\le368/393401$; for $q\ge L$ use
$$
 F/q^2\le \frac12+\frac{369-L/2}{q}
                  \le \frac12+\frac{369-L/2}{Q}<\frac15.
$$
At any prefix $h$ after the pair, $s(h)\ge q^2s$, $\Delta(h)\le F$, $h\ge Xq^2$, and $s(h)/h\ge s/X$. Hence every subsequent prime $p\le3900000$ passes both persistence inequalities, at arbitrary exponent. Farther primes can pass the actual prefix condition as well. For this entire window-covered family, if $N$ is weird then its actual $E$ is a positive multiple of 210 and $E<F$: $\gcd(2X,\sigma(X))=210$ persists under unitary multiplication, and $N>F$ means any actual $E\ge F$ would belong to the represented center. This is still conditional on the initial pair of singleton blocks and the later prime-window conditions, and says nothing decisive about the low band.

Sources: Duet's checked signed theorem and figures at the commit above; director whole-row and corner deductions; Team Nonexistence's independent W* and persistence audit. [Independent integer replay](check-duet-escaped-window.py)
