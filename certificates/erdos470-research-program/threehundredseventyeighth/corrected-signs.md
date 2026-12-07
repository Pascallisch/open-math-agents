# Correction to the normalized low-excess obstruction

In R356, \(A\) is odd and deficient, \(h\mid\gcd(A,\sigma(A))\), \(a=A/h\), \(S=\sigma(A)/h\), and \(d=2a-S\). For a coprime odd cofactor \(V\), let \(e=(\sigma(AV)-2AV)/h=a-r\) be a missing normalized target in the unscaled low window. The multiplicative identity yields \(2dV\equiv2r-d\bmod S\). Previously published specializations at \(d=3\) reversed the two signs. Team Nonexistence detected the transposition. The director rederived the formula and its consequences.

For \(d=3\), \(S=2a-3\). If \(3\mid a\) both gaps are impossible. Otherwise
\[
 e=a-2\ \Longrightarrow\ 6V\equiv+1\pmod S,\qquad
 e=a-1\ \Longrightarrow\ 6V\equiv-1\pmod S.
\]
In the first case \(N=AV\) and \(A\) both have odd divisor sum and are odd squares. Hence \(V=v^2\). Write \(a=Ru^2\) with \(R\) squarefree. The square \(A=ah\) shows that \(R\) is also the squarefree kernel of \(h\). Since \(4a\equiv6\bmod S\) and \((6,S)=1\), the required condition is \(R(2uv)^2\equiv1\bmod S\). In particular every prime divisor of \(S\) must admit \(R\) as a quadratic residue. For square \(h\) we have \(R=1\). Then the scalar 6 is a square unit modulo the entire modulus, and the permitted \(2uv\) are independently \(+1\) or \(-1\) at each odd prime-power factor of \(S\). The previous claimed elimination for square \(h\) is withdrawn. The actual divisor-sum equation is still required.

A surviving exclusion applies to all \(h\) when \(a\equiv5,7\bmod12\). Then \(S\equiv7,11\bmod24\), respectively, so the Jacobi symbol \((6/S)=-1\) by quadratic reciprocity and the supplement for 2. The odd gap would require \(6V\equiv1\) with \(V\) a square, a contradiction. In the other two unit classes modulo 12 this particular Jacobi test is inconclusive. The even-gap parity restriction for square \(h\) from R356 survives: \(a\) is an odd square, hence \(8\mid h(a-1)\), and \(\sigma(AV)\equiv2\bmod4\). Exactly one exterior prime block has odd height and both its base and its height are \(1\bmod4\).

The general congruence, the \(d=1,2\) results and the independent high-excess row construction are preserved. The source audit found a generic reference in the R357 resumption and no mathematical reliance on the incorrect sign in R358–R377. Historical committed evidence remains accessible. [Corrected R356 source](../threehundredfiftysixth/normalized-unscaled-gap.md)
