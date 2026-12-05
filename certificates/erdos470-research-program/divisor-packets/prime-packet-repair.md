# Representing the excess after raising one prime exponent

Let \(N=Mq^a\), where \(q\) is prime, \((M,q)=1\) and \(a\ge1\). Let \(E=\sigma(N)-2N\ge0\). Write \(F(M)\) for the subset sums of all positive divisors of \(M\), and \(F^-(N)\) for the subset sums of the proper divisors of \(N\). Both include zero.

The following criterion is exact:
\[
 qN\text{ is semiperfect}\quad\Longleftrightarrow\quad
 \exists\,t\ge0\ :\quad qt\in F(M),\qquad E+t\in F^-(N).       \tag{1}
\]
Indeed \(E(qN)=qE+\sigma(M)\). The proper divisors of \(qN\) are the disjoint union of all divisors of \(M\) and \(q\) times all proper divisors of \(N\). If \(qt\) is represented in the first row, its complement represents \(\sigma(M)-qt\). Adding \(q(E+t)\) from the second row represents \(E(qN)\). Conversely, in any such representation let \(x\) be the first-row contribution. Then \(0\le x\le\sigma(M)\), \(qt=\sigma(M)-x\) for an integer \(t\ge0\), and \(E+t\) comes from the second row. Complementing among all proper divisors exchanges a representation of the excess with a representation of the number itself. Formula (1) applies to odd and even inputs and requires no upper bound on \(E(qN)\). The director used this complementary-row identity in the stationary setting. [Stationary proof](../core-3003-square/two-patterns.md).

## A sufficient condition from small divisors

Choose an integer \(Y\ge1\) and write the divisors of \(M\) at most \(Y\) as \(d_1<\cdots<d_m\). Put
\[
 H_0=\left\lceil \frac1q\sum_{i=1}^{\max(0,m-q+1)}d_i\right\rceil.
\]
If \(F^-(N)\) contains all the \(Y\) integers
\[
              E+k,\ldots,E+k+Y-1,\qquad 0\le k\le H_0,         \tag{2}
\]
then \(qN\) is semiperfect. This holds uniformly in the rank, deficiency and exponents. For a weird \(N\), (2) requires \(k>0\).

From any \(q\) remaining divisors, two of their \(q+1\) partial sums including zero agree modulo \(q\). Remove the intervening nonempty packet. Its sum \(qh\) has \(1\le h\le Y\). Repeat while at least \(q\) divisors remain. The leftover sum is at most the sum of the largest \(\min(m,q-1)\) divisors. The packets are disjoint and their total, divided by \(q\), is an integer \(H\ge H_0\). In particular \(H\ge(\sum_i d_i-(q-1)Y)/q\).

The cumulative sums of the scaled packet weights, starting at zero, end at \(H\) with every increment at most \(Y\). Take the first such sum \(t\ge k\). It exists also at \(k=H\). If \(k\) is not attained, the preceding integer is at most \(k-1\), giving \(t\le k+Y-1\). Thus the \(Y\) consecutive integers in (2) include \(E+t\), and the packets give \(qt\in F(M)\).

Explicit packets give a stronger test. For any disjoint nonempty packets with sums \(qh_1,\ldots,qh_s\), sort \(h_1\le\cdots\le h_s\). Put
\[
 H=\sum_i h_i,\qquad
 G=\max_{1\le j\le s}\left(h_j-\sum_{i<j}h_i\right).
\]
The exact largest spacing between consecutive attainable subset sums of the \(h_i\) is \(G\). To prove the upper bound, thicken each attainable integer to an integer interval of length \(G\) beginning at it. The initial interval and each successive translate meet or abut, since \(h_j\le\sum_{i<j}h_i+G\). For the lower bound take an index attaining the positive maximum. No earlier subset sum exceeds the preceding total, and every sum using this or a later coin is at least \(h_j\). Consequently (2) holds with \(Y,H_0\) replaced by \(G,H\). Packet sizes and the method for finding them may vary. With no packets, (1) at \(t=0\) recovers inheritance of semiperfection.

## Deletion itself

There is a separate criterion for \(N\). Assume \(m\ge q-1\). Reserve \(q-1\) of the small \(d_i\). Each is a unit modulo \(q\). Adding a nonzero translate to any proper nonempty subset of \(\mathbf Z/q\mathbf Z\) increases its cardinality. Thus the subset sums of the reserved divisors cover every residue, with representatives at most \((q-1)Y\). Apply the packet construction to the other small divisors and let \(S_Y=\sum_i d_i\). Its scaled mass \(H\) satisfies \(qH\ge S_Y-2(q-1)Y\).

For every integer \(x\) in \([(q-1)Y,S_Y-2(q-1)Y]\) there is a value in \(F(M)\), congruent to \(x\bmod q\), between \(x\) and \(x+q(Y-1)\) inclusive. Choose a reserved representative \(\rho\) of the residue, then use the first cumulative packet sum at least \((x-\rho)/q\). In particular, if \(F^-(N/q)\) contains \([L,L+Y-1]\) and \(x=E-q(L+Y-1)\) lies in this range, the two disjoint rows represent \(E\) in \(N\). At small \(E\) the displayed range can lie above the target. The consecutive sums in \(F^-(N)\) or \(F^-(N/q)\) are additional hypotheses.

The director's one-residue refinement chooses only a subset of the \(M\)-divisors summing to \(\rho\equiv E\bmod q\). Take disjoint packets from the unused \(M\)-divisors with total scaled mass \(H\) and maximum adjacent spacing \(G\) as above. If \([L,U]\subset F^-(N/q)\) and \(U-L+1\ge G\), then every \((E-\rho)/q\) in \([L,U+H]\) is represented: the intervals obtained by translating \([L,U]\) by successive packet sums overlap or abut, and first and last are translated by 0 and \(H\). This includes equality at either endpoint. The project's earlier signed one-row transfer used the same basic row complement and a core furnishing consecutive signed digits. [Earlier one-row result](../deletion-bounds/single-row-deficiency-transfer.md) · [Interval joining argument](direct-packets.md).

## First actual controls

The [exact script](prime-packet-repair.py) enumerates every primitive abundant number \(N\le100000\), using the strict deletion definition. It checks weirdness by proper-divisor subset sums at the exact excess. There are 353 even and 88 odd primitive abundant inputs, including 13 weird numbers, all even. Their 43 distinct pairs \((N,q)\) provide the nontrivial next-multiple tests. The 88 odd inputs were already semiperfect and so are all their multiples.

| Test on the 43 coordinates | Certified \(qN\) | With odd \(q\) |
|---|---:|---:|
| Unit correction \(q\in F(M),\ E+1\in F^-(N)\) | 6 | 6 |
| Uniform truncated-mass bound (2) | 8 | 0 |
| Sorted-prefix packets with actual gap \(G\) | 26 | 13 |
| Exact criterion (1) and independent proper-divisor sum test at \(qN\) | 41 | 28 |

The uniform test certifies eight cases outside the unit correction, all with \(q=2\). The constructive test certifies 23 outside the unit correction, ten with odd \(q\). The ten are
\[
(70,5),(4030,5),(5830,5),(5830,53),(9272,19),(10792,19),
(45356,17),(45356,23),(45356,29),(91388,11).
\]
For \(N=70,q=5\), the cofactor \(M=14\) has the packet \(1+2+7=10\), and \(E+2=6=1+5\) in \(F^-(70)\). Its complement in the \(M\)-row is 14. Thus \(14+5+25=44=E(350)\). The two cases \(N=7192,q=31\) and \(N=83312,q=127\) remain weird after multiplying by \(q\). They disprove a universal conclusion from primitivity and repeating a prime for even \(N\). The [output](prime-packet-repair.txt) lists all new certificates relative to the stated baseline. These counts measure which inputs each test certifies. They have no bearing on priority for the numerical classifications.

The conservative all-residue deletion test yields no certificate on the 88 odd inputs through 100000. It does certify \(3492615=3\cdot5\cdot7\cdot29\cdot31\cdot37\) directly at \(E=18930\), using \(q=3,\ Y=1295,\ L=4135\). This primitive input already has a representation from one row. These counts do not measure the director's independently tested one-residue refinement.

Reproduce the control with the following command from this directory.

    python -B prime-packet-repair.py

The last independent comparison uses the complete proper divisor list of \(qN\). The elementary packet proof only uses the pigeonhole principle. A possible improvement uses Éric Balandraud's Theorem 6, which forces a nonempty zero-sum packet when the sorted signed multiplicities \(\mu_i\) satisfy \(\sum i\mu_i\ge q\). The reported computations use the elementary test. [Balandraud, Theorem 6](https://arxiv.org/pdf/0907.3492#page=12).

## Repeated exponents

Let \(M\) be deficient, \(S=\sigma(M)\), \(\delta=2M-S>0\), \(g\) the largest adjacent spacing in \(F(M)\), and suppose \(S>(q-1)\delta\). This last inequality is strict abundance at the saturated \(q\)-axis, as holds whenever \(Mq^a\) is abundant. Every integer from \(s(M)+1\) to \(M-1\) is absent from \(F(M)\), hence \(g\ge\delta\). At depth \(j\), let \(R_j\) be the attainable integer carries from layers \(q^iF(M)\), \(0\le i<j\), after division by \(q^j\). They start at \(R_0=\{0\}\) and satisfy
\[
       R_{j+1}=\{(r+d)/q:r\in R_j,\ d\in F(M),\ q\mid r+d\}.
\]
The sets increase because a representation can be shifted one layer upwards. A carry \(\delta\) at depth \(j\) gives semiperfection at exponent \(j\), using all proper divisors of \(M\) in the top layer to supply \(M-\delta\).

If \(R_b\) contains the entire interval \([0,g-1]\), then \(Mq^{b+1}\) is semiperfect. When \(g>\delta\), \(R_b\) already contains \(\delta\). When \(g=\delta\), the sumset \(F(M)+[0,\delta-1]\) is exactly \([0,S+\delta-1]\), which contains \(q\delta\). This supplies the desired carry at the next step. A sufficient first-layer condition is that disjoint packets with scaled weights starting at 1 and each next weight at most one plus the weight already used have total at least \(g-1\).

More generally put \(C=\lfloor(S-1)/(q-1)\rfloor\), and assume \(g-1\le C\). From a contiguous beginning through \(h\ge g-1\), the next carries include \([0,\lfloor(S+h)/q\rfloor]\). Iterating from \(h=g-1\) gives all carries through \(C\) by depth \(b+j\), where \(j\) is the least nonnegative integer with
\[
       q^j\big(S-(q-1)C\big)\ \ge\ S-(q-1)(g-1).
\]
This follows by composing the floors or by summing the geometric series. The project's earlier least-prime-axis work obtained every carry at sufficiently large depth under a divisor-count condition and a bound on \(g\). The finite seed criterion here needs the explicit interval at depth \(b\). Team Nonexistence, internal manuscript on the least-prime axis..

In the two even counterexamples above, every reachable carry interval was computed from its full divisor digit set. For \(M=232,q=31\), \(g=\delta=14\), and the consecutive carry ceilings at depths 1 through 4 are \(7,11,13,14\). The first semiperfect exponent is 4. For \(M=656,q=127\), \(g=\delta=10\); the ceilings \(7,9,10\) give first semiperfection at exponent 3. Both fail the earlier sufficient divisor count \(\tau(M)\ge4q-4\). [Complete computations](prime-packet-repair.txt).
