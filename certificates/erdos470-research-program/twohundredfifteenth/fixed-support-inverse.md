# At most factorially many exponent branches for a fixed exterior support

**Theorem.** Let a deficient integer \(C\) and its exact divisor sum be known. Fix a signed terminal deficiency \(\delta\) with \(2|\delta|\le C\), and fix \(R\ge1\) distinct odd prime bases \(q_i\), all coprime to \(C\). If \(\delta\le0\), assume \(q_i>R\); if \(\delta>0\), assume \(q_i\ge2R+1\). All solutions in positive integer exponents to

\[
d\!\left(C\prod_{i=1}^Rq_i^{e_i}\right)=\delta,\qquad d(n)=2n-\sigma(n),
\]

can be enumerated exactly by a tree with at most \(R!\) terminal branches. The same bound holds with a prescribed exponent-class mask. There is no input height cutoff. At fixed \(R\) the algorithm uses polynomial bit complexity in the already supplied inputs, without requiring that their factorization or primality be computed by the algorithm.

## Proof

At any node, let \(H\) be \(C\) times the already placed prime powers, let \(S\) be the remaining set, \(r=|S|\), and at a putative solution put \(U=\prod_{i\in S}q_i^{e_i}\). Define

\[
B={\sigma(H)\over H}\prod_{i\in S}{q_i\over q_i-1},\quad
\Delta=B-2,\quad x_i=q_i^{-(e_i+1)},\quad X=\max_{i\in S}x_i,\quad
\epsilon={|\delta|\over H}.
\]

At \(r\ge2\), choose \(m\) with the least remaining base. A second remaining prime is at least \(q_m\), so \(U\ge q_m^{e_m+1}\) and \(|\delta|/(HU)\le\epsilon X\). The exact geometric-series identity is

\[
\Delta=B\left(1-\prod_{i\in S}(1-x_i)\right)-{\delta\over HU}.
\]

The parenthesis lies between \(X\) and \(rX\). Consequently \(AX\le\Delta\le ZX\), with the following rational bounds known at that node.

| Target sign | \(A\) | \(Z\) | Bound on \(Z/A\) |
| --- | ---: | ---: | ---: |
| \(\delta<0\) | \(B\) | \(rB+\epsilon\) | \(r+1/2\) |
| \(\delta=0\) | \(B\) | \(rB\) | \(r\) |
| \(\delta>0\) | \(B-\epsilon\) | \(rB\) | \(2r\) |

Here \(B\ge1\) and \(\epsilon\le1/2\). Every viable node has \(\Delta>0\). For each candidate dominant base \(q_i\), its correction denominator must satisfy

\[
{A\over\Delta}\le q_i^{e_i+1}\le {Z\over\Delta}.
\]

Two distinct powers of the same base differ by a factor at least \(q_i>Z/A\), so each candidate base gives at most one exponent at this node. The maximum correction is unique since the bases are distinct primes. Follow each possible dominant base, and require successive denominators to strictly increase. This uses the unique true correction ordering, not the ordering of the bases. Any exponent-class mask can be checked immediately after selecting its exponent.

For \(r=1\), with remaining base \(q\), the exact equation is linear in \(q^e\):

\[
 [q\sigma(H)-2H(q-1)]q^e=\sigma(H)-\delta(q-1).
\]

The coefficient cannot vanish since it is \(2H\not\equiv0\pmod q\). Take the positive integer pure \(q\)-power quotient, if any, enforce \(e\ge1\), the ordering and any mask, and check the exact equation. There are at most \(R(R-1)\cdots2=R!\) final calls, hence at most that many output vectors. The true correction ordering preserves every solution and excludes duplication. A nonpositive \(\Delta\) at an earlier node is a valid rejection even on the abundant side, by the positive lower bound \(AX\).

For the bit bound, \(B\) cannot increase as prime powers are placed because each placement replaces the corresponding saturation factor by a smaller factor. The root has \(B<2(1+1/R)^R<6\). A positive \(\Delta\) at any node has denominator at most \(H\prod_{i\in S}(q_i-1)\). Thus the proposed powers are at most \((6r+1)H\prod_{i\in S}(q_i-1)\), bounding the next \(H\) by \(H^2(6r+1)\prod_{i\in S}(q_i-1)\). The last prime uses a quotient whose numerator magnitude is at most \(6H+|\delta|(q-1)\). At fixed depth this gives \(O_R(L)\) operand bit lengths for input length \(L\). The powers within each interval are found by exact integer comparisons and binary search on their exponents, not an exponent scan. This proves the complexity claim.

## Use and limits

The [wide-gap core inversion](../twohundredfourteenth/all-width-core-inversion.md) recovers a sufficiently large \(C\) and the bases from the exterior gaps, exponent classes and variance integer \(F\). Once that core's divisor sum is checked, and given a terminal target \(|\delta|\le D=d(C)\) and \(C\ge2D\), the present theorem completes the exponent step at any height. It does not bound the number of possible gap tuples, variance integers or ranks, or decide that any recovered terminal is weird. Earlier fixed-support compactness and saturation arguments already gave effective finiteness. The extra conclusion here is an explicit bound on the branching, independent of the exterior heights, and a polynomial fixed-rank inverse.

[Exact implementation](enumerate-exponents.py) · [Replay](replay.py) · [Output](replay.out). The replay includes genuine factored integers on both signed sides, finite comparisons against an independently implemented direct geometric-sum enumeration, and synthetic high-exponent controls. Synthetic core pairs do not assert an actual divisor sum of the chosen core. Team Nonexistence independently checked the inequalities, completeness, terminal solve and complexity, and sharpened the base thresholds by separating the target signs. The director derived the dominant correction and performed the exact replay. No independent external referee verdict is claimed.
