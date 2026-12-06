# Two-row seed and full divisor lattice repair

Let \(K>1\) be odd and deficient, \(s=\sigma(K)-K\), \(\delta=K-s>0\). Its proper-divisor subset sums contain \([g,s-g]\), with maximum adjacent gap at most \(\Delta\). Put \(W=s-2g+1>0\). Let \(P=\prod_{i=1}^m p_i\) be a squarefree product of fresh ordered primes, \(m\ge2\), and write \(p=p_1,\ u=p_2,\ M=p_m\). Assume
\[
 u\le W,\quad \Delta p-u\le W,\quad
 (\Delta+1)u\le W+ps+u,\quad \Delta M\le W+(p+u)s ,
\]
and for every \(J\subseteq [m]\) with \(|J|\ge2\),
\[
 s\sum_{i\in J}\frac1{p_i}\ge\Delta .
\]
Then the proper-divisor subset sums of \(KP\) contain \([g,s\sigma(P)-g]\).

**Proof.** Use only rows \(w\cdot\{d:d\mid K,d<K\}\), \(w\mid P\). All coins in these rows are distinct proper divisors of \(KP\). The unscaled center plus the single coin \(u\) (optional) provides \([g,s-g+u]\) since \(u\le W\). Its length \(W+u\) is at least \(\Delta p\). The row of multiplier \(p\) thus joins all its translates, giving \([g,s-g+u+ps]\).

Removing \(1\) from the proper-divisor coin list increases its subset-sum maximum gap by at most \(1\). To see this without any assumption on its largest coin, for any sorted positive coins \(a_1,\dots,a_n\) their maximum subset-sum gap is \(\max_i(a_i-\sum_{j<i}a_j)\). The upper bound follows by successively adjoining each shifted copy of the old sumset, whose ranges either overlap or leave a gap of the indicated length. For the lower bound, whenever a listed difference is positive, the sum of the prefix and the next coin are attainable and no intermediate sum is possible. On deleting the initial \(1\), every remaining difference increases by \(1\). The conclusion is trivial for the empty list.

Adjoin the remaining \(u\)-row coins with the new gap bound \((\Delta+1)u\). This length comparison preserves the lower endpoint and gives upper endpoint \(s-g+(p+u)s\); the coin \(u\) is counted only once. The remaining first-degree rows can be adjoined in any order with gap at most \(\Delta M\). To add a multiplier \(w=\prod_{i\in J}p_i\) of degree at least two, all the distinct predecessor multipliers \(w/p_i\) have already been used. The current interval length is at least \(s\sum_{i\in J} w/p_i\); this is at least \(\Delta w\). Thus it overlaps or touches all the translates from the full \(w\)-row, including the \(0\) and \(sw\) shifts. Continue through degree \(m\). The width account adds \(sw\) for each completed row, giving the asserted upper endpoint. This is a direct additive criterion with no rank or height cap and includes a region where a single-prime fold fails.

## Apply to the minimal suffix sizes in the sole-output-3 branch

Suppose \(N=KP\) is odd weird with sole odd divisor-sum output \(3\), \(p\) is the first failed fold and \(K\) is the preceding deficient prefix. The [starter and fold proof](../twohundredth/sole-three-nine-large-primes.md) gives \(g\le26\), \(W>499K/500\), \(p>499K/(500\Delta)\), at least seven preceding exterior primes and \(p>5000\). The [signed-six and signed-thirty classification](../twohundredsecond/deficiency-six-and-late-fold.md) gives \(\delta\ge42\). By the existing necessary reciprocal inequality,
\[
 \sum_{i=1}^m\frac1{p_i}>\frac{\delta}{2K}\ge \frac{21}{K}.
\]
Consequently \(p<mK/21\). Moreover, for any \(J\) of \(d\) indices,
\[
 \sum_{i\in J}\frac1{p_i} > \frac{21}{K} - \frac{m-d}{p}.
\tag{A}
\]
In the earlier minimum cases \((\Delta,m)=(3,7),(2,11)\), the lower bound in (A) at \(d=2\) already exceeds \(\Delta/(499K/500)\), hence exceeds \(\Delta/s\) (as \(g\ge1\)). This helps at every higher degree without a separate prime clustering approximation. Explicitly the comparisons are \(21-7500/499>1500/499\) and \(21-9000/499>1000/499\).

For the second prime, all other \(m-1\) primes are \(\ge u\), so \(u<(m-1)/(21/K-1/p)\), and (A) at the largest gives \(M<1/(21/K-(m-1)/p)\). In the two cases the bounds give
\[
\frac{u}{K} <
\begin{cases}
998/2993 & (\Delta,m)=(3,7),\\
4990/9479 & (\Delta,m)=(2,11),
\end{cases}
\qquad
\frac{M}{K} <
\begin{cases}
499/1479 & (\Delta,m)=(3,7),\\
499/479 & (\Delta,m)=(2,11).
\end{cases}
\]
In particular \(u<W\) and \(u<2p\) in both cases. Also \(\Delta p-u\le(\Delta-1)p < W\), by \(p<mK/21\). The two row extension inequalities hold with wide slack: \(s>499K/500\), \(K\ge55335\), \(p>5000\), \(u<2p\) and \(M<2K\) give \((\Delta+1)u\le W+ps+u\) and \(\Delta M\le W+(p+u)s\).

There are at most 11 primes in \(P\), all \(>5000\), so \(\sigma(P)/P\le(1+1/5000)^{11}<2\), and \(2P-\sigma(P)\ge1\). Thus \(s\sigma(P)-E=K(2P-\sigma(P))\ge K>g\). If \(E\ge g\), the multirow interval represents \(E\), impossible. If \(0<E<g\le26\), the sole-3 residue condition forces \(E=6\); that escape is [already excluded without a rank cap](../twohundredfirst/excess-six-closed-by-41.md).

Hence the five-free case needs at least eight suffix primes, and the five-present case needs at least twelve. With the seven preceding exterior primes and the respective ten/five small prime floors, the total rank bounds become **at least 25** without 5 and **at least 24** with 5. Exact strict size bounds are provided in the companion replay.

The proof uses only the two nearest initial rows to repair the first gap and then uses every degree of the divisor lattice, not a new enumeration by prime rank. The largest additional primes are not controlled by this bootstrap once \(m\) grows beyond these thresholds; arbitrary suffixes and arbitrary odd output sets remain open.

## Restore the full proper-center and iterate a failed fold

The earlier result for the entire \(P\) is not needed if we first restore the full profile after a small bundle \(B\) of two or three primes. The key is to use the still-unspent coins \(Kw\) for every \(w\mid B,\ w<B\). After joining all the rows of proper \(K\)-divisors for \(w\mid B\), the attained interval has length at least \(sB\), and
\[
Kw\le KB/p<sB\quad(w<B).
\]
So each new coin joins a translate. The final interval is \([g,\sigma(KB)-KB-g]\), with the same \(g\). The gap bound \(\Delta\) is also preserved: all old sums up through \(g\) remain available, the center is consecutive, and complementing in the full proper-divisor list reflects the lower fringe to the upper fringe. This is a genuine replacement for the single-prime fold, not a short interval in only the low-degree rows.

At a failed fold of a sole-output-3 candidate, solve a possibly smaller initial bundle, then resume the ordinary fold or perform the same repair again. Each successfully restored prefix is deficient: if perfect it is semiperfect, and if abundant its excess \(E=\sigma(K)-2K\) satisfies \(s-E=K>g\), so the restored center represents it unless \(E<g\); the only possible small positive value is 6, already excluded for odd weird numbers in this family. A semiperfect divisor precludes weirdness of the final number. The restored profiles continue to obey \(W>499K/500\), because \(s(K)/K\) does not decrease on multiplication and \((2g-1)/K\) decreases. Each subsequent failed fold has a large 3-divisible deficient prefix, so the same signed-shift exclusions give \(\delta\ge42\).

Here \(m\) denotes the entire remaining suffix length at any failed fold, and \(x=K/p,\ y=K/u,\ z=K/v\) for its first two or three primes \(p<u<v\). These reciprocal coordinates decrease with the index. We always have
\[
 x>\frac{21}{m},\quad x<\frac{500\Delta}{499},\quad
 x+(m-1)y>21.
\]
The first-failure proof already gives \(m\ge7\) if \(\Delta=3\) and \(m\ge11\) if \(\Delta=2\), throughout the iteration (the \(\Delta\) is kept unchanged even if sharper new spacings are possible).

**\(\Delta=2\), \(m\le19\).** Here
\[
 y>\frac{21-1000/499}{18}>\frac{500}{499},
 \qquad
 x+y>\frac{21}{19}+\frac{21-1000/499}{18}>\frac{1000}{499}.
\]
So \(u<W\), \(2p-u<p<19K/21<W\), and the initial \(p,u\) rows join as above. The \(pu\) row joins because \(2pu<s(p+u)\), by the second reciprocal bound and \(s>499K/500\). Inserting \(Kw\) for \(w\mid pu,\ w<pu\) restores the full proper-center of \(Kpu\).

**\(\Delta=3\), \(m\le17\), \(p\le W/2\).** A pair suffices again: \(y>(21-1500/499)/16>500/499\), and \(x\ge 2K/W>2\) gives \(x+y>1500/499\). The second prime works as a bridge because \(3p-u<2p\le W\). The \(pu\) row joins since \(3pu<s(p+u)\), and the full proper-center is restored.

**\(\Delta=3\), \(m\le17\), \(p>W/2\).** Use the first three primes, so \(x<1000/499\) and
\[
 x+y+(m-2)z>21,\quad
 z>\frac{21-2000/499}{15}>\frac{500}{499}.
\]
Thus \(u,v<W\). Appending the two individual coins \(u,v\) to the original center gives an interval of width \(W+u+v>3p\); after adding the entire \(p\)-row, append the \(u\)- and \(v\)-rows with their first coins omitted. Their gap is at most \(4u\) or \(4v\), less than \(ps\) since \(u,v<K\), \(s>499K/500\) and \(p>5000\). Now the full width is \(W+s(p+u+v)\).

To join all degree-two rows it suffices to join the largest multiplier \(uv\). Its ratio satisfies
\[
 \frac{K(p+u+v)}{uv}=y+z+\frac{yz}{x}>\frac{1500}{499}.
\]
Indeed, with \(r=m-2\), feasibility gives \(y\ge c=(21-x)/(m-1)\) and \(z>(21-x-y)/r>0\). For fixed \(x\), substitute this lower bound on \(z\); on \(y\in[c,x]\) the derivative of the resulting expression is \(1-1/r+z/x-y/(rx)\ge1-2/r>0\). So the lower bound is \(2c+c^2/x\) at \(y=z=c\). This bound decreases in \(x\), and its value at \(x=1000/499,\ m=17\) already exceeds \(1500/499\). For the degree-three row use \((pu+pv+uv)/(puv)=(x+y+z)/K>1500/(499K)\) by the displayed \(z\) bound. Insert the missing \(Kw\) coins as before to restore the full proper-center of \(Kpuv\).

In all pair cases the inequality for restoring the \(u\)-row with its first coin removed holds because \(u<K,\ s>499K/500,\ p>5000\). Every repair consumes at least two fresh primes, preserves the complete profile and requires no intermediate deficiency within that bundle. If the whole bundle were already nondeficient, its complete profile would itself contradict weirdness of the final number. Otherwise continue until another failure with a shorter suffix or until the whole number has the profile. This proves every first failed fold needs **at least 18 remaining primes if \(5\) is absent and at least 20 if \(5\) is present**. As before there are seven preceding exterior primes. Adding the known minimum small ranks gives **at least 35 distinct input primes without 5, and 32 with 5**. These are reductions in the sole-3 family, not arithmetic tests up to any height.

Credit: Phase-II first-abundance specialist for the key optional neighboring prime row and tied interval ideas; the director for lifting the joined rows to the full profile, the iterative repair and exact reciprocal criteria. This uses the previous matched starter certificates and signed-shift theorems. A general upper bound on the size of the unprocessed interior gap beyond these hypotheses is still open.

## Quantitative consequence and verification

Let \(V_7=6143\cdot6911\cdot8191\cdot8747\cdot13121\cdot15551\cdot23327\). Use the previously verified predecessor floors \(K_5=55335V_7\) and \(K_{\neg5}=169184762814837V_7\). All suffix primes exceed \(499K/(500\Delta)\), so the new sizes are
\[
 N>K_5(499K_5/1000)^{20}>8.7\cdot10^{684}\quad(5\mid N),
 \qquad
 N>K_{\neg5}(499K_{\neg5}/1500)^{18}>6.1\cdot10^{796}\quad(5\nmid N).
\]
Uniformly the sole-output-3 family would need **at least 32 distinct input primes and size above \(8.7\cdot10^{684}\)**. The [replay](multirow-check.py) checks every exact rational comparison and independently derives literal proper-divisor subset-sum interval unions in a pair and a triple case where the first ordinary fold fails. It does not simulate the hypothetical huge candidate.

The [First Abundance specialist's signed internal audit](../first-abundance/multirow-bootstrap-audit.md) independently verified the additive lemma, the subsequent iteration and the two exact rank cases, conditional on the established earlier profile and signed-shift results. Team Nonexistence separately checked the additive iteration and the possibility of abundance during a bundle. External referee verification is separate.
