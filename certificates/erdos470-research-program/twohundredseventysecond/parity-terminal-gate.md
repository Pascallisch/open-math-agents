# A stronger parity gate for normalized terminal-product equations

Let \(R=\prod_{i=1}^r p_i^{e_i}\) have distinct odd prime bases, let \(t,a\) be odd integers and \(s>0\) an integer, and suppose the exact equation is
\[
tR-a=s\sigma(R).
\]
Put \(K=\sum_i v_2(e_i+1)\). For this theorem only the displayed equation matters, not that a search used the gate. It applies to either signed excess if that normalization is integral.

An even exponent has odd divisor sum. For odd \(e\), factor the geometric sum at powers of two, or use the standard two-adic lifting identity, to obtain
\[
v_2(\sigma(p^e))=v_2(e+1)+v_2(p+1)-1.
\]
So \(v_2(\sigma(R))\ge K\). This gives the coarser necessary congruence \(tR\equiv a\pmod{s2^K}\). If all exponents are even then \(\sigma(R)\) is odd and \(R\equiv1\pmod8\), so the simultaneous tests are \(tR\equiv a+s\pmod{2s}\) and \(R\equiv1\pmod8\).

If \(v_2(s)+K\ge2\), reduction modulo 4 forces \(R\equiv a t^{-1}\pmod4\). Each prime \(3\bmod4\) at odd exponent contributes a minus sign to this product and adds at least one beyond its base contribution to \(K\). Consequently:

- If \(a t^{-1}\equiv3\pmod4\), at least one such prime exists, and \(tR\equiv a\pmod{s2^{K+1}}\).
- If \(a t^{-1}\equiv1\pmod4\), there are either none, giving exact valuation \(K\), or at least two, giving valuation at least \(K+2\). The only surviving branches are \(tR\equiv a+s2^K\pmod{s2^{K+1}}\) or \(tR\equiv a\pmod{s2^{K+2}}\).

Each displayed congruence can be solved before factoring any product. If \(t\) is not invertible at the indicated modulus, the linear congruence must be solved using its gcd with the modulus. In the audited deficiency-six equation \(a=1\), no nontrivial gcd is admissible, because every displayed residue on the right is 1 modulo each common prime. For \(t\) invertible and a non-all-even tail, the first refinement removes one half of the base progression and the second removes one quarter, in the sense of residue classes modulo \(s2^{K+2}\). For the specific deficiency-six prefix \(T\) divisible by \(105\) with its three prime exponents equal to one, \(t=T/3\), \(s=\sigma(T)/6\) are integers, \(t\) is odd and \(32\mid s\). Thus the modulo 4 hypothesis is automatic. When the rest of the tail is square, the separate modulo 8 test can also reject the whole prefix.

Thing 2 supplied the coarser rank-thirteen terminal gate and the all-even parity condition for \(\sigma(R)\). The director supplied this additional modulo-4/8 refinement, independently checked by [Team Nonexistence](parity-terminal-gate-audit.md). It is a necessary test, not a search, exclusion or proof of a target equation by itself. The refinement was not used in the transported traversal. [Exact finite controls](check-parity-gate.py).
