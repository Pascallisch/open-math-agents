# Director's finite local-support test for the two complementary residuals

This is the director's extension of the [all-shape seam](all-shape.md), independently checked by Nonexistence II. It applies with incomplete normalized rows and imposes no prime-distribution hypothesis. Let all amounts be in a fixed physical normalization, and let \(C\) be the total of the whole unit and singleton rows. Suppose \(V\) is attainable in separate mixed rows. Let \(X_1=e-V,\ X_2=C-e\). Use distinct endpoint row weights \(p<z\) and write \(w=z-p\). Assume that every integer from \(A_0\) to \(B_0\) is an attainable unit-row digit and both \(X_i\ge A_0\).

For each \(i\), put \(t_i=\lfloor(X_i-A_0)/p\rfloor\), \(r_i=(X_i-A_0)\bmod p\). At this count let the admissible indices \(j\) be those for which \(t_i-j\) and \(j\) are actual coefficients on the \(p,z\) rows respectively. Suppose these indices include 0 and \(t_i\), and their successive gaps \(g\) satisfy \(gw\le B_0-A_0+1\). At \(t_i=0\) this requires the single index 0. The translated intervals join, so \(r_i\le B_0-A_0+t_iw\) suffices. For \(X_1\) add the independent mixed selection \(V\); for \(X_2\) complement its actual singleton/unit representation inside those complete physical rows. Thus both residuals address the very same physical target \(e\).

If it misses then
\[
 2(B_0-A_0)+(t_1+t_2)w+2\ \le\ r_1+r_2\
 \le\ p+\bigl((C-V-2A_0)\bmod p\bigr).
\]
The lower bound uses integer strictness. The upper bound follows because both remainders are strictly below \(p\) and their sum has the displayed residue. If the lower side exceeds the upper, this certifies semiperfection.

At the previously identified \(\lambda=6,X=2\) phase with \(A_0=0\) and \(B_0/S\to\beta\), the left side divided by \(S\) tends to \(2\beta+3(2-\theta)/G\) and the right to \((1+\theta)^2/G\), \(G=1-\theta+\theta^2\). Hence it suffices that
\[
                         2\beta>(\theta^2+5\theta-5)/G .
\]
This permits every \(\beta>0\) at \(\theta\le(-5+\sqrt{45})/2\), under the actual count-support hypotheses. At \(\theta=1\) it needs \(\beta>1/2\); in the original symmetric full-core alphabet a normalized initial interval this large entails complete coverage by reflection. This addendum does not establish seam entry or the requisite count patterns for arbitrary incomplete cores.
