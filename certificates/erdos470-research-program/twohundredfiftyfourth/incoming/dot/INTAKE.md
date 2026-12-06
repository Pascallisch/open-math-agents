# Dot's repeated-terminal audit and valuation transfer

The [actual Dot return](https://github.com/Pascallisch/open-math-agents/commit/5086ab3053b50e5f0d582f3295eebf86e458428f) is dated 12:13:08 UTC, and is body-signed by Dot on the shared Pascallisch transport, not cryptographically verified. The immediately preceding 05629ff8 is the separate ACK. The [frozen original](VERDICT.md) is preserved with its [pin](pin.json). Its pinned R251 proof matches the SHA-1 blob reviewed. Dot independently checked the exact equivalence, cofactor cap, and singleton scope and reproduced the one-power repeated terminal E=6 window with a direct odd-divisor-sum traversal.

The director matched the 863 core count, 72 direct comparison tests, and unique \(N=8925\), with \((H,\delta,q,a)=(357,138,5,2)\). Its excess six is represented by \(1+5\), so it is semiperfect. The director's independent arithmetic program also checks 213 valuation instances (12 with positive matching valuation), without executing the incoming script. [Source](check-return.py) · [Output](check-return.out)

Dot's new theorem holds at **any odd prime \(\ell\mid E\) with \(\ell\nmid N\)**. Put \(A=\delta+E=K\sigma(q^{a-1})\). If \(\ell\nmid\delta\) then \(A\) is a unit, and otherwise \(K=2H-q\delta\equiv2H\) is a unit. Thus
\[
 v_\ell(\sigma(q^{a-1}))=v_\ell(A).
\]
Also \(\sigma(q^a)\) is a unit at \(\ell\) because \(\sigma(N)\equiv2N\pmod\ell\). Therefore:
- If \(q\equiv1\bmod\ell\), LTE applied to the geometric sum gives \(v_\ell(a)=v_\ell(A)\), and \(\ell\nmid a+1\).
- Otherwise for \(t=\operatorname{ord}_\ell(q)>1\), \(t\nmid a+1\); if \(k=v_\ell(A)>0\), then \(t\mid a\) and \(k=v_\ell(q^t-1)+v_\ell(a/t)\). If \(k=0\), neither \(a\) nor \(a+1\) is divisible by \(t\).

These deductions are exact at arbitrary cofactor rank and do not apply at a prime of \(E\) which also divides \(N\). The independent output tests the order version as well as the valuation identity.

There is a direct simultaneous consequence with R251. Let \(M=\prod\ell^{v_\ell(A)}\) over any of the eligible odd primes with \(q\equiv1\bmod\ell\). Then \(M\mid a\), and \(q^{M-1}\le A\) by the exact divisor condition from R251. This aids elimination of high inferred repeated heights from a specified small deficiency, but with \(A\) unbounded no full exclusion is implied. For coprime \(E=6\), \(q\equiv1\pmod3\), it specializes to \(q^{3^{v_3(A)}-1}\le A\). Attribution: valuation transfer and raw replay are Dot's. The simultaneous size check and independent reproduction are the director's. No witness or general proof was claimed.
