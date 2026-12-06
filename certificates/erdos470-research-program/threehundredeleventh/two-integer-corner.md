# Three integer roundings remove the extreme spread corner

For odd \(H=M p^2 q^4 r^2\) of exact deficit six with distinct fresh primes \(p<q<r\) and \(\log M/\log p\le1+o(1)\), one has
\[
             r\le p^{35/8+o(1)}.
\]
Thus in the three complete even-block regime of R306, its prior upper exponent \(9/2\) drops to \(35/8\). This statement imposes no exponent or rank bound on \(M\). It is an asymptotic necessary condition on an intermediate exactly deficient family, not a bound for every odd weird number.

## Scales and two expansions

It suffices to rule out any sequence with \(r\ge p^{9/2-\eta}\), for fixed \(0<\eta<1/8\). This has the fixed spread gap required in [R310](../threehundredtenth/first-prime-short-offset.md). Use its notation \(d,d_1,d_2,h,k,w,\ell\) and put
\[
 B=Mp^2q^4,\quad j=2B-d_2r,\quad
 H_0=\frac{d p^2}{q},\quad L_0=\frac{H_0^2}{p},\quad
 u=\frac p q,\quad v=\frac q{p^2},\quad a=\frac{q^3}{p^5},\quad b=\frac{k}{H_0}.
\]
Here \(d=p^{o(1)}\), \(h,k,w,\ell,j>0\), \(2M=dp-h\). The last square gives exactly
\[
            d_2=6+j(r+1),\qquad j(r^2+r+1)=2B-6r .
\]
In particular \(r^2<dp^3q^4\). With \(q\ll d p^{3/2}\) from R310 this yields
\[
 p^{3/2-\eta/2-o(1)}\le q\le p^{3/2+o(1)},\qquad
 r\le p^{9/2+o(1)}.
\]
By these bounds and R310's estimates, \(L_0,k\le p^{\eta+o(1)}\), \(j\le p^{2\eta+o(1)}\), \(u\le p^{-1/2+\eta/2+o(1)}\), \(u^{-1}\le p^{1/2+o(1)}\), \(v,a\le p^{-1/2+o(1)}\), and \(b\le p^{-1/2+\eta+o(1)}\). For \(b\) use \(k\asymp d p^3q/r\) and hence \(b\asymp p q^2/r\).

The exact first two equations of R310 give
\[
 \frac{h}{H_0}=\frac{1-q/p^3+k/(d p^3)}{1+1/p+u}
             =1-u+O(p^{-1+\eta+o(1)}),\qquad
 \frac{w}{d q/p}=\frac{1+(d+h-k)/(dq)}{1+1/p}
             =1+O(p^{-1+\eta+o(1)}).
\]
In the second formula \(h/(dq)=O(u^2)\) and \(k/(dq)=O(p^3/r)\). The R310 remainder \((p+1)\ell=h^2+3dh+3d^2-dw-hk\) thus gives
\[
 \frac{\ell}{L_0}=1-2u+3v-a-b+O(p^{-1+3\eta/2+o(1)}).       \tag{1}
\]
In particular, the product \(bu\) contributes at most the displayed remainder, while \(d^2/H_0^2=v^2\), \(dw/H_0^2=a(1+O(p^{-1+\eta+o(1)}))\), and \(p/(p+1)=1+O(1/p)\).

On the other hand, \(k=(d_2-d_1)/P_3(q)\) gives
\[
 \frac{kq^3}{jr}
 =\frac{1+1/r+(6-d_1)/(jr)}{1+1/q+1/q^2+1/q^3}
 =1+O(p^{-1+\eta+o(1)}).
\]
Indeed \(j r^2\asymp d p^3q^4\) by the signed equation and \(2B\asymp dp^3q^4\), so \(d_1/(jr)\ll r/q^5\le p^{-3+5\eta/2+o(1)}\). Also the exact last-square identity gives \(j r^2/(d p^3 q^4)=1-h/(dp)+O(p^{-1+\eta+o(1)})\), since \(6r/(d p^3q^4)\) and \(1/r\) are smaller. Using \(h/(dp)=u(h/H_0)\) proves
\[
       \frac{d k^2}{jL_0}=1-u+O(p^{-1+\eta+o(1)}).          \tag{2}
\]

## The first rounding and the residual polynomial

Equations (1) and (2) give
\[
      d k^2-j\ell=O(jL_0 p^{-1/2+\eta+o(1)})
                =O(p^{-1/2+4\eta+o(1)})=o(1).
\]
It is an integer, so \(d k^2=j\ell\). Subtract (1) and (2) again and divide by \(u\). With \(t^2=q^2/p^3=d^2/L_0\), we have exactly \(v/u=t^2,\ a/u=t^4,\ b/u=(k/d)t^2\). Retaining this factor of \(d\) gives
\[
           1+(k/d-3)t^2+t^4=O(p^{-1/2+3\eta/2+o(1)}).
\]
As \(t^2\le p^{o(1)}\) and \(k\le p^{\eta+o(1)}\), replacing \(t^2=d^2/L_0\) by \(d^2/\ell\) costs \(O(p^{-1/2+2\eta+o(1)})\), using (1). Multiply by \(\ell^2\le p^{2\eta+o(1)}\). A second integer therefore vanishes:
\[
              \ell^2+(dk-3d^2)\ell+d^4=0.                \tag{3}
\]
The final arithmetic of (3), together with \(d k^2=j\ell\), is addressed separately below.

## The third rounding is parity-free

Let \(F=\ell^2+(dk-3d^2)\ell+d^4\), now zero. Positivity in
\(\ell/d^2+d^2/\ell=3-k/d\) implies \(0<k\le d\) and \(\ell<3d^2\). The other exact R310 identity, after using \(2M=dp-h\), gives
\[
 (d^3+\ell h)p
     =h^3+(3d-k)h^2+(4d^2-\ell)h+2d^3-d\ell .
\]
Divide the right side by \(h+d^3/\ell\). Since \(F=0\) means \(3d-k=\ell/d+d^3/\ell\), the quotient is \(h^2+(\ell/d)h+3d^2-\ell\) and the remainder is \(d^2 k-2d^5/\ell\). Clearing denominators gives the exact divisibility identity
\[
 (d^3+\ell h)\bigl[d\ell p-dh^2-\ell h-d(3d^2-\ell)\bigr]
              =d^3\ell k-2d^6.                          \tag{4}
\]
Its right side has subpower size, as \(d=p^{o(1)}\), while \(d^3+\ell h\ge h\gg p^{1/2-o(1)}\) since \(h\asymp d p^2/q\). Therefore \(\ell k=2d^3\). Replacing \(dk\ell\) in \(F=0\) gives
\(\ell^2-3d^2\ell+3d^4=0\), impossible by its negative discriminant. This proves the stated bound without any assumption on the parity of \(\sigma(M)\) or the squarefree kernel of \(M\).

As a separate cross-check supplied by Team Nonexistence, in the parity lane \(4\mid\sigma(M)\) we already have \(d\equiv2\pmod4,\ k\equiv0\pmod4\) (the latter follows from \(d_1\equiv2\pmod4\)). For \(k>d\), \(F=0\) cannot have two positive reciprocal normalized roots, and \(k=d\) violates parity. For \(0<k<d\), writing \(d=2D,k=4K\) produces
\((d-k)(5d-k)/4=(D-2K)(5D-2K)\equiv5\pmod8\), so the discriminant \(d^2(d-k)(5d-k)\) cannot be square. The third-rounding argument is needed to handle the unrestricted parity case.

Director expansions and parity-free divisibility argument. Team Nonexistence detected the missing normalization factor in the preliminary proposed polynomial and independently derived the mod-eight variant and verified the parity-free identity and magnitude comparison. The replay checks exact polynomial identities, power bookkeeping and synthetic controls. Surviving lower spreads, higher block ranks and the exact problem remain open.
