# Exact deficiency six implies a third odd prime in the conductor

This confirms Thing 2's actual [body-attributed return](incoming/thing2/conductor-original.md) on \(\texttt{research/erdos470-thing2}\) at [63480daf](https://github.com/Pascallisch/open-math-agents/commit/63480daf4e30cc00393ae7ba43e2d47b9a1acf97). The shared-account transport is GitHub-unverified. The body signature, existing role branch, scope and literals were checked separately.

Let odd \(H\) have \(\sigma(H)=2H-6\) and both 5 and 7 at odd height. Pairing consecutive terms in the geometric sums makes \(\sigma(5^a)\) a multiple of 6 and \(\sigma(7^b)\) a multiple of 8. Hence \(16\mid\sigma(H)\), \(H\equiv3\pmod8\), and its odd squarefree kernel \(J\equiv3\pmod8\). Write \(f=\operatorname{sf}(3J)\), the positive squarefree representative of \(3J\). Removing square factors does not change the odd residue modulo 8, so \(f\equiv1\pmod8\). Thus \(f\) is its own fundamental discriminant. It is divisible by 35, but cannot equal 35. Consequently \(s=\omega(f)\ge3\). The actual controls \(H=315,1155\) give \((J,f)=(35,105),(1155,385)\).

## Improved odd-order menu counts

In the same-kernel extension of [R298](../twohundredninetyeighth/deficiency-six-rough-successors.md), a fresh even-height block has fixed complementary kernel \(J\). For odd exact test order \(d>1\), the conductor table says the half sieve dimension disappears **if and only if** \(f\mid d\). In particular every odd order less than 105 is nonexceptional. This is a fixed-character assertion, not a free union over kernels.

In [R300](../threehundredth/almost-prime-successor-mass.md), for \(\omega(a+1)\ge r\) choose a squarefree divisor \(n\le A_j\) of the tested small successor, with \(r\) distinct primes. The menu has \(2^r-1\) tested orders; remove \(2^{r-s}\) precisely when \(f\mid n\). For a variable menu with any prime outside \(f\), the exceptional case requires \(r>s\). Menus using only conductor primes are a fixed finite set and each has at least one usable order. Thus the [already proved per-menu bound](../twohundredninetyninth/growing-joint-box-sieve.md) with fixed conductor applies to at most \(O_r(A_j(1+\log A_j)^{r-1})\) variable menus, each with at least
\[
                m_r=2^r-1-\mathbf1_{\{r>s\}}2^{r-s}
\]
usable orders. The menu count follows by bounding ordered integer tuples with product at most \(A_j\).

For clarity, the R300 small-successor stage sets \(A_j=L^\eta 2^{-j/2}\) in its dyadic shells, with \(L=\log q\) for the least fresh base \(q\). Multiplying the per-menu upper bound by the menu count, dividing by the shell scale, and summing geometrically gives \(O(L^{-1+\eta-m_r/2+\epsilon}(1+\log L)^{r-1})\) reciprocal mass, which is \(o(1/L)\) if \(\eta<m_r/2\). The fixed menus cost \(O(L^{-3/2+\epsilon}\log L)=o(1/L)\) because only \(O(\log L)\) shells have \(A_j\ge3\). R300's comparison with actual reciprocal mass and the height cost of blocks above their thresholds then gives the same height-or-low-distinctness dichotomy at every \(\eta<m_r/2\). At \(r=3\) the absolute threshold rises from \(5/2\) to \(7/2\). This does not strengthen R300's multiplicity threshold or resolve any unrestricted target. It also transfers to R301's shell concentration whenever its chosen log-power parameters remain strictly below the new threshold.

The director independently checked the signed conductor rule and re-enumerated all 15,840 finite menus and the actual small kernels using [separately authored code](incoming/thing2/conductor-check.py). Credit for the new third-prime observation and distinctness bound is Thing 2's.

## Separate rank-thirteen height report

The other [actual Thing 2 return](incoming/thing2/height-original.md) reports \(H>10^{32}\), hence \(N>1.99\cdot10^{160}\), **only** for odd weird multiples of 1365 at exactly thirteen distinct primes in the established deficiency-six-core reduction. It covers the next core interval \((3\cdot10^{31},10^{32}]\), using the established cap 211 on the first fresh prime.

The director independently regenerated all 405 exponent patterns, the 676 exact disjoint windows and their endpoints, and matched all six reported traversal counters and all zero receipts. The published size implication follows strictly from \(N>2H^2(H-2)^3\). The seven imported production arithmetic modules match the previously reviewed width-192 version byte for byte; the new driver passes the two exact height endpoints. **This is not a second traversal of the 676 windows.** The report, six inert wrappers, hashes, [nonexecuting decoder](incoming/thing2/decode.py), [independent validator](incoming/thing2/check-height-independent.py) and [literal output](incoming/thing2/check-height-independent.out) are furnished. Run the decoder before the validator if checking a fresh extraction. No external unpacker's Python is executed.
