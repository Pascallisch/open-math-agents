# Quadratic output and cross-partner signatures for the exact 8633/8064 precursor

Director proof, independently checked by Team Nonexistence. The exact predecessor at the [stronger ordinary cap](../hundredfortyninth/prior-cap-synthesis.md) solves
\[
 A V-B\sigma(V)=1,\qquad A=8633=89\cdot97,\quad B=8064,
\]
with odd \(V\) coprime to 906465. There is no restriction on the number of prime factors of \(V\).

Let \(V=K Z^2\) with \(K\) squarefree. The equation forces \(V\equiv5513\pmod{8064}\), so \(K\equiv17\pmod{24}\) and \(K\) is a nonzero square modulo 7. In particular K is not 1. Each odd prime power dividing \(\sigma(V)\) is coprime to \(AV\), and \(AK\) is a square modulo that prime power, since \(AKZ^2\equiv1\). Also \(\sigma(V)\equiv28\bmod89\) and \(\sigma(V)\equiv82\bmod97\), both nonsquares. Team Nonexistence separately verified that the single Jacobi symbol across the *entire* odd output is automatically positive. The following tests use specified factors of that output instead.

## High two-power successor, any number of kernel primes

Take any \(r^a\parallel V\) with \(a\) odd, let \(K_0=K/r\), and suppose \(s=v_2(a+1)\ge9\). For \(j=6,7,8,9\) let \(W_j=(r^{2^{j-1}}+1)/2\). This positive odd number is \(1\bmod4\) and divides \(\sigma(r^a)\): \(r^{2^{j-1}}+1\) is the cyclotomic factor of order \(2^j\). All its prime factors are coprime to \(AK\) and hence give positive total output character. Quadratic reciprocity gives
\[
 (W_j/89)(W_j/97)=(2/r)\prod_{t\mid K_0,\ t\text{ prime}}(W_j/t),
\]
using \(W_j\equiv2^{-1}\pmod r\). The notation denotes Jacobi or Legendre symbols as appropriate.

At modulus 97, \(z=r^{2^{j-1}}\) is a cube root of unity, and \((1+z)/2\) is a square. For \(z\ne1\), use \(1+z=-z^2\) and that both \(-1\) and 2 are squares modulo 97. At modulus 89 the corresponding z lies in the subgroup of order 11. If it is nontrivial its successive squarings run through a rotation of the ten-sign sequence
\[
  -\ +\ +\ +\ -\ -\ +\ +\ +\ -.
\]
This is checked on generator 2 of the subgroup, by evaluating \(((1+z)/2)/89)\). Every cyclic window of four contains at least one minus and at least two pluses. If the subgroup value is trivial, \(r^8\equiv1\bmod89\); then \(r\ne1\bmod89\) is impossible, since the nontrivial order divides its successor and would put 89 in \(\sigma(r^a)\). If \(r\equiv1\bmod89\), all four signs are positive.

Consequently:
- If \((2/r)=1\) and \(r\not\equiv1\bmod89\), at least one of the four levels needs another odd-exponent prime \(t\) with \((W_j/t)=-1\).
- If \((2/r)=-1\), at least two of those levels need such a partner. If \(r\equiv1\bmod89\), all four do.
- The same prime may serve several levels. Every active partner satisfies \(r^{32}\not\equiv1\bmod t\), since otherwise \(W_j\equiv1\bmod t\) at all four levels.
- In particular if \(r^{32}\equiv1\pmod {K_0}\) (vacant for \(K_0=1\)), then \((2/r)=1\) and \(r\equiv1\pmod{89}\).

This is a necessary partner condition at arbitrary kernel rank. It does not assert a contradiction among all possible partners.

## The second output modulus and the single-kernel family

If \(r\equiv1\pmod {K_0}\), the symbols on other kernel primes disappear for all \(j\ge2\), and the preceding conclusion has already given \((2/r)=1\). For \(j=1\) use the odd part of \(r+1\), removing \(2^v\). Since \(K\equiv1\bmod8\), quadratic reciprocity and \(r\equiv1\pmod{K_0}\) give
\[
 (K/W_1)=(W_1/K)=(2/r)^v(2/K_0)^{1-v}=(2/r)=1.
\]
At 89 and 97 removal of a power of 2 does not change the character. Hence for every mandatory dyadic level the 97 symbol is positive after \(r\equiv1\bmod89\) has been proved. A nontrivial two-part in the order modulo 97 would at some level \(j\le5\) yield the value \(-1\) (impossible because 97 cannot divide the output), or an order-six value 36 or 62. Their corresponding half-sums 67 and 80 are both nonsquares. Therefore \(r^3\equiv1\pmod{97}\), so the residues are 1, 35 and 61. If \(3\mid a+1\), only residue 1 survives. Also \(89\nmid a+1\); if \(r\equiv1\bmod97\), then \(97\nmid a+1\).

This applies in particular when \(r\) is the unique odd-exponent prime, in which case \(r\equiv65,113,137\bmod168\). The 9 resulting residue classes modulo \(168A\) are in the [exact replay](check-high2.py). The independent 88-by-96 unit-pair replay of the dyadic signature leaves exactly 3 pairs at \(s=9\), whereas 99 survive at \(s=8\); thus the threshold 9 is sharp for that particular test.

If \(r\bmod97\) is a nontrivial cubic root, the r block contributes a square to \(\sigma(V)\bmod97\): its successor is not divisible by 3, and the partial geometric sum is 1 or \(1+r=-r^2\). If the successor is a pure power of 2 with \(s\ge9\), its contribution is square also modulo 89 and is square modulo 97 even when r is 1 there. When this is the only odd-exponent prime, **an odd number of even-exponent blocks must supply a nonsquare at each modulus**. They may be the same blocks across the two moduli.

## A local control and the remaining gap

A concrete control with \(r=900525497, a=511\) and two squared primes 278466049 and 31409281 satisfies the old congruence on V, both prescribed nonsquare output residues, coprimality of V and its divisor sum, the r+1 character and all quadratic output requirements on the two squared blocks. It is *not* an exact predecessor and fails a deeper required output test at 617 in the r block because \(617\mid r^2+1\). The [independent exact control replay](check-local-control.py) reproduces the strict mismatch and the targeted failure. This separates the old block residues and first-level tests from the stronger cyclotomic constraints.

We have not excluded multiple mutually compatible partners, low two-adic successors, or the exact equation in general. The next structural question is whether the mandatory directions of the high-successor partner edges and the prohibition on any support prime dividing the output can be used together to get a contradiction or force a small kernel.
