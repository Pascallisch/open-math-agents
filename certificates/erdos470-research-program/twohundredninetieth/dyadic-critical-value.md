# Eliminate two variables in the singular dyadic excess-two equation

Consider Section II of the [reciprocal-coordinate reduction](../twohundredeightyninth/singular-dyadic-excess-two.md): there is a sole odd height \(a\equiv3\bmod8\), its base has positive sign modulo 4, and the even-height signs are specified. Suppose \(C\equiv1\bmod8\) and at least one even height is \(2\bmod4\). Use \(Q\), \(C\), \(J=\{i:e_i\equiv2\bmod4\}\) from that reduction. The local equation is \(F=0\) with \(F(\mathbf w)=Q(2\mathbf w)/8\). Choose any \(j\in J\) and use coordinates
\[
 x=w_a,\qquad y=\sum_{i\in J}w_i,\qquad
 \mathbf z=(w_i)_{i\ne a,j}.
\]
This is an invertible linear change over the integers. As a polynomial modulo 2 in these coordinates,
\[
 F\equiv d+x^2+xy+y^2,\qquad d=(1-C)/8.
\]

## Exact two-variable image

For each fixed \(\mathbf z\in\mathbb Z_2^{n-2}\), there is a unique pair \(x_0,y_0\in\mathbb Z_2\) where both partial derivatives in the active variables vanish. Its residue is \((0,0)\), because the two derivatives reduce to \(y,x\). Their Jacobian at that residue is the Hessian \(\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)\) modulo 2. This proves uniqueness and existence by multivariable Hensel lifting, independently at every choice of the remaining coordinates.

Write \(D(\mathbf z)=F(x_0,y_0,\mathbf z)\). Then the exact image in the active variables is
\[
 D(\mathbf z)+\bigl(\{0\}\cup\{u\,2^{2m}:m\ge0,\ u\in\mathbb Z_2^\times\}\bigr).
\]
In particular a root exists for those fixed remaining coordinates exactly when \(D(\mathbf z)=0\) or \(v_2(D(\mathbf z))\) is even.

To prove the image description, translate by \((x_0,y_0)\) and subtract \(D\). The resulting series is a polynomial with no constant or linear terms. Modulo 2 its quadratic part is \(u^2+uv+v^2\), which is anisotropic, and every higher-degree coefficient is even. Thus at any nonzero pair the difference has valuation exactly \(2m\), where \(m\) is the minimum of the two coordinate valuations. Conversely fix any desired difference \(2^{2m}\eta\) with \(\eta\) odd. Set \(u=2^m,\ v=2^m w\) and divide by \(2^{2m}\). The resulting polynomial modulo 2 is \(1+w+w^2\). It takes value \(1\) at both residues and its derivative is odd, so every odd target \(\eta\) is reached by Hensel. The zero difference is attained at the critical point itself.

If all remaining coordinates are fixed to zero, the critical point is exactly zero: the original polynomial has only even total degrees and this persists under the linear coordinate change. Hence \(D(0)=d\). This proves a local root whenever \(C=1\) or \(v_2(C-1)\) is odd, by allowing just the two active coordinates to move. It is also necessary on this two-coordinate slice, not with unrestricted remaining coordinates.

## Genuine arbitrary-rank exclusion from the critical value modulo four

Write \(n_i=e_i/2\) for the even heights, and view the even coordinates \(w_i\) as satisfying \(y=\sum_{i\in J}w_i=0\) in the evaluation at \(x=y=0\). Then
\[
 D(\mathbf z)\equiv d-\sum_i n_i(n_i+1)w_i^2\pmod4. \tag{1}
\]
First \(D\equiv F(0,0,\mathbf z)\pmod4\) because \(x_0,y_0\) are even and both linear coefficients about \((0,0,\mathbf z)\) are even. With the odd coordinate zero, \(Q\) is coefficientwise even in every even variable modulo 2. Indeed the input powers reduce to \((1+z_i^2)^{n_i}\), which have only even degrees, and both even-block output polynomials reduce to the same expression. The normalized odd output at zero is an odd constant. Consequently, after substitution \(z_i=2w_i\) and division by 8, all terms of degree at least four vanish modulo 4.

It remains to compute the quadratic terms. The diagonal contribution to \(F\) is \(-n_i\bmod4\) for either sign. For a positive-sign block it is \((\binom{e_i}{2}-C\binom{e_i}{2}/3)/2\equiv\binom{e_i}{2}/3\equiv-n_i\), because \(C\equiv1\bmod8\) and \(2n_i(n_i+1)\equiv0\bmod4\). For a negative-sign block the corresponding coefficient is \((\binom{e_i}{2}-C\binom{e_i+1}{2})/2\equiv-n_i\). The cross coefficients are \(e_i e_j/2=2n_in_j\). Finally \(\sum_i n_iw_i\) is even since \(\sum_{i\in J}w_i=0\). Its square vanishes modulo 4, yielding (1).

If **\(C\equiv17\bmod32\), no even height is \(4\bmod8\), and the active even heights are all \(2\bmod8\) or all \(6\bmod8\)**, then the sum in (1) vanishes modulo 4 for every \(\mathbf z\). In fact \(n_i(n_i+1)\) is 2 modulo 4 only when \(n_i\equiv1,2\bmod4\). The \(2\bmod4\) indices are absent under the hypothesis, and the selected odd indices are either all of \(J\) or none of it. In the former case \(\sum_{i\in J}w_i^2\equiv\sum_{i\in J}w_i=0\bmod2\). Thus every critical value is \(2\bmod4\), so no 2-adic solution exists, **with no bound on rank and no restrictions on the remaining higher base digits**. For example, \(a=3\) and two positive-sign even heights \(2,26\) give \(C=81\equiv17\bmod32\). One can add arbitrarily many even blocks of height a multiple of 32 with either sign, retaining the obstruction.

Conversely, at the precision of (1), some remaining coordinate choice changes \(D\bmod4\) by 2 whenever there is an even height \(4\bmod8\), or when both active classes \(2,6\bmod8\) occur. The first assertion follows by varying that inactive coordinate, the second by choosing \(1,-1\) in the two distinct active classes to preserve the zero sum. This only removes this specific modulus-four obstruction. It need not produce a root because the new critical valuation might be odd at a higher level.

The reduction is exact for each fixed remaining vector; deciding the range of the critical-value function at deeper precision is the remaining local problem. None of the local existence statements provide a global prime tuple or an odd weird number.
