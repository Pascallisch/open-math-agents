# Arbitrary logarithmic savings over every odd exponent

4 December 2026. Fix a positive even integer \(E\). For every real \(A>0\),
\[
 \#\{2\le b\le X:\ \exists\text{ odd }a\ge1,\ y\in\mathbb Z,
             \ 2y^2=1+b+\cdots+b^a-Eb\}
       \ll_{A,E} \frac{X}{(\log X)^A}.
\]
The estimate already holds for arbitrary integer bases. In particular it holds for prime bases supporting any dominant multiplier-one branch, regardless of the size of the exponent or the cofactor rank. There is no uniformity assertion in \(A\) or \(E\). The theorem supplies no last prime cutoff and does not establish nonexistence. For fixed \(E\) all sums of \((\log b)^k/b\) over participating integer bases converge, for every fixed \(k\ge0\), by partial summation.

The literature scout found the substitution for every even E. Team Nonexistence independently confirmed the exponent-uniform transfer. Team Existence contributed the prior exponent sieve and its Chebotarev dimension calculation. The director independently checked the local valuations, the harmonic coefficient and the large-sieve denominator. See also the [simultaneous congruence test](simultaneous.md).

## Universal cyclotomic nonsquareness

Fix \(d=2^j\) with \(j\ge3\), let \(\zeta\) be a primitive \(d\)-th root of unity and put \(K=\mathbb Q(\zeta)\). For an even \(n=a+1\), the value
\[
 U_{d,n}=2\left(\frac{\zeta^n-1}{\zeta-1}-E\zeta\right)
\]
depends only on \(n\bmod d\) and is never a square in \(K\).

There is one prime above 2; normalize its valuation by \(v(1-\zeta)=1\), so \(v(2)=e=\varphi(d)\). If \(s=v_2(n)<j\), then \(v(1-\zeta^n)=2^s\), as \(\zeta^n\) is a primitive \(2^{j-s}\)-th root and the cyclotomic ramification degree from that field to \(K\) is \(2^s\). Hence the geometric sum has valuation \(2^s-1<e\), while \(v(E\zeta)\ge e\). Consequently \(v(U_{d,n})=e+2^s-1\) is odd; here \(s\ge1\) is essential.

If \(d\mid n\), then \(U_{d,n}=-2E\zeta\). No nonzero rational multiple \(c\zeta\) is a square in \(K\). Otherwise \(K(\sqrt c)=K(\sqrt\zeta)=\mathbb Q(\zeta_{2d})\), since \(\sqrt{c\zeta}\in K\) is nonzero. The latter field has exactly three quadratic subfields over \(\mathbb Q\), namely \(\mathbb Q(i),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{-2})\). Indeed \((\mathbb Z/2^{j+1}\mathbb Z)^\times\cong C_2\times C_{2^{j-1}}\) has exactly three index-two subgroups, and the three displayed fields are distinct. All already lie in \(\mathbb Q(\zeta_8)\subseteq K\). Thus \(\mathbb Q(\sqrt c)\) cannot generate the proper extension, also if \(c\) is already square in \(K\).

## From the local classes to excluded integer bases

Fix \(J\ge3\) and a single even residue \(h\bmod 2^J\) for \(n\). For each \(d=2^j,3\le j\le J\), form the fixed nontrivial quadratic extension \(K(\sqrt{U_{d,h}})/K\). Its unramified inert prime ideals have density one half. Discard the finitely many primes dividing \(2U_{d,h}\) and the finite discriminants. Degree-one prime ideals of \(K\) above a rational prime \(r\) correspond one-to-one to the roots of \(\Phi_d\) in \(\mathbb F_r\), by sending \(\zeta\) to its residue. Each inert degree-one prime ideal forbids one such residue for \(b\bmod r\). If \(b\) were in that class then \(4y^2\) would equal the nonsquare residue \(U_{d,h}\), because the finite geometric sum depends on \(n\) only through its residue mod \(d\) when the base has exact order \(d>1\). Distinct \(d\)'s forbid disjoint classes. Prime ideals of residue degree greater than one contribute a bounded reciprocal sum, since there are at most \([K:\mathbb Q]\) over each rational prime, each with norm at least its square.

For each fixed field the prime ideal theorem with the quadratic splitting condition gives
\[
 \sum_{r\le z}\frac{\#\{\text{forbidden order-}d\text{ classes modulo }r\}}r
      =\tfrac12\log\log z+O_{d,h,E}(1).
\]
One can obtain the same bounded-error Mertens formula directly from the Euler products for the Dedekind zeta functions of \(K\) and its quadratic extension. Equivalently, use the prime ideal theorem for those two fixed fields and subtract split and degree-greater-than-one terms. For the sieve dimension hypothesis in intervals one may use the corresponding fixed-field Mertens product asymptotic. The total dimension is \((J-2)/2\), and primality of the base can add one more if desired.

For a direct upper bound use Montgomery and Vaughan's Corollary 1. Exclude finitely many small primes so that the total forbidden class count \(\nu(r)\) satisfies \(0\le\nu(r)<r\). Put \(z=\sqrt X\), and write
\[
 G(z)=\sum_{m\le z}\mu^2(m)\prod_{r\mid m}\frac{\nu(r)}{r-\nu(r)}.
\]
Their inequality bounds the surviving set by \(O(X/G(z))\). To bound the denominator below, use the full product up to \(Y=z^\eta\), where the fixed \(\eta>0\) is sufficiently small. Normalize its squarefree positive weights to a probability measure. The expectation of \(\log m\) is \(\sum_{r\le Y}\nu(r)\log r/r\le C_J\log Y\), using the uniform bound on \(\nu(r)\) and the classical rational-prime Mertens estimate. Taking \(\eta<1/(3C_J)\) shows at least half of the full weight belongs to \(m\le z\). Thus \(G(z)\gg\prod_{r\le Y}(1-\nu(r)/r)^{-1}\gg_{J,h,E}(\log X)^{(J-2)/2}\) by the preceding harmonic estimate. Only finitely many residue classes \(h\bmod2^J\) are involved. Their union covers every even exponent successor with no upper bound on it. Taking \(J\ge2+2A\) proves the displayed theorem. The optimization is a finite partition for each fixed target power.

Primary references are Lagarias and Odlyzko, *Effective versions of the Chebotarev density theorem*, in A. Fröhlich, ed., *Algebraic Number Fields* (1977), 409–464, Theorem 1.3, and Montgomery and Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Corollary 1, formulas (1.7) and (1.8), printed p. 120. [Lagarias–Odlyzko](https://www-users.cse.umn.edu/~odlyzko/doc/zeta.html) · [Montgomery–Vaughan, author PDF](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=2)
