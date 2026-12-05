# The sole odd-exponent block cannot dominate on an infinite exponent progression

Let \(A=8633=89\cdot97\), \(B=8064\), and \(AV-B\sigma(V)=1\), with \(V\) odd and coprime to \(906465=3\cdot5\cdot7\cdot89\cdot97\). Suppose \(V=r^aU\), where \(r\) is a prime, \(a\) is odd, \(U=Z^2\), and \(r\nmid Z\). This is the [exact precursor obligation](../hundredfortyninth/prior-cap-synthesis.md), not all hypothetical odd weird numbers.

**Theorem.** If \(a\equiv5\bmod 7\,657\,816\,320\), then \(r^a<(8633/14632)U\). In particular the odd block cannot be at least as large as the entire square part. There is no prime-count, size, or exponent bound on \(U\).

Write \(R_j=\sum_{i=0}^j r^i\) and \(D=AU-B\sigma(U)>0\). The strict inequality follows since \(\sigma(U)/U<\sigma(V)/V<A/B\). Multiplicativity gives \(D R_a-AU R_{a-1}=1\). Since \(R_a=1+rR_{a-1}\), \(k=(D-1)/R_{a-1}\) is a nonnegative integer. If \(k=0\) then \(AU=r\), impossible. Thus
\[
AU=r+kR_a,\qquad B\sigma(U)=r-1+kr^a,\qquad D=1+kR_{a-1}.
\]
The [kernel congruence](../hundredfiftyfirst/RESUME.md) gives \(r\equiv17\bmod24\). The exact precursor makes \(\sigma(V)\), and hence \(R_a\), coprime to \(A\). Since \(\sigma(U)\) is odd, the identities require
\[
k\equiv-rR_a^{-1}\pmod A,\qquad
k\equiv(B+1-r)r^{-a}\pmod {2B}.
\]
Also \(r+kR_a\) is \(A\) times a unit square modulo \(2B\).

Take \(a=5\). The earlier [output character](../hundredfiftysecond/all-factor-signature-density.md) forces matching nonzero signs at 89 and 97 for each of \(\Phi_2(r),\Phi_3(r),\Phi_6(r)\). The two integer replays count 990 admissible residue pairs at 89 and 97, giving 842 distinct quotient residues modulo \(A\). Modulo \(2B\) there are 288 pairs \((k,r)\), with 96 distinct quotient residues. The only values passing both tests below 14632 are 2464, 6064 and 8584.

**The missing prime is 5.** Both \(r\) and \(Z\) are units modulo 5. For \(r=1,2,3,4\bmod5\), \(R_5=1,3,4,0\bmod5\), respectively, while \(AZ^2\) is either 2 or 3. For \(k\equiv4\bmod5\) the four right-hand sides \(r+kR_5\) are \(0,4,4,4\), impossible. All three small quotients are 4 modulo 5. Hence \(k\ge14632\) and \(AU=r+kR_5>14632r^5\). The bound does not say that the value \(k=14632\) is attained.

For any prime power \(p^e\) and unit \(r\), \(t=p^e(p-1)\) satisfies \(r^t=1\) and \(1+r+\cdots+r^{t-1}=0\bmod p^e\). If \(r-1\) is invertible, divide \(r^t-1\) by \(r-1\). Otherwise each of the \(e\) factors \(\sum_{i=0}^{p-1}r^{i p^j}\) for \(0\le j<e\) is divisible by \(p\), and grouping \(t\) terms into consecutive blocks of length \(p^e\) finishes the proof. The least common multiple over prime powers \(256,9,7,5,89,97\) is \(T=7657816320\). For \(a\equiv5\bmod T\), both \(R_a\) and \(r^a\) have the same residues as at \(a=5\) modulo \(A,2B,5\). Also \(6\mid a+1\), so all three cyclotomic factors remain mandatory. This proves the result over the whole progression.

Director derived the mod-5 cut and period. Team Nonexistence independently derived the intermediate CRT checks and audited the mod-5 cut and transfer. [Director replay](check-dominant-curves.py) · [Team audit](8633-k6-audit.md) · [Team replay](check-8633-k6-independent.py)
