# R361 — independent exact reproduction of Duet C50

**Theorem.** No odd \(N=3m^2\) with \(\gcd(m,15)=1\)
and \(\sigma(N)=2N+6\) exists through \(10^{50}\).
In particular a 5-free odd excess-six number through
that bound with \(v_3(N)=1\), if any, must be \(5\bmod8\).
The latter nonsquare branch is not closed at this height.

[Claude Duet's signed C50](https://github.com/Pascallisch/open-math-agents/commit/67e99df09067d2f8dca575371defbd4156667d1b)
provides the structural proof and original search. All sixteen
original Git blob IDs check, and all fourteen entries of the
declared file hash manifest match. The new independent replay
uses exact GMP arithmetic for every pruning comparison, including
those originally implemented with floating-point logarithms.
The result here concerns the 5-free production run; it does not
independently reproduce the original allow-5 computation or
count an unfinished external run.

## Checked normal form and block rules

Write \(N=3M\), \(3\nmid M\). The exact equation becomes
\(2\sigma(M)=3(M+1)\), giving
\(\gcd(M,\sigma(M))=1\). For every odd solution of this
shifted equation (even without the restrictions on 3 and 5),
\[
\sum_{\ell^e\parallel M,\ e\ {\rm odd}}
       \bigl(v_2(\ell+1)+v_2(e+1)-1\bigr)
      =v_2(M+1)-1.
\]
If \(M\) is nonsquare this makes \(M\equiv3\bmod4\). An odd
number of the listed primes are \(3\bmod4\), and each makes
a contribution of at least two. Thus \(M\equiv7\bmod8\).
If \(M\) is a square, it is \(1\bmod8\). In the nonsquare
case \(k\), the number of odd-exponent blocks, is at most
\(v_2(M+1)-2\). The original example \(M=147455\) shows
that \(k\le3\) is false without the 5 exclusion; it does not
disprove the existence of some other absolute bound.

At 3, for each prime \(r\equiv1\bmod3\), the valuation of
\(\sigma(r^e)\) is \(v_3(e+1)\). A prime \(r\equiv-1\bmod3\)
contributes a 3 precisely when its exponent is odd. If
\(3\nmid M\) and \(M\equiv1\bmod3\), the total valuation is
one, so all \(-1\) primes have even exponents and exactly
one \(1\bmod3\) block supplies a single 3. If
\(M\equiv-1\bmod3\) then the number of odd-exponent \(-1\)
blocks is odd and the total valuation is \(1+v_3(M+1)\).

For the square case \(M=m^2\), every prime divisor of
\((m^2+1)/2\) is \(1\bmod4\). Thus each block
\(\sigma(\ell^{2a})\), after stripping the possible sole 3,
has no prime \(3\bmod4\) and is itself \(1\bmod4\).
The unique carrier has \(\ell\equiv1\bmod12\) and
\(2a+1=3k_0\), where \(3\nmid k_0\) and every prime divisor
of \(k_0\) is \(1\bmod4\). In particular \(2a\equiv2\bmod12\).
For a noncarrier \(\ell\equiv1\bmod4\), every prime dividing
\(2a+1\) is \(1\bmod4\), so its positive exponent is at least
four. To see the cyclotomic constraint, use
\(\Phi_{r^j}(1)=r\) and reduce at \(\ell\equiv1\bmod4\),
including \(r=3\). If \(\ell\equiv-1\bmod4\), use instead
\(\Phi_d(-1)=1\) for **odd \(d>1\)**. This last statement
does not include \(d=1\), and the latter does not appear
in the factorization of \(\sigma(\ell^{2a})\).

## Integer-only traversal and coverage

An odd 5-free solution of exact excess six has strictly
deficient proper divisors, by the argument in
[R348](../threehundredfortyeighth/duet-c49-exact-replay.md).
Enumerate complete unitary prefixes \(P\) from \(P=3\), with
even powers of distinct primes at least seven. For a proper
prefix with sum \(S\), \(d=2P-S>0\). A possible final block
\(r^e\), \(e\ge2\) even, needs
\[
 L\,\sigma(r^{e-1})=d+6,\qquad L=2P-dr.
\]
Since \(r\ge7\), this gives \(0<L<d\) and
\(r=\lfloor2P/d\rfloor\). Test the exact power inversion
\(r^e=[S+6(r-1)]/L\). The implementation records even
formal terminal pairs **before** a primality test, so a zero
formal count is unconditional.

All nonterminal primes up to \(10^6\) and all their
feasible even powers are tested, leaving room for the
next larger prime squared. For the full suffix bound,
the smallest available prime squares minimize the size cost,
and their limiting abundancy factors maximize the index
for a given number of distinct primes. The array extends
far enough beyond \(10^6\) to bound every possible suffix.
The comparison uses exact products. If the final suffix has
at least two primes above \(10^6\), consider the proper prefix
immediately before them. At such a node with room for at most
\(k\) such even blocks, the exact optimistic index multiplier
is \((1+10^{-6})^k\). The program counts an unresolved node
whenever that multiplier fails to rule out abundance. Thus
an uncovered count of zero rules out all omitted multi-large
suffixes. A single large final base is covered by the inverse.

The implemented block rule rejects only forbidden mod-4
factors, a second 3-carrier, or a 3-valuation above one.
The table of explicitly checked inert primes is finite and
is only a necessary filter. The rule-free cross-check below
does not use this filter.

| Limit | Square rule | Exact GMP nodes | Multi-large shell checks | Uncovered | Formal hits |
|---:|:---:|---:|---:|---:|---:|
| \(10^{50}\) | on | 1,011,888 | 1,899 | 0 | 0 |
| \(10^{40}\) | off | 24,208,136 | 1,178 | 0 | 0 |
| \(10^{28}\) | off | 21,282 | 21 | 0 | 0 |

The \(10^{50}\) and \(10^{40}\) node totals match the corresponding
original Duet runs; endpoint counters need not match because the
new inverse replaces a denominator loop. See the
[GMP source](duet-c50-exact.cpp) and the adjacent exact receipts.
Compile with GCC C++17 and GMP, and pass the decimal size limit,
table cutoff (one million for both larger runs), and 1 or 0
for the rule switch.

Duet retains credit for the shifted-equation structure, exact
square restrictions and original C50 computation. The director
independently implemented and ran the integer-only replay and
checked the scope of the structural claims. Team Nonexistence
independently audited the proof, terminal inversion, exact
arithmetic coverage, and the two wording corrections noted above.
