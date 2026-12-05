# A modulo-9 obstruction for the pure ternary cofactor

Let \(U\) be an odd square coprime to 3 such that each input block has exponent \(3^{u_p}-1\), \(u_p\ge1\). Write \(S=\sigma(U)\), \(v=v_3(S)\), \(S_0=S/3^v\), and let \(t\) count the distinct primes \(p\mid U\) with \(p\equiv4\) or \(7\bmod9\). Then
\[
S_0\equiv1\bmod3,\qquad
v=\sum_{p\equiv1\bmod3}u_p,\qquad
U S_0\equiv4^t\bmod9,\qquad 0\le t\le v .
\]
The first two statements follow from the exact output layers and odd-prime lifting. For \(p\equiv-1\bmod3\), \(p^{3^{u_p}}\equiv-1\bmod9\), so
\[
p^{3^{u_p}-1}\sigma(p^{3^{u_p}-1})
 \equiv 2/[p(p-1)]\equiv1\bmod9 .
\]
For \(p\equiv1\bmod3\), each \(\Phi_{3^i}(p)\) contributes exactly one factor of 3. Its unit part is \(1\bmod9\) for \(i\ge2\) by the output order lemma. The normalized first layer \(\Phi_3(p)/3\) has residues \(1,7,1\) at \(p\equiv1,4,7\bmod9\), respectively. Multiplying by \(p^{3^{u_p}-1}\equiv p^2\bmod9\) gives \(1,4,4\). Multiplication over the blocks proves the statement.

If \(v=0\), all input primes are \(-1\bmod3\) and \(US\equiv1\bmod9\). If \(v=1\), exactly one input prime is \(1\bmod3\), it has exponent exactly 2, and \(US_0\) must be \(1\) or \(4\bmod9\). If \(v=2\) and \(US_0=7\bmod9\), there must be exactly two input primes \(1\bmod3\), both squared and both \(4\) or \(7\bmod9\).

## Use on the exact precursor

With \(A=8633,\ B=8064,\ V=r^a U,\ a\) odd, and the [exact quotient equations](../hundredfiftyeighth/exact-overlap-bridge.md), put \(F=r-1+kr^a\); the required \(S=F/B\) is positive. Suppose \(k\equiv14632\bmod81\) and \(a\equiv5\bmod54\), with the established \(r\equiv17\bmod24\). These are congruence classes, not fixed-size conditions. The unit \(r\) and \(a\) make this exact test periodic modulo 81.

The mod-81 computation gives \((v_3(F),\,F/3^{v_3(F)}\bmod3)=(2,2),(2,2),(3,1)\) when \(r\equiv2,5,8\bmod9\), respectively. Since \(B/9=896\equiv2\bmod3\), the last case forces \(S_0\equiv2\bmod3\) and is impossible. Both surviving cases have \(v=0\). Computing \(AU=r+kR_a\) modulo 9 and \(S\) modulo 9 from \(F\bmod81\), the test \(US\equiv1\bmod9\) leaves exactly \(r\equiv2\) or \(5\bmod27\). These classes are necessary, not sufficient.

The joint unit criterion also rejects each of the three previous certified two-square local controls using the target \(J\), even though they passed the separate factorwise character checks. Those controls already fail exact equality. This explains an additional missing structural constraint on their required output, without suggesting a new witness.

Director derived the congruence and periodic filter. Team Nonexistence independently verified the residue enumeration and unit identity and supplied an [independent audit](precursor-pure-ternary-audit.md). [Integer checks](check-layer-budgets.py)
