# A short eliminant for an exact last square cuts the high-spread branch

Let odd \(H=Aq^b r^2\) have exact positive deficit \(D=2H-\sigma(H)>0\), with distinct odd fresh primes \(q,r\), and \(r>D+1\). No bound on positive \(b\), the cofactor rank or primality spread is needed. Write \(S=\sigma(A)\), \(Q=q^b\), \(T=q-1\), and
\[
                    j=2AQ-r\bigl(2AQ-\sigma(AQ)\bigr).
\]
Then \(j\) is a positive integer and
\[
      Q\mid S^2-(j+D)TS+j^2T^2. \tag{1}
\]
If \(j>D\) **or** \(S>2D(q-1)\), the displayed divisible integer is positive, and in particular at least one of
\[
                  q^{b/2}\le\sqrt8\, A,
       \qquad     r^2\le 2\sqrt2\,Aq^{b/2+1}                 \tag{2}
\]
holds. These are useful even when the signed size envelopes by themselves permit very large \(r\).

## Eliminate the last prime without increasing the degree of the modulus test

Set \(d_2=2AQ-\sigma(AQ)>0\); it is positive because \(H\) is deficient. From the exact \(r^2\) equation,
\[
         j(r+1)=d_2-D,qquad j(r^2+r+1)+Dr=2AQ.
\]
The coefficient \(j\ne0\) since \(r\nmid 2AQ\). A negative value would give \(d_2-D\le-(r+1)\), impossible at \(r>D+1\). Also \(j r^2=\sigma(AQ)-D(r-1)<2AQ\).

Multiplicativity and the geometric sum yield
\[
   T\bigl(j(r+1)+D\bigr)
     = T d_2
     = S+Q\,[2AT-Sq].
\]
Thus \(Tjr\equiv S-(j+D)T\pmod Q\). Multiply the exact quadratic in \(r\) by \(jT^2\), substitute this congruence and reduce to obtain (1). Nothing was divided modulo \(Q\). As a quadratic in \(S\), the expression in (1) has discriminant
\[
                            (D-j)(D+3j)T^2 .
\]
If \(j>D\), the quadratic is positive for every real \(S\) (its leading coefficient is one and the discriminant is negative). If \(j\le D\) and \(S>2DT\), then \(S>(j+D)T\), so again it is positive. Its upper bound is \(S^2+j^2T^2\le 4A^2+j^2q^2\), since the omitted term is negative. Therefore either \(4A^2\ge Q/2\), or \(j^2q^2\ge Q/2\). In the latter case use \(j r^2<2A Q\) to get the other inequality in (2).

## The same low-coordinate elimination at any even last height

More generally let the last block be \(r^c\) with even \(c\ge2\), retain \(Q=q^b\), and define \(j=2AQ-rd_2\) with the same \(d_2\). The exact identities are
\[
 jP_{c-1}(r)=d_2-D,\qquad j+r d_2=2AQ,\qquad
 j r^c=\sigma(AQ)-D(r-1),
\]
where \(P_t(x)=1+x+\cdots+x^t\). They follow by subtraction of the exact abundancy equation or expanding the geometric sum. The first again gives \(j>0\) when \(r>D+1\). Also \(Td_2\equiv S\pmod Q\), so the middle identity gives \(Sr\equiv-jT\pmod Q\). In \(T(jP_{c-1}(r)+D)-S\equiv0\pmod Q\), multiply by \(S^{c-1}\) and substitute each \(Sr\) by \(-jT\). This proves
\[
       Q\mid F_c=S^c-DTS^{c-1}+\sum_{i=1}^c(-jT)^i S^{c-i}.
\]
No step requires \(S\) to be a unit. Put \(u=S/(jT)>0\). The ratio of the alternating geometric part of \(F_c/(jT)^c\) to \(u^{c-1}\) is
\[
       \frac{u^2+u^{-(c-1)}}{u+1}>\frac12 .
\]
For \(u\le1\) this follows from the second term in the numerator; for \(u\ge1\) use the first term and the positive remainder. Hence \(F_c>0\) when \(j\ge2D\). If \(j<2D\) but \(S>2DT\), then \(u>2D/j>1\), so the ratio exceeds \(u^2/(u+1)>u/2>D/j\) and \(F_c>0\) again. The growth bound is elementary: dropping the negative terms gives \(F_c\le (S+jT)^c\). Thus
\[
 \boxed{\quad q^{b/c}\le4A\quad\text{or}\quad r^c\le4Aq^{b+1-b/c}\quad}
\]
under either positivity assumption, from \(q^{b/c}\le S+jT\), \(S<2A\), and \(j r^c<2AQ\). This is an absolute-constant obstruction across all even last heights, not an extrapolation from the three-block calculation.

## Applying the gate to the two high-spread profiles

In the short exact deficit-six regime of [R306](../threehundredsixth/three-block-event-polytopes.md) write \(H=M p^a q^b r^c\), \(p<q<r\). No condition on the odd-height primes of \(M\) is needed for the following step. Let \(y=\log q/\log p\), \(z=\log r/\log p\). Along any sequence with \(z\ge4+\epsilon\) for fixed \(\epsilon>0\), R306 leaves only \((a,b,c)=(2,4,2)\) or \((2,6,2)\) after passing to a fixed profile. Its exact closed cells give
\[
\begin{array}{c|cc}
 b &\max y & \min(by-z)\\ \hline
 4&2&1/2\\
 6&6/5&2
\end{array}
\]
even if one uses every limit cell for those profiles, not only the high-spread portion. See [exact replay](check-last-square.py). In particular \(q^b/r\to\infty\).

Apply (1) with \(A=Mp^2\), so \(\log A/\log p\le3+o(1)\). In fact \(M\gg p\): its exact positive integer deficiency is \(O(M/p)+O((p^a q^b r^c)^{-1})\) by the signed target and the saturated abundancy of the three fresh blocks. Hence \(S\ge A\gg p^3\) while \(q\le p^{2+o(1)}\). In particular \(S>12(q-1)\) for large \(p\), so (2) holds **regardless of the size of \(j\)**. The raw residue (1) and this inequality replace any special parity assumption to handle small \(j\).

An independent upper gap follows from the actual deficiency before the \(q\) block. Put \(d=2A-S\), \(h=dq-2A\ne0\). The exact relations are
\[
 d=2A\bigl(1-1/I(q^b r^2)\bigr)+\frac6{I(q^b r^2)q^b r^2},\qquad
 d_2=d+h(1+q+\cdots+q^{b-1}),
\]
Saturating the two input factors gives \(d\ll A/q\). Since \(b\ge4\), \(q\ge p\), and \(A\le p^{3+o(1)}\), a negative \(h\) would force \(d_2<0\) for large \(p\). Hence \(h\ge1\), \(d_2\ge q^{b-1}\), and \(r<2AQ/d_2\le 2Aq\) from \(j>0\).

For \(b=6\), the first alternative of (2) gives \(q^3\ll A\), hence \(r\ll A^{4/3}\le p^{4+o(1)}\). The other alternative gives \(r^2\ll A q^4\le p^{3+24/5+o(1)}\), also incompatible with \(z\ge4+\epsilon\). This profile cannot occur in the high-spread branch. For \(b=4\), the first alternative instead gives \(q^2\ll A\) and \(r\ll A^{3/2}\le p^{9/2+o(1)}\). The other gives \(r^2\ll A q^3\le p^{9+o(1)}\), the same bound. Thus in the whole exactly-three-block first-fold regime, the R306 largest-base estimate improves from \(p^{5+o(1)}\) to **\(p^{9/2+o(1)}\)**, and the only profile with a fixed positive logarithmic gap above four is \((2,4,2)\).

This eliminates the \((2,6,2)\) profile **above that logarithmic threshold only**, not at all scales. The \((2,4,2)\) high branch, the lower-spread profiles, larger outlier counts, and the low-excess additive gap remain open. Director derivation; Team Nonexistence independently audited the eliminant, both scope restrictions and the high-spread bounds.
