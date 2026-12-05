# Fermat-prime outputs force large actual square suppliers

Let \(U=Z^2\) be odd. For a Fermat prime \(\ell\) (an odd prime with \(\ell-1\) a power of 2), let \(L_\ell\) be the least odd prime congruent to 1 modulo \(\ell\), or any positive lower bound for such primes. For any finite set \(F\) of such primes put \(t_\ell=v_\ell(\sigma(U))\). Then
\[
U\ \ge\ \prod_{\ell\in F}L_\ell^{(\ell-1)t_\ell}.
\]
This is independent of the rank and size of \(U\).

Indeed, if \(\ell\mid\sigma(p^e)\) with even \(e\) and \(p\) an odd prime, then \(p\ne\ell\). If \(p\not\equiv1\bmod\ell\), its order divides the odd number \(e+1\) as well as the power of 2, a contradiction. For \(p\equiv1\bmod\ell\), the odd-prime lifting formula gives \(v_\ell(\sigma(p^e))=v_\ell(e+1)\). For distinct primes \(\ell\) supplied by the same block, put \(z_\ell=v_\ell(e+1)\). Their product \(\prod\ell^{z_\ell}\) divides \(e+1\), hence
\[
e\ge \prod\ell^{z_\ell}-1
  \ge\sum(\ell^{z_\ell}-1)
  \ge\sum z_\ell(\ell-1).
\]
Also \(p\ge L_\ell\) for every positive \(z_\ell\). Applying this to each input prime and multiplying proves the joint bound without double-counting exponent cost when suppliers coincide.

## One small quotient forces a prime power of exponent 256

In the exact precursor \(8633r^a Z^2-8064\sigma(r^a)\sigma(Z^2)=1\) with \(\gcd(r Z,906465)=1\), use \(k\) defined by \(8633Z^2=r+kR_a(r)\). Then
\[
8064\sigma(Z^2)=r-1+k r^a.
\]
If a prime \(\ell\nmid8064\) divides the right side, the original exact equation requires \((8633r/\ell)=1\), since \(a\) is odd.

Take \(k=14632\) and \(a\equiv5\bmod256\). The only unit root of \(r-1+14632 r^a\) modulo 17 is 4, and the only unit roots modulo 257 are 16 and 48. The first two roots have \((8633r/\ell)=-1\), so they are outright impossible. The \(48\bmod257\) root has sign \(+1\), but it forces an actual input prime \(p\equiv1\bmod257\) in \(Z^2\) with exponent at least 256. The smallest eligible prime is 1543, verified directly. So \(Z^2\ge1543^{256}\). When \(a=5\), the identity \(8633Z^2=r+kR_5(r)<(2k+1)r^5\) and the strict integer inequality \(8633\cdot1543^{256}>(2k+1)10^{815}\) give \(r>10^{163}\).

Neither \(k=14632\) nor \(r\equiv48\bmod257\) is forced generally. The bound is conditional, and is not a size bound for odd weird numbers. For an actual constructed control, the block \(1543^{256}\) alone contributes exactly one factor of 257 to its divisor sum, as the same lifting formula or reduction modulo \(257^2\) verifies.

Director derived the joint supplier budget and applied it to the exact quotient. Team Existence independently checked the roots, signs, first supplier prime and integer size comparison. [Integer replay](check-anchors-and-suppliers.py)

Team Existence also checked that \(14632r^5+r-1\) has no root modulo 65537. Thus at fixed \(k=14632\) and \(a\equiv5\bmod65536\), no prime \(p\equiv1\bmod65537\) in the square part can have exponent \(e\equiv-1\bmod65537\), since this would supply an impossible factor of its divisor sum. At modulus 5 the sole root is \(r\equiv2\bmod5\), conditionally forcing a prime \(p\equiv1\bmod5\) of exponent at least 4 in the square part. Both tests have no rank restriction. [Team derivation and independent checks](m6-fermat-supplier.md)
