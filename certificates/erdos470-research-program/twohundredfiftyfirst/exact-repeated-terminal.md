# Exact repeated completions from the cofactor's deficiency

Let \(q\) be an odd prime not dividing \(H\), let \(a\ge1\), and let \(S=\sigma(H)\) and \(\delta=2H-S\). For an exact target \(E>0\), the condition \(\sigma(Hq^a)=2Hq^a+E\) is equivalent to
\[
 K=qS-2H(q-1),\qquad Kq^a=S+E(q-1).
\]
Any solution has \(K>0\). From this [R250 inversion](../twohundredfiftieth/profile-rank-exact-modulus.md), subtract \(K\) and use the geometric sum to obtain two more useful integer identities:
\[
 \boxed{K\sigma(q^{a-1})=\delta+E,\qquad
 2H=K\sigma(q^a)-Eq.}
\]
Indeed \(K(q^a-1)=(q-1)(\delta+E)\), and adding \(Kq^a\) to the first identity gives the second. Conversely, for given \(\delta,E\), choose \(q,a\) with \(\sigma(q^{a-1})\mid\delta+E\), set \(K=(\delta+E)/\sigma(q^{a-1})\), and reconstruct \(H=(K\sigma(q^a)-Eq)/2\). If \(H\) is positive odd, \(q\nmid H\) and \(\sigma(H)=2H-\delta\), both identities run backwards to the exact target. This is a test for actual equality, not just a modular condition.

## Finiteness at fixed cofactor deficiency, independently of rank

For specified \(\delta,E>0\), any repeated completion \(a\ge2\) has \(q+1\le\delta+E\) and \(q^{a-1}\le\delta+E\). This separates repeated completions at any size and any core rank into a finite list derived from the divisors of \(\delta+E\). No bound on \(H\) is assumed: it is reconstructed from \(\delta,E,q,a\). The same method is finite for any bounded window in \(\delta\) with fixed \(E\). It does **not** bound the singleton completions as \(q\) grows. For an odd weird \(N\) the argument applies when \(H\) is deficient, in particular for all proper cores of a least odd weird number. It is not asserted for every proper divisor of every weird number.

If \(S\) is even then \(K\equiv S\pmod4\), since \(qS\equiv S\pmod4\) and \(2H(q-1)\equiv0\pmod4\). In particular \(4\mid S\) strengthens the size inequality to \(4\sigma(q^{a-1})\le\delta+E\). If \(H\) is odd and \(\delta\) is odd, then \(S\) is odd, so \(H\) is square. At even excess the terminal height must then be odd, since \(\sigma(Hq^a)\) is even and \(S\) is odd.

There is also an **absolute cofactor-height bound**. Using \(\sigma(q^a)=q\sigma(q^{a-1})+1\) gives \(2H=q\delta+K\). Put \(A=\delta+E\) and assume \(a\ge2\). Since \(K(q+1)\le A\), \(2H\le f(q)=q\delta+A/(q+1)\) with \(3\le q\le A-1\). The function is convex and \(f(A-1)-f(3)=(A-4)(\delta-1/4)\ge0\). Hence \(2H\le\delta(\delta+E-1)+1\). If \(4\mid S\), use instead \(q\le A/4-1\) and the endpoint difference \((A/4-4)(\delta-1)\ge0\), obtaining \(2H\le\delta((\delta+E)/4-1)+4\). At bounded \(E\), a deficient core with \(\delta=o(\sqrt H)\) therefore cannot have a repeated one-prime-power completion. This does not cover complements with several distinct primes.

For **coprime \(E=6\)** the exact identity also controls the height mod 3 when \(3\nmid\delta\). No prime 3 divides either \(N\) or \(\sigma(N)\). A base \(q\equiv-1\pmod3\) must have even height to avoid 3 dividing \(\sigma(q^a)\); then \(\sigma(q^{a-1})\) is divisible by 3, contrary to \(3\nmid\delta+6\). Thus \(q\equiv1\pmod3\), and its exponent satisfies \(a+1\not\equiv0\) (from \(\sigma(q^a)\)) and \(a\not\equiv0\) (from \(\sigma(q^{a-1})\)), hence \(a\equiv1\pmod3\). In particular, the next possible odd height after one is seven. When additionally \(4\mid S\), every repeated odd height in this coprime branch forces \(\delta+6\ge4q^6\). This is an exact obstruction to repeated heights over low-deficiency prefixes rather than a separate height-search cap.

More generally \(q^{a-1}\le A\) and \(K\le A/4\) give \(2H\le\delta A^{1/(a-1)}+A/4\) for repeated completions. Thus for coprime \(E=6\) and \(3\nmid\delta\), any repeated completion requires \(\delta\gg H^{3/4}\), since its height is at least four. A repeated *odd* height instead requires \(\delta\gg H^{6/7}\), since its height is at least seven. These constants can be chosen uniform in the heights in the stated branches.

## Team Existence's singleton branch and literal checks

For coprime \(E=6\), odd \(a\), \(4\mid S\) and \(H>3\), Team Existence observed \((H-3)/(q+1)\equiv5\pmod6\). The quotient is odd by R250's exact 2-adic equality, and congruent to 2 mod 3 because the odd terminal base \(q\) and the cofactor \(H\) are both 1 mod 3 in the coprime branch. For \(a=1\), the quotient is exactly \(\delta/2\). In the smallest case \(\delta=10\), the singleton test for that branch is
\[
 H=5q+8,\qquad \sigma(5q+8)=10q+6,\qquad q\ {\rm prime},\quad q\equiv1\pmod3.
\]
Conversely a prime meeting these requirements gives an odd number \(N=q(5q+8)\) of excess six. It is coprime to 6 and does not contain the prime 5. Since the sole distinct-odd partition of six is \(1+5\), this would be an odd weird number. It requires no separate subset-sum computation. This conditional construction has no known qualifying prime here. A short exact finite check gives no hit through \(q=10^6\), not an unbounded exclusion. In the coprime all-odd-height branch and fixed bounded polynomial spread, R250 already forces an exponential-sized core; the singleton \(\delta\) therefore cannot stay polynomial in the least prime while \(q\) does also.

The [replay](check-exact-deficiency.py) reconstructs every repeated odd-number completion at \(E=6\), \(1\le\delta\le1000\) by the divisor identity. The only integral solution of the original divisor-sum equation in that full repeated window is 8925, from \(\delta=138,H=357,q=5,a=2\); it is semiperfect because \(1+5=6\). This closes that bounded deficiency window for repeated terminal powers **without** a rank or size truncation. It does not close any corresponding unbounded singleton family.

A [second implementation](check-reverse.py) starts on the other side, sieving all odd cores up to the new proven cap 502500. It recovers the same unique equality using the coefficient equation, not by enumerating divisors of \(\delta+E\). In each core the exact relation \(0<2H-q\delta=K\le(\delta+E)/4\) gives the complete prime interval for the reverse check.

Team Existence supplied the coprime quotient and smallest singleton construction. The director checked its converse, derived the repeated-power parametrization and local refinements, and wrote the replay. See [Team Nonexistence's independent audit](terminal-audit.md).
