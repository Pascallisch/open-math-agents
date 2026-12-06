# A first fold failure leaves no single block, and two blocks must be squares

Work in the short, same-kernel, exact deficit-six setting of [R301](../threehundredfirst/dense-shell-from-deficit-six.md). Denote the least original fresh prime by \(q_0\), and write \(L=\log q_0\). Start with the certified shell and its proper-divisor interval, with lower endpoint \(g\) and shell scale \(X\). Apply the optional prime-power folds in increasing order of the remaining bases. If the first certified fold failure is at \(p\), let \(M\) be the unitary product already folded and let \(W=H/M\) be the remaining suffix, all of whose bases are at least \(p\). Here “failure” is failure of this sufficient interval criterion, not failure of subset-sum representability.

For large \(q_0\), \(W\) cannot consist of one complete block. If it consists of exactly two, then \(W=p^2z^2\) with \(p<z\). Write \(d=2M-\sigma(M)>0\). There are absolute constants in the bounds
\[
                  (p/d)^{3/2}\ll z\ll \sqrt d\,p^{3/2}.
\]
There is a positive integer \(j\equiv0\pmod4\), with \(48\le j\ll d^4\), satisfying
\[
 j(z^2+z+1)+6z=2Mp^2,qquad
 (2jz+j+6)^2-8Mj p^2=-3(j-6)(j+2).
\]
In particular, for each \(p,j\), the first congruence modulo \(p^2\) leaves at most two positive possibilities for \(z\) under the upper bound. The two-block case is restricted, not excluded.

## The first failure gives a small actual prefix deficit

The current interval \([g,U]\) has \(U\gg M/L\). Its upper endpoint grew by the divisor-sum factors of all folded blocks, while its initial upper endpoint was \(\gg P_0/L\) for the shell product \(P_0\). At failure, \(U-g<pg-1\). By the size of the initial interval, \(U\gg g\), so \(p\gg M/(gL)\). R301 folds automatically through \(\exp(cX)\) and bounds the number \(k\) of remaining complete blocks by \(O(L^{A+\beta})\). The same bound applies if further bases are folded before the first failure.

If \(k\ge1\), use \(I(M)=(2-6/H)/I(W)\) with \(I(N)=\sigma(N)/N\). Since \(I(W)\le(1-1/p)^{-k}=1+O(k/p)\), we get
\[
 0<d=\frac{2M(I(W)-1)+6/W}{I(W)}
      \ll k gL+1.
\]
This is polynomial in \(q_0\) by R301; \(p>\exp(cX)\) grows faster than any fixed power of \(q_0\). In particular \(d^B=o(p)\) for every fixed positive \(B\). All suffix exponents are positive and even since the squarefree kernel is unchanged.

For an odd fresh base \(v\), define \(P_a(v)=1+v+\cdots+v^a\). For **any** decomposition \(H=M'v^a\) with \(a\ge2\), \(v>6\) and \(v\nmid M'\), let \(d'=2M'-\sigma(M')>0\). The exact signed identity reads
\[
          (2M'-d'v)P_{a-1}(v)=d'-6.
\]
Its integer coefficient cannot vanish because \(v\nmid2M'\), and cannot be negative: then the left side is at most \(-(v+1)\) but the right side is at least \(-5\). It is therefore positive. When \(k=1\), the magnitude of the right side is less than \(p+1\) by the first-failure bound, a contradiction.

## For two blocks, both exponents are two

Write \(W=p^a z^b\) with \(p<z\), \(S=\sigma(M)=2M-d\), and \(d'=2Mp^a-\sigma(Mp^a)>0\). Put \(h=dp-2M\ne0\). We have
\[
                      (p-1)d'=h p^a+S.
\]
If \(h=-u<0\), then positivity gives \(u(p^a-1)<dp-d\), impossible for \(p\gg d\), \(a\ge2\). Thus \(h>0\), \(S<dp\). The last-block identity at \(z\) gives
\[
                  z<\frac{2Mp^a}{d'}<\frac{dp^2}{h}.
\]

Saturating both prime-power indices gives the positive integer
\[
 G=S pz-2M(p-1)(z-1)
       \le S\left(\frac z{p^a}+\frac p{z^b}\right).
\]
Positivity follows already by saturating the last block only, using \(2Mp^a-d'z>0\), and then increasing the other factor. The upper bound uses the exact signed deficit \(6\), whose term after saturation is nonpositive, and \(1-(1-x)(1-y)\le x+y\) for the two geometric remainders. Saturating just one block gives the positive integers
\[
 G_p=\frac{S P_b(z)-6(p-1)}{p^a},\qquad
 G_z=\frac{S P_a(p)-6(z-1)}{z^b}.
\]
Positivity in each ordering is the last-block identity above.

If \(a\ge4\), then \(S z/p^a<d^2/p=o(1)\). Thus the \(p/z^b\) term must supply at least \(1/2\), forcing \(z^b<2dp^2\). Since \(z>p\gg d\), it follows that \(b=2\). But then \(0<G_p\ll d^2/p<1\). Therefore \(a=2\). Now \(G_z\ge1\) gives \(z^b\le S P_2(p)\ll d p^3\), so \(b\ge4\) is impossible as well. This argument does not bound the two exponents in advance.

## A signed symmetric resultant and a bounded Pell parameter

For the remaining square pair, put \(s=p+z\), \(t=pz\), \(C_s=s^2+s+1\), \(B_s=t(s-1)+C_s\), \(K=dt-S(s-1)\), and \(m=ds-K\). The elimination in [R269](../twohundredsixtyninth/square-pair-symmetric.md) gives three exact identities, keeping the negative excess:
\[
 S B_s=d t^2-6,\qquad Kt=S C_s+6,\qquad
 S[(2d+m)s+d-m]=(ds-m)^2-6d.
\]
Also \(m B_s=d[s C_s-t(2s+1)]-6(s-1)\), so \(m>0\) for large \(s\), since \(t\le s^2/4\); and \(m\ll d z/p\) by \(B_s\ge t(s-1)\). Clearing denominators in the third identity gives
\[
 (2d+m)s+d-m\ \mid\ (m^2+dm+d^2)^2-6d(2d+m)^2.
\]
Unlike at positive excess the right side might algebraically vanish. If it is zero, \(6d\) is an integer square and \(d=6u^2\). The ratio \((m^2+dm+d^2)/(2d+m)\) is strictly greater than \(d/2\) for \(m>0\), so \(6u>3u^2\), forcing \(u=1\). Then \(m=6\), the third identity gives \(S=2(s-2)\), and \(K=6(s-1)\) yields \(t=(s^2-1)/3>s^2/4\), impossible. The signed remainder is therefore nonzero. Its magnitude is \(O((d+m)^4)\), whereas the modulus is \(\gg(d+m)s\). Consequently \(s\ll(d+m)^3\ll(dz/p)^3\), giving \(z\gg(p/d)^{3/2}\). The other bound follows from \(z^2\le S P_2(p)\ll d p^3\).

Set \(j=G_z=2Mp^2-d'z\). The last-block relation shows \(d'=j(z+1)+6\), giving the claimed integral equation and its discriminant form. Also \(0<j\le S P_2(p)/z^2\ll d^4\). The folded prefix contains the 5 and 7 blocks of odd exponent, hence \(4\mid\sigma(Mp^2)\) and \(d'\equiv2\pmod4\). Oddness implies \(4\mid j\). For \(j=4\), reduction modulo \(p^2\) gives \(p^2\mid 2(2z+1)(z+2)\), yet the two linear factors share only a divisor of 3. This is impossible at \(p>3\) because \(z=o(p^2)\). Thus \(j\ge8\). Reduction of the same exact equation modulo \(5\) and \(7\) requires
\[
             j\bmod5\in\{1,3,4\},\qquad j\bmod7\in\{4,5,6\}.
\]
To check this, divide the congruence by the unit \(z\), giving \(j(z+1+z^{-1})=-6\) in each field, and test the four or six nonzero residues. Among positive multiples of four, the first two eligible values are 4 and 48. Thus \(j\ge48\). If \(j=48\), the equation forces \(3\mid M\), and its discriminant \(-6300\) cannot be a square modulo \(7^2\) or \(5^3\). For the latter, its 5-adic valuation is two and the residual unit is 3 modulo 5. Thus the assumed odd heights of 5 and 7 in \(M\) must both be one in this smallest cell. In general the discriminant \(-3(j-6)(j+2)\) is nonzero modulo \(p\), because \(p\) exceeds every fixed power of \(d\). The leading coefficient \(j\) is also a unit. Each of at most two simple roots lifts uniquely modulo \(p^2\), and \(z<p^2\) for large \(q_0\), proving the two-candidate assertion. If \(J\) is the fixed squarefree kernel of \(M\), then \(2Jj\) is not a square: otherwise the discriminant identity is a nonzero difference of squares of magnitude at least \(2jz\), while its right side is \(O(j^2)\) and \(z\gg j\).

The proof uses the actual signed target, not presumed semiperfection of a deficient core. No claim is made for three or more outliers, for every excess, or for unrestricted first-abundance candidates. The director derived the first-failure, saturation and Pell reductions. Team Nonexistence independently checked the signed inequalities, the zero-remainder exception and the root lift, including the distinction between excluding \(j=4\) and excluding the whole pair. [Exact signed algebra replay](check-signed-pair.py) treats symbolic data and one genuine one-block control separately.
