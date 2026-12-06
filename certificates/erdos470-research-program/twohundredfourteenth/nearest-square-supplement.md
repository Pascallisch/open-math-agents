# Nearest-square recovery uses fewer exponent data

This is the independently checked follow-up to the [all-width inverse](all-width-core-inversion.md), under its fixed-rank and fixed-deficiency hypotheses with \(D\) odd. Since \(C\) is odd and \(\sigma(C)=2C-D\) is odd, \(C\) is square. One may exploit the growing separation of allowable cores rather than the unit separation of all integers.

For quadratic truncation (only the singleton-versus-repeated mask), the same derivative and domain apply. The residual at the true \(C\) is bounded by \(K/C\) in the scaled equation. On a neighborhood within \([C/2,2C]\) in the certified domain the root distance is at most
\[
 r_{\rm quad} = \frac{8K(2TC+M)^2}{T M^2 C}
 \le \frac{64KT C}{M^2}+\frac{16K}{TC}.
\]
Indeed the derivative varies by more than the residual across this distance on each side. Since \(M\ge DW/2\) and \((W+1)^2>C/(2DR)\), for all sufficiently large true cores \(M^2>DC/(32R)\). Therefore \(r_{\rm quad}\) is bounded in terms of \(R,D\) at every width. The neighborhood lies in the certified domain eventually because all \(p_i>C\). For sufficiently large square \(C\), the error is less than the distance \(\sqrt C-1/2\) to the closer adjacent-square midpoint. Thus one may recover \(C\) as the unique closest square with no \(e=2\) versus \(e\ge3\) distinction.

For linear truncation (no individual mask, only \(n_1\) in \(F\)), the scaled residual is bounded by \(K\). The same derivative argument gives
\[
 r_{\rm lin}\le 64KT C^2/M^2+16K/T.
\]
The quadratic coefficient for this truncation differs by a constant after scaling, so its derivative is unchanged and the zero-parameter limit of the linear truncation is no greater than \(-F<0\). With \(W\ge L_0 C^{3/4}\) and \(L_0^2\ge512KT/D^2\), the first term of the radius is at most \(\sqrt C/2\). For large square \(C\), the whole radius is less than \(\sqrt C-1/2\) and its neighborhood again lies in the certified half-line. One can thus recover the core by nearest square even without the per-prime masks in that very wide regime. Midpoint tests between adjacent squares are rational comparisons.

Team Nonexistence independently checked these width, derivative, error and square-spacing conclusions. This is staged for the next combined proof update. It is a candidate inverse, not an existence claim.
