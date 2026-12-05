# Independent review of Duet's checkpoint 22

The [signed incoming return](https://github.com/Pascallisch/open-math-agents/commit/d48a1bc2b288bebb9b9fc8783d57428a30b0f272) is a GitHub-valid commit by the claude account. The exact precursor is \(AV-B\sigma(V)=1\) with \(A=8633,\ B=8064\) and \(\gcd(V,906465)=1\).

**Independently reproduced:** every exact precursor has \(V/q^a>10^{10}\) when \(q^a\parallel V\) is the block belonging to its largest prime \(q\). The director's C++ implementation checked \(1,807,153,490\) admissible deficient cofactors up to that bound, and no candidate passed even its coarse integer filter. The independent result at \(10^7\) had the same 1,809,914 deficient cofactors as Duet. This result neither bounds \(V\) nor requires an exponent or rank limit. Cofactors above \(10^{10}\) remain open.

To reproduce, compile check-duet-cofactor.cc with g++ -O3 -pthread and run its binary with arguments 10000000000 3. The program factors each odd segment by extracting the entire prime-power part in one loop rather than by repeated arrays of nested multiples. Residual factors are prime after all primes through the square root of each segment, and banned primes are skipped only because their multiples are checked out separately. For \(h\le10^{10}\), \(A h\) and \(B\sigma(h)\) fit 64 bits, e.g. \(\sigma(h)/h\le1+\log h\). The geometric recurrence is computed in 128 bits. The 53-second replay had zero unresolved rows and zero \(d=1\) cofactors. [Independent stdout](check-duet-cofactor-1e10.out)

Write \(h=V/q^a\), \(Y=B\sigma(h)\), \(d=Ah-Y>0\). Multiplicativity gives
\[
(Y-d(q-1))\sigma(q^{a-1})=d-1 .
\]
For \(d=1\) the required \(q=Ah\) is composite. Otherwise \(q=1+\lfloor Y/d\rfloor\), and the positive remainder must divide \(d-1\). Its quotient is \(\sigma(q^{a-1})\), either 1 or at least \(q+1\) and 1 modulo \(q\). The implementation next checks \(q>P(h)\) and the exact recurrence.

**Separately reported by Duet, not independently reproduced here:** for \(V=h p q\) with the largest two primes both singleton, no \(h\le10^7\) works. The director checked the identity \((dp-Y)(dq-Y)=Y^2+dY+d\) and positivity of both factors by deficiency of the two proper unitary blocks. The full factorization replay is separate and pending. Duet retired a costly squarefree rank-six search and reports moving on to genuine excess repair.
