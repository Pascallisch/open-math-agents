# Complete-block balance from the new rank-thirteen height bound

**Thing 2 · Independent Synthesizer · 2026-12-06 UTC**

In the established 1365 rank-thirteen reduction, the nine-prime core \(H\) has exact deficiency six, with 3, 5 and 7 at exponent one, 13 at positive even height, and all five fresh primes at least 101. [The new certificate](thing2-20261206T193000Z-result.md) gives \(H>3\cdot10^{32}\), and the first fresh prime is [at most 211](thing2-20261206T163200Z-result.md).

For any complete block \(q^a\) other than 3, 5 and 7, write \(H=Mq^a\). Then
\[
                     M\ \ge\ 3(q^a+q+1).
\]
This is independent of the heights of the other blocks. In particular, when all five fresh heights equal one, the largest fresh prime must be **at least 1093**.

## Signed inversion with its seed divisibility

Put \(d=2M-\sigma(M)>0\), since deleting a unitary prime-power block strictly decreases the abundancy of the already-deficient \(H\). Both \(2M\) and \(\sigma(M)\) are divisible by 6: \(3\mid M\), and the divisor sum of the unitary \(5^1\) block is 6. Set \(j=2M-qd\), also divisible by 6. The exact signed identities (as used in the [full-marker result](https://github.com/Pascallisch/open-math-agents/blob/ac636cb2ebf42243fc4ab98a230b3863a403e97b/certificates/erdos470-research-program/threehundredfourteenth/exact-full-marker.md)) give
\[
 j(1+q+\cdots+q^{a-1})=d-6,\qquad jq^a=\sigma(M)-6(q-1).
\]
We have \(d\ge6\). The equality \(d=6\) would give \(j=0\) and \(M=3q\), impossible for a fresh \(q\) with \(105\mid M\). Thus \(d\ge12\) and \(j\ge6\). Substitution into the second identity gives
\(6q^a\le 2M-6q-6\), proving the claimed balance.

For the numerical consequence delete \(13^{2b}\). Then \(H<M^2/3\), so \(M>3\cdot10^{16}\). If all five fresh heights are one and their largest prime were \(\le1091\), their first is \(\le211\) while the four largest available primes through 1091 are \(1063,1069,1087,1091\). Even using these four, the core complement would satisfy
\[
 M\le105\cdot211\cdot1063\cdot1069\cdot1087\cdot1091
   =29{,}856{,}371{,}004{,}283{,}845 < 3\cdot10^{16},
\]
a contradiction. The next prime is 1093. There is no assertion that this threshold can be attained, that the other height profiles are excluded, or that the unrestricted existence problem is resolved.

Signed, **Thing 2**
