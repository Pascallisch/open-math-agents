# A growing coprime divisor of the deficient core must divide the same exterior gap

Use the director's [mixed-residue fractional-row theorem](../../actual-excess-directive/angular/order/fractional-lift.md) at an arbitrary sublinear span. In particular \(45\mid D\), \(p,u,z\sim3S\), and the actual \(e=E/D\) satisfies \(S<e\le(8/5+o(1))S\). Among the three labeled bases \(x_i\), two same-residue bases are equal modulo \(M_*=3^{v_3(D)}5^{v_5(D)}\), and the singleton residue has ratio two or one half with them. Let
\[
 M=\max(9\cdot5^{v_5(D)},5\cdot3^{v_3(D)}).
\]
For **every** \(B\mid D\) with \(B>1,\ \gcd(B,15)=1,\ B\le M/1000\), the same proportionality holds modulo \(M_* B\) for all sufficiently late terms. The constants are independent of all valuations and of the number of possible \(B\). With \(L\) the lcm of all such \(B\), and with a factor 31 also included in \(L\) when \(31\mid D\) by the [independent 31-lift](first-width-adic-lift.md), the equal pair \(x_i,x_j\) satisfies
\[
                  2M_*L\mid x_i-x_j,\qquad 2M_*L\le w.
\]
The lcm may contain many distinct primes and powers and itself may exceed \(M/1000\). For example, every prime power of \(D\) with base other than 3 or 5 and value at most \(M/1000\) divides \(L\). The result does not require a prime near another prime in the factorization of \(D\). Where the smooth part is small, this new transfer can be empty.

**Divisor-digit intervals.** A digit at modulus \(M\) is the sum of a subset of its distinct divisors. Scaling digits at \(M\) by 5 leaves disjoint new divisors \(1,3,9\), whose sums supply all residues mod5 with representatives \(0,1,12,3,4\). An available interval \([l,r]\) therefore gives \([5l+12,5r]\) at \(5M\). Scaling by 3 leaves fresh \(1,5\), with representatives \(0,1,5\), giving \([3l+5,3r]\) at \(3M\). Direct integer subset sums give the seed intervals
\[
\begin{array}{c|ccc}
1125 &[293,335]&[348,555]&[568,610]\\
405 &[39,66]&[84,102]&[120,201].
\end{array}
\]
At \(M=1125q\), \(q\) a power of five, use the scaled intervals \([351,555]q,[571,610]q\). At \(M=405q\), \(q\) a power of three, use \([42,66]q,[87,102]q,[123,201]q\). These follow by summing a geometric series for the lower-endpoint changes. Whenever an eligible \(B\) exists, \(M\ge7000\), so the indicated form applies in either case. Different towers here give an independent verification of the interval ingredients; the homogeneous proportionality at \(M\) is the director's preceding result.

**Lifting the actual shift.** Reorder the bases so \(c=(1,1,2)\) or \((1,2,2)\) and normalize by \(x_1^{-1}\) modulo \(M B\). This inverter exists since \(M B\mid D\mid K\) and \(x_1\) is fresh. The reduced bases are \(c_i+M h_i\), with \(h_1=0\). A nonproportional lift has \(g=\gcd(B,h_2,h_3)<B\). Write \(z=B/g\); it is odd, coprime to 15, and at least 7. Choose a coefficient \(a_i\) available from divisors of \(M\) in each row. Also choose \(b_i\) on the two rows with equal small coefficient \(\gamma\) (put \(b_i=0\) on the remaining row), with total \(h=\sum b_i\). The final coefficients \(n_i=a_i+B b_i\) are physical: all low constituent divisors divide \(M\), all high constituent divisors are multiples of \(B\), and both divide \(MB\). Every integer \(0\le h\le M/2\) can be split this way. At \(M=9\cdot5^s\), the two rows have two copies of \(5^j\) and \(3\cdot5^j\), \(0\le j\le s\). At each level they produce every digit \(0,\ldots,8\), giving the full interval \([0,2(5^{s+1}-1)]\). At \(M=5\cdot3^s\), two copies of \(3^j,\ 0\le j\le s\), give all integers up to \(3^{s+1}-1\).

Choose two sets of low centers as follows. At \(M=1125q\), put \(\tau=2\) and take \(q(525,525,600)\) for \(c=(1,1,2)\), \(q(450,450,450)\) for \(c=(1,2,2)\). At \(M=405q\), put \(\tau=1\), using \(q(125,90,95)\) and \(q(165,60,60)\), respectively. If \(L_0\) denotes the sum of the three centers divided by \(M\), then
\[
 L_0\in\{22/15,6/5,62/81,19/27\}.
\]
The dot product of each center vector with its \(c\) equals \(\tau M\).

Take the integer \(n\) nearest to \(\gamma z[4/15-(L_0-\tau/\gamma)/B]\), except when \(\gamma=1,z=7\), when set \(n=2\). Put \(t=gn\), and let \(h\) be the nearest integer to \((t-\tau)M/(\gamma B)\). Define
\[
 C_0=\frac{n}{\gamma z}+\frac{L_0-\tau/\gamma}{B}.
\]
For \(\gamma z\ge11\), \(|C_0-4/15|\le1/(2\gamma z)\le1/22\). The target for \(h/M\) is \(C_0-L_0/B\), strictly positive: for \(\gamma=1\), \(B\ge11,\ L_0\le22/15\); for \(\gamma=2\), \(B\ge7,\ L_0\le6/5\). In the exceptional case \(\gamma=1,z=7\), this target is \((2g-\tau)/B\ge0\), and \(22/105\le C_0\le2/7\), as \(L_0-\tau\in[-8/15,0]\). In either case \(0\le h\le M/2\).

Since \(\gcd(z,h_2/g,h_3/g)=1\), take a solution of
\[
              (h_2/g)a_2+(h_3/g)a_3\equiv-n\pmod z .
\]
Move \(a_2,a_3\) from their centers to the nearest representatives of those residues. Set \(a_1=tM-\gamma B h-c_2a_2-c_3a_3\). Each of \(a_2,a_3\) moves at most \(B/(2g)\); the first center moves at most \(\gamma B/2+2B/g\le3B\). The least available margin is \(10q\) for the five-tower and \(2q\) for the three-tower, both larger than \(3B\) by the hypotheses. All low digits are therefore available. In the original rows,
\[
 \sum_i(c_i+Mh_i)n_i\equiv M(t+h_2a_2+h_3a_3)\equiv0\bmod{MB}.
\]
Their final cost satisfies
\[
 \left|\frac{\sum n_i}{MB}-C_0\right|\le \frac{9}{2M}.
\]
The high-digit rounding contributes \(1/(2M)\), while the three low moves contribute at most \(4/M\). Since \(M\ge7000\), the actual cost belongs to \([0.208,0.314]\), uniformly separated from \(1/5\) and \(1/3\). The normalized exterior sum is an integer \(Y\) between \((0.624+o(1))S\) and \((0.942+o(1))S\). Thus \(0\le e-Y\le S\) and the free unit row finishes the representation. This rules out every nonproportional lift simultaneously, since the numerical margins are absolute. The lcm and the factor of two follow from the common orientation and odd bases.

[Seed and arithmetic checks](check-coprime-factor-physical-lift.py) · [Output](check-coprime-factor-physical-lift.out)
