# Disjoint saturation cases give sharper geometric-height windows

Use the all-singleton subcase of the rank-thirteen \(1365\)-multiple reduction. Its core has \(\sigma(H)=2H-6\), \(H>H_0=3\cdot10^{32}\), and
\[
        H=105P x u v,\qquad P=p_1p_2p_3,\qquad
        Q=\prod_{i=1}^3(p_i+1),\qquad x=13^{2b}=169^b.
\]
Here \(101\le p_1\le211\), \(p_1<p_2<p_3<u<v\), with all five fresh primes outside the \(-1\) classes modulo \(5,7,13\). Put \(U=104Q,\ C=8Q,\ A=105P-U\ne0\), and \(M=105Px,\ S=(2Ux-2C)\). In addition to the [R317 saturation endpoint](../threehundredseventeenth/three-prefix-inverse.md), there are lower height bounds and separate near-exact upper bounds that can be tested before either last prime is chosen.

## A height lower bound from the next eligible prime

Let \(z\le u\) be an exact lower bound, for instance the first eligible prime after \(p_3\). Ordering gives
\[
 I(M)(1+1/z)^2 > I(H)=2-6/H \ge2-6/(M z^2),
\]
where the first inequality is strict because \(u<v\). On substituting \(M,S\) this becomes
\[
       x[U(2z+1)-A z^2]> C(z+1)^2-3.                    \tag{1}
\]
A nonpositive left coefficient excludes the prefix. Otherwise this gives a strict rational lower bound on \(x\). If \(A<0\) it pairs with the earlier upper bound \(x<C/(-A)\).

## Separate windows for \(A>0\)

The last pair has \(Auv<U(u+v+1)\), hence \(u\le\lfloor2U/A\rfloor+1\). Write \(u_1=\lfloor2U/A\rfloor+1\). There is no \(Au=U\) since \(13\nmid A,u\) but \(13\mid U\).

* **The saturated prefix crosses at \(u\).** Then \(u\le u_c=\lfloor(U-1)/A\rfloor\) and \(x<C(u+1)/(U-Au)\). This increasing function gives the exact upper integer bound \(\lfloor(C(u_c+1)-1)/(U-Au_c)\rfloor\), with the empty interval \(u_c<z\) discarded. By the previously verified seed balance for the last block \(v\), \(v<(105P x u)/6\) because \(g(v)\ge12\). Therefore \((105P x u_c)^2>6H_0\), another lower bound on \(x\).
* **The saturated prefix remains below two at \(u\).** Let \(u_0=\max(z,\lfloor U/A\rfloor+1)\), discard \(u_0>u_1\), and use the exact bounds
\[
    uv<f(u):=\frac{Uu(u+1)}{Au-U},\qquad
    (u+1)(v+1)<g(u):=\frac{(A+U)u(u+1)}{Au-U}.
\]
Both functions are convex on \(u>U/A\), by polynomial division (their reciprocal term has positive coefficient). Hence each strict integer upper bound is the maximum of its two strict endpoint floors. Let those upper bounds be \(F,G\), respectively. Then \(x>H_0/(105P F)\), and the exact equation \(x(104Q_5-105P_5)=8Q_5-3\) forces \(x\le C G-3\). The windows from the two cases are kept separate.

For each remaining \(x\), the actual prefix must have \(\gcd(2M,S)=6\), as in R317. Within each window the least possible last smaller prime is bounded below by \(q_0=\max(z,\lfloor S/(2M-S)\rfloor+1)\), or by \(\max(u_0,\lfloor S/(2M-S)\rfloor+1)\) in the noncrossing branch. At or beyond the upper root of \((2M-S)u^2-2Su-(S+6)=0\) no strictly ordered pair is possible. The monotone inverse-height bound of R317 then compares the height at \(q_0\) to \(H_0\), before any prime scan or factorization.

## Exact profile and global exponent bound in this subcase

The independent mathematical audit checked (1), the strict floors and sign split, convexity, the use of the balance theorem, and the height test. The director's [exact GMP profile](window-profile.cpp) counts saturation prefixes through the first three primes, branching on early crossings as separate cases. It counts **prefix–height states**, not arithmetic tests of the last pair. The two branch counts can overlap; the combined counts are unions.

| Stage, on prefixes not already crossing at prime one or two | \(A<0\) | \(A>0\) |
|---|---:|---:|
| Three-prime prefixes | 395,447 | 1,127,053 |
| Earlier pooled upper bounds, height states | 484,653 | 11,591,961 |
| After (1) | 139,686 | 10,216,690 |
| After separated windows | 139,686 | 8,318,752 |
| After exact prefix gcd | 135,533 | 8,054,579 |
| After exact ordered height possibility | 73,330 | 7,557,143 |
| Largest admissible \(b\) | 4 | 21 |

The prefix enumeration ends at finite exact bounds and currently profiles rather than searches the last primes. For a saturated crossing at the **first** prime only \(p_1=101\) is eligible (103 fails the mod-13 gate), which implies \(x=169\). If the first crossing is at the **second** prime, the exact saturation bound gives \(p_2\le14977\), and
\[
 x<8Q_2\le 8\cdot212\cdot14978=25{,}402{,}688<169^4,
\]
so \(b\le3\). The latter early prefixes are not included in the table. Combined with the table this yields **\(b\le21\), or exponent of 13 at most 42**, throughout this rank-thirteen all-singleton lane. The result has no last-prime cutoff. It neither checks the final prime pair on the surviving states nor applies to the other height patterns, ranks or supports.

As a concrete check, the wide saturated prefix \((107,3803,241393)\) permits \(b=2,\dots,9\) in the crossing case after all filters, and \(b=5,\dots,21\) in the other case, where the earlier pooled upper bound alone allowed \(b=1,\dots,21\).

Director derivation and profile. Team Nonexistence audited the mathematical inequalities and exact endpoint usage. Team Existence separately audited the source, integer bounds and seed coverage, independently enumerated the 1,881 continuing first pairs, and confirmed the largest third-prime cap 2,485,576 has an eligible sieve successor. Neither repeated the full profile. This does not exclude the entire singleton subcase.
