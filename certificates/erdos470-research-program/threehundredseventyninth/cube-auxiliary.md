# Independent bounded elimination of the cube and square

For the cube base \(x\) and square base \(y\), both exceed 12 and \(1/2<y/x<2\). With \(p<q\), if \(p=x\) then \(0<K<2+4/p+1/p^2<3\), so \(K=1\). If \(q=x\), then \(1<K<4+2/p+1/p^2<5\), giving \(K=3\). The lower bound uses \(Sq/p^2>1\) and \(e(p-1)(q-1)>S\). These inequalities follow directly from the main proof.

Write \(Z=(1+x+x^2+x^3)(1+y+y^2), T=Z-x^3y^2, t=y/x\). From the two exact equations one gets
\[
 F=(3xy+K)(2T-1)-2(x+y-1)(3Z-1)=0.
\]
Its degree-four homogeneous part is \(2x^2Q\) with \(Q=Ky^2+Kxy-3x^2\). Write the remaining part as \(x^3f_3(t)+x^2f_2(t)+xf_1(t)+f_0\). In the following table \(f_3(t)=A(t)Q(1,t)+B(t)\).

| \(K\) | \(A\) | \(B\) | \(f_3\) | \(f_2\) | \(f_1\) | \(f_0\) |
|---|---|---|---|---|---|---|
| 1 | \(8-6t\) | \(26-24t\) | \(-6t^3+2t^2+2t+2\) | \(2t^2-t+2\) | \(4t+4\) | 5 |
| 3 | \(4-2t\) | \(18-12t\) | \(-6t^3+6t^2+6t+6\) | \(6t^2+3t+6\) | \(8t+8\) | 7 |

At \(0<t<2\), \(|f_3|\le90,\ |f_2|\le36,\ |f_1|\le24,\ |f_0|\le7\). Thus \(|Q|\le(90x+36+24/x+7/x^2)/2<47x\). The integer \(G=2Q+xB(t)\) satisfies \(|G|\le |A|\,|Q|/x+36+24/x+7/x^2<416\). For each integer \(c\) in \([-416,416]\), form the resultant in \(y\) of \(F,G-c\). Integer roots \(x\) divide its constant coefficient, which the exact replay checks is nonzero in all 1,666 rows. The program factors those coefficients by trial division and tests every prime factor \(x\ge13\) in the entire resultant. For \(K=1,3\) it tests respectively 1,460 and 1,309 prime candidates, counting across rows. Neither has any root. [Exact code](cube-curves.py) · [Receipt](cube-curves.out)

The literature scout independently found the shorter modular proof in the [main note](two-base-low-excess.md).
