# Rank-free prime-power block floors by excess class

Let \(N\) be odd, \(E=\sigma(N)-2N>0\), \(Q=p^a\parallel N\) a full prime power, and \(M=N/Q\). Set
\[
 F=\sigma(Q),\qquad C=p\sigma(M)-2(p-1)M.
\]
The exact terminal inverse gives
\[
 QC=\sigma(M)+(p-1)E,\qquad FC=2M+pE.
\]
Indeed \((p-1)F=pQ-1\), and multiplying the first identity by \(p\) and then subtracting \(C\) gives the second. In particular \(C>0\); this positivity uses \(E>0\). One cannot extend it to negative excess without another hypothesis. The identities give the exact size relation \(N=Q(FC-pE)/2\).

## Basic dyadic floors

For odd \(N\), \(\sigma(N)\) is odd exactly when \(N\) is square. The same fact gives \(C\) odd exactly when \(M\) is square. If \(E\) is odd then all full prime exponents are even and \(C\) is odd. If \(4\mid E\), then \(2M+pE\) has 2-valuation one. For even \(a\) this gives \(C\equiv2\pmod4\), while for odd \(a\) it gives \(v_2(F)=1\) and odd \(C\).

Now suppose \(E=2m\) with \(m\) positive and odd. If \(a\) is even then \(F\) is odd but \(2(M+pm)\) is divisible by 4. Thus \(C=4c\) for \(c\ge1\), and
\[
       N=Q(2Fc-pm)\ge Q(2F-pm).
\]
These statements apply separately and simultaneously to every such prime block, with no restriction on the rest of the prime factors.

## The excess \(6\pmod 8\) refinement

Assume also \(m\equiv3\pmod4\). For any height, if \(C\equiv2\pmod4\), then \(\sigma(M)=QC-2m(p-1)\equiv2\pmod4\). An odd integer with divisor sum of 2-valuation one has exactly one odd-exponent prime, with both base and exponent 1 modulo 4. Thus \(M\equiv1\pmod4\). If \(a\) were even, the basic floor would already exclude this \(C\). If \(p\equiv3\pmod4\) and \(a\) is odd, we would have \(N\equiv3\pmod4\), hence \(v_2(\sigma(N))=2\), requiring \(v_2(F)=1\), impossible for this base and odd height. It remains that \(p\equiv1\pmod4\) and \(a\) is odd, which gives \(N\equiv1\pmod4\) and \(v_2(\sigma(N))\ge3\). Therefore \(v_2(F)\ge2\) and \(a\equiv3\pmod4\). So \(C\equiv2\pmod4\) is possible only in this latter input class.

If instead \(C\) is odd, then \(M\) is square, \(a\) is odd, and \(v_2(F)=v_2(2(N+m))\). If \(p\equiv3\pmod4\) this valuation is 2, which forces \(p\equiv3\pmod8\) and \(a\equiv1\pmod4\). If \(p\equiv1\pmod4\), the valuation is at least 3, which forces \(a\equiv7\pmod8\). In particular, a full block whose divisor sum has valuation one always has \(4\mid C\) at this excess class.

For the even-height case write again \(C=4c\). From
\[
   M=2Fc-pm,\qquad
   \sigma(M)=4\big(Qc-m(p-1)/2\big),
\]
the valuation of \(\sigma(M)\) is exactly two when \(c\equiv(p+1)/2\pmod2\). In that case \(M\equiv3\pmod4\). A valuation-two divisor sum with this residue has a unique odd-exponent base: two such bases supplying one factor of 2 each would both be 1 modulo 4. The unique base must be 3 modulo 8 and its height 1 modulo 4 by the local valuation formula at odd exponent. Consequently \(M\equiv3\pmod8\), giving the necessary refinement
\[
               Fc\equiv (pm+3)/2\pmod4.
\]

## Explicit consequences at excess six

At \(m=3\), even \(a\) and \(p\equiv1\pmod4\), \(F\equiv a+1\pmod4\). The last identity excludes \(c=1\) in either class
\[
 (p\bmod8,a\bmod4)=(1,0)\quad\text{or}\quad(5,2).
\]
In both classes the lower bound improves to \(N\ge Q(4F-3p)\). An odd weird number of excess six cannot contain 5, since a subset containing 1 and 5 would sum to the excess. Under this additional condition, \(c=2\) is also excluded in the two narrower classes
\[
 (p\bmod40,a\bmod20)=(1,16)\quad\text{or}\quad(21,6).
\]
In either class \(p\equiv1\pmod5\) and \(a\equiv1\pmod5\), so \(F\equiv2\pmod5\) and \(M=4F-3p\) would be divisible by 5. This improves the corresponding bound to \(N\ge Q(6F-3p)\), without any size or rank hypothesis.

For the bounded residual search, an even-height full block at \(E=6\) has \(Q\ge p^2\ge3p\), so \(M\ge2F-3p>Q\). Thus \(Q^2<N\). In particular no base \(p\ge10^6\) can occur at a positive even height when \(N\le10^{24}\). An odd height at least three at such a base is also impossible, since \(C\ge1\) gives \(M\ge F/2-3p>Q/4\), while \(Q\ge10^{18}\). Therefore every input base at least a million in this window is a singleton. Once all other blocks form a strictly deficient core \(A\), with \(S=\sigma(A)\) and \(D=2A-S\), its terminal inversion needs only \(p+1=2(A-3)/D\). This identifies the only remaining terminal shape and does not by itself close the low-3 search.

## A complete prime power cannot dominate in the bounded weird family

Call a complete block \(Q=p^a\) dominant if \(Q>M=N/Q\). At exact excess six and even \(a\ge2\), the preceding size bound already rules this out. At odd \(a\ge3\), if \(C\ge2\), then \(M\ge F-3p>Q\) because \(F-Q\ge1+p+p^2>3p\). Thus a dominant repeated block forces \(C=1\). Equivalently it has
\[
      M=(F-6p)/2,qquad
      \sigma(M)=Q-6(p-1),qquad
      2M-\sigma(M)=\sigma(p^{a-1})-6.
\]
The cofactor is a square. Since \(2M\equiv1\pmod p\), the symbol \((2/p)\) must be positive. This removes the possible odd-height 3-mod-8 prime from the odd-\(C\) table, and forces \(p\equiv1\pmod8\). As \(N\equiv1\pmod8\), \(v_2(\sigma(N))=3\); all of this valuation sits in \(F\), so \(a\equiv7\pmod{16}\).

This already has a small standalone literal certificate. With \(N\le10^{24}\), the cofactor in the dominant repeated case obeys \(M>Q/3\), since \(Q>18p\). Hence \(p^{2a}<3\cdot10^{24}\). Using \(57^{14}>3\cdot10^{24}\) and \(17^{46}>3\cdot10^{24}\), the only possible pairs are \((17,7)\) and \((41,7)\). Their cofactors are respectively 217,992,369 and 99,811,565,241, strictly between consecutive squares (lower square roots 14,764 and 315,929). This excludes the dominant repeated case through \(10^{24}\) even without assuming weirdness.

For a dominant singleton \(p>M\), the cofactor must be deficient. In the identity \(\sigma(M)(p+1)=2pM+6\), if \(\sigma(M)\ge2M\), then the target equation would force \(2M\le6\), and the odd possibilities \(M=1,3\) are both deficient. Put \(D=2M-\sigma(M)>0\). Then \(D(p+1)=2(M-3)<2(p+1)\), whence \(D=1\) and \(p=2M-7\). Thus \(\sigma(M)=2M-1\) and \(M\) is square. This is the known odd almost-perfect cofactor condition, not a new existence claim.

In both dominant cases the only odd-exponent base of \(N\) is \(p\), and its remaining square cofactor is exactly \(M\). For an odd weird number the [R326 result](../threehundredtwentysixth/three-power-completion.md) therefore gives \(M>10^{16}\). As \(Q>M\), this proves that no odd weird number of excess six at \(N\le10^{32}\) has a dominant complete prime-power block, regardless of rank. In the repeated case, \(p\ge17\) and \(M<F/2<pQ/(2(p-1))\le17Q/32\) give the stronger floor \(N>(32/17)10^{32}\). Numbers in which no individual block dominates are not excluded by this argument.

## Evidence, credit and scope

The director generalized the normalized 3-height proof to all odd prime blocks, derived the valuation refinements and produced literal divisor-sieve controls. Team Nonexistence independently audited the even-height refinements and the dominant repeated case with exact endpoint arithmetic, and corrected the explicit positivity hypothesis for the signed setting. The literal sieve supplies 6,252 complete-block tests on 1,419 abundant odd integers. The work remains a set of structural necessary conditions, not a general nonexistence proof.
