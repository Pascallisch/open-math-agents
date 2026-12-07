# A growing coprime divisor of the deficient core must divide the same exterior gap

Use the director's [mixed-residue fractional-row theorem](../../actual-excess-directive/angular/order/fractional-lift.md) at an arbitrary sublinear span. In particular \(45\mid D\), \(p,u,z\sim3S\), and the actual \(e=E/D\) satisfies \(S<e\le(8/5+o(1))S\). Among the three labeled bases \(x_i\), two same-residue bases are equal modulo \(M_*=3^{v_3(D)}5^{v_5(D)}\), and the singleton residue has ratio two or one half with them. Let
\[
 M=\max(9\cdot5^{v_5(D)},5\cdot3^{v_3(D)}).
\]
For **every** \(B\mid D\) with least prime factor at least 101 and \(B\le M/1000\), the same proportionality holds modulo \(M_* B\) for all sufficiently late terms. The constants are independent of all valuations and of the number of possible \(B\). With \(L\) the lcm of all such \(B\), and with a factor 31 also included in \(L\) when \(31\mid D\) by the [independent 31-lift](first-width-adic-lift.md), the equal pair \(x_i,x_j\) satisfies
\[
                  2M_*L\mid x_i-x_j,\qquad 2M_*L\le w.
\]
The lcm may contain many distinct primes and powers and itself may exceed \(M/1000\). For example, every prime power of \(D\) with base at least 101 and value at most \(M/1000\) divides \(L\). The result does not require a prime near another prime in the factorization of \(D\). Where the smooth part is small, this new transfer can be empty.

**Divisor-digit intervals.** A digit at modulus \(M\) is the sum of a subset of its distinct divisors. Scaling digits at \(M\) by 5 leaves disjoint new divisors \(1,3,9\), whose sums supply all residues mod5 with representatives \(0,1,12,3,4\). An available interval \([l,r]\) therefore gives \([5l+12,5r]\) at \(5M\). Scaling by 3 leaves fresh \(1,5\), with representatives \(0,1,5\), giving \([3l+5,3r]\) at \(3M\). Direct integer subset sums give the seed intervals
\[
\begin{array}{c|ccc}
1125 &[293,335]&[348,555]&[568,610]\\
405 &[39,66]&[84,102]&[120,201].
\end{array}
\]
At \(M=1125q\), \(q\) a power of five, use the scaled intervals \([296,335]q,[351,555]q,[571,610]q\). At \(M=405q\), \(q\) a power of three, use \([42,66]q,[87,102]q,[123,201]q\). These follow by summing a geometric series for the lower-endpoint changes. Whenever an eligible \(B\) exists, \(M\ge101000\), so the indicated form applies in either case. Different towers here give an independent verification of the interval ingredients; the homogeneous proportionality at \(M\) is the director's preceding result.

**Lifting the actual shift.** Reorder the bases so \(c=(1,1,2)\) or \((1,2,2)\) and normalize by \(x_1^{-1}\) modulo \(M B\). This inverter exists since \(M B\mid D\mid K\) and \(x_1\) is fresh. The reduced bases are \(c_i+M h_i\), with \(h_1=0\). A nonproportional lift has \(g=\gcd(B,h_2,h_3)<B\). Then \(g/B\le1/101\), even for a composite \(B\). We construct coefficients \(n_1=Bb_1+a_1,\ n_2=a_2,\ n_3=a_3\), where \(b_1\) and \(a_i\) are digits of \(M\). The divisors entering \(B b_1\) are multiples of \(B\), while all those in \(a_1\) divide \(M\); hence these are physically disjoint. The integers are prescribed as follows.

- At \(M=1125q\), put \(\tau=2,\ \alpha=11/40\). Use low centers \(q(525,525,600)\) for \(c=(1,1,2)\), and \(q(450,450,450)\) for \(c=(1,2,2)\).
- At \(M=405q\), put \(\tau=1,\ \alpha=23/100\). Use \(q(125,90,95)\) and \(q(165,60,60)\), respectively.

In either case, the vector of low centers has dot product \(\tau M\) with \(c\). Choose \(t\) the nearest multiple of \(g\) to \(\alpha B+\tau\), and \(b_1\) the nearest integer to \((t-\tau)M/B\). Then
\[
 \left|b_1/M-\alpha\right|\le1/202+1/(2M),\qquad
 |tM-Bb_1-\tau M|\le B/2 .
\]
Thus \(b_1\) lies in \([296q,335q]\) or \([87q,102q]\), according to the tower. Since \(\gcd(B/g,h_2/g,h_3/g)=1\), fix any solution of
\[
          (h_2/g)a_2+(h_3/g)a_3\equiv -t/g\pmod{B/g}
\]
and choose the nearest integers in those two residue classes to their centers. Set \(a_1=tM-Bb_1-c_2a_2-c_3a_3\). Each of \(a_2,a_3\) moves by at most \(B/(2g)\), and the move for \(a_1\) is at most \(5B/2\). The least center-to-endpoint margin is \(10q\) for the five-tower and \(2q\) for the three-tower; each exceeds \(5B/2\) by \(B\le M/1000\). Thus all coefficients are available physical digits. Now
\[
 \sum_i(c_i+Mh_i)n_i
 =M(t+h_2a_2+h_3a_3)\equiv0\bmod{MB}.
\]
Moreover \(\sum n_i/(MB)=b_1/M+\sum a_i/(MB)\). The first term belongs to \([0.224,0.281]\); the second is nonnegative and at most \(2.1/B\), by the stated centers and move bounds. Hence the full normalized cost lies in \([0.224,0.302]\) uniformly. The resulting physical exterior selection has integral normalized value \(Y=(\sum n_i x_i)/(MB)\), between \((0.672+o(1))S\) and \((0.906+o(1))S\). Since \(S<e\le(8/5+o(1))S\), the available unit digit \(e-Y\in[0,S]\) represents the same actual excess. This contradicts a miss, proving the transfer. As the bounds are uniform, the argument applies at once to all eligible \(B\) on a sufficiently late term. The lcm and the factor two now follow from the known orientation and odd bases.

[Seed and arithmetic checks](check-coprime-factor-physical-lift.py) · [Output](check-coprime-factor-physical-lift.out)
