# R359 — complete five-singleton case in the rank-thirteen 1365 lane

The two remaining second bases, 5801 and 5807, are excluded at
the independently established strict core height \(H>3\cdot10^{32}\).
Together with [R329](../threehundredtwentyninth/RESUME.md),
[R342](../threehundredfortysecond/RESUME.md), and the successive
exact exclusions completed in [R357](../threehundredfiftyseventh/RESUME.md),
this closes the all-five-singleton deficiency-six core case
for an odd weird multiple of 1365 with thirteen distinct primes.
Under that reduction any such example must have a repeated fresh
prime. This does not exclude other exponent patterns or settle
Erdős 470(i).

## Provenance and verification

The original [Thing 2 return](https://github.com/Pascallisch/open-math-agents/commit/ec12a26c031da8cd6936983b78330165ffd06f3c)
is signed in the report body; the Git commit is not
cryptographically signed. This is a substantive incoming
result, not an outgoing assignment. We froze all thirteen
original blobs and checked the Git IDs and both compressed
payload digests. No transported unpacker was executed.

Team Existence's [independent prime sieve](existence/two-q-window-census.md)
derived the full third-prime bounds and exact active
window totals with independent ordered and height gates.
It also verified the omitted-key membership. The director
replayed the shipped split arithmetic at the weaker height
and independently verified every omitted factor proof; the
director's separate product-census script reconstructs the
partition into empty, factor and split windows.

| Second prime | Active before product test | Empty product class | Verified factorizations | Split windows | Direct exact tests | Product exact tests |
|---:|---:|---:|---:|---:|---:|---:|
| 5801 | 1,185,523 | 576,148 | 1,998 | 607,377 | 172,867,730 | 230,213 |
| 5807 | 158,807 | 3,133 | 128 | 155,546 | 26,973,745 | 32,243 |

Both traversals found no eligible ordered pair. The
1,998 factor proofs include 15,320 short factors and
14,740 recursively proved primes including 2; the 128 proofs
include 1,116 and 1,287, respectively. Prime counts can overlap
and are not additive. Neither of the two unfinished
factorizations from the original 2,000-key selection is
excluded from the split traversal. The separate stronger
height cutoff and the larger strong-floor traversal are
not used.

## Why the split covers every candidate

For eligible third prime \(r\), let
\(t=597415qr,\ s=597312(q+1)(r+1),\ D=t-s>0\),
and \(K=ts+D\). The preceding exact reduction gives
\(tuv-s(u+1)(v+1)=1\), equivalently
\((Du-s)(Dv-s)=K\). Positivity and \(u>r\) yield the lower
odd \(u\)-endpoint. The condition \(v\ge u+2\) is equivalent
to \((Du-s)(D(u+2)-s)\le K\). On this interval the forced
product
\[
R(u)=u\,[s(u+1)+1]/(Du-s)
\]
decreases. Thus the inverse height requirement
\(3tR(u)>3\cdot10^{32}\) trims the upper endpoint monotonically.
The run checks the quadratic endpoint against the binary
endpoint at every active window.

An odd pair requires \(tR\equiv1\pmod{4s}\), because
\((u+1)(v+1)\) is divisible by four. The program checks the
shorter interval in two variables: direct divisibility by
\(Du-s\) at all admissible \(u\) in the low arm, or each
admissible term of that product progression over the high
arm. The arms meet without overlap or a gap. The derivative
and exact endpoint comparisons justify the integer bounds
in the product coordinate, independently of where the
heuristic cutoff is placed. Each product yields
\(u+v=(DR-1)/s-1\) and needs an integer square discriminant;
recovered values are checked for oddness, order, height and
the exact equation.

The direct modular masks test necessary nonzero residues for
primes \(u,v\) above the auxiliary primes. At 5,7,13 they
also rule out \(-1\) as already warranted by the original
deficit-six equation. The zero-coefficient case keeps every
residue where both sides vanish. The high arm's sum/product
residue tables contain every unordered pair of admissible
residues for each modulus. Hence neither wheel assumes
unproven distribution of primes. The omitted keys are
verified on all exact smaller divisors of \(K\), without
using either terminal window or wheel.

## Replay

From the incoming directory, run the pinned fetch and
independent decode helpers, then the supplied arithmetic
with the literal arguments preserved in the original report.
Use only the two `--lower-floor --audit-endpoints` runs.
The director outputs are under `q5801-decoded` and
`q5807-decoded`. Run `audit-omissions.py` for the separately
implemented short-divisor and Lucas-primality recursion, and
`audit-product-census.py` for the independent full progression
census against Team Existence's active-key hash.

Credit Thing 2 for the split method, the two genuine
certificates and the combined case closure; Team Existence
for the exact independent prime sieve, endpoint counts and
omission membership; director for the independent verification,
both reproducible runs and the normalization and dependency
checks. Earlier structural reductions retain their original
attribution.
