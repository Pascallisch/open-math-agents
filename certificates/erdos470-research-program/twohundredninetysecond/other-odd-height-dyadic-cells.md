# Exact excess-two mod-eight cells beyond the two-odd branch

Consider \(2N-\sigma(N)+2=0\) as the polynomial equation in the 2-adic unit bases of a fixed height vector, or use the results as necessary conditions on actual odd primes. An even-height block has odd output and its input contribution is 1 modulo 8. With no odd heights the equation is impossible by parity. [R291](../twohundredninetyfirst/two-odd-all-mod-eight.md) decides all cells with two odd heights, including both sign patterns.

## Three or more odd heights

For any profile with at least three odd heights and prescribed prime-base classes modulo eight, a local solution exists exactly when the **product of the odd-height base classes is 7 modulo 8**. The other coordinates can be held fixed at any 2-adic units in their respective classes, while moving just one odd-height base within its own modulo-eight cell. This assertion does not preserve separately specified higher output valuations at the coordinate which moves.

Indeed for a movable odd-height base \(x\), the input term in the exact difference of residuals has valuation \(1+v_2(x-y)\). All other odd-height outputs are even, so their contribution makes the coefficient multiplying the output difference divisible by four. The output difference therefore has valuation at least \(2+v_2(x-y)\). [Digit lifting by the difference isometry](../twohundredeightyeighth/profile-preserving-lift.md) in a modulo-eight cell reduces existence exactly to the test modulo 16.

Writing \(A=v_2(\sigma(N))\), we have \(A\ge3\). If \(A=3\), all three contributing odd blocks have valuation one, so their bases are \(1\bmod4\). But \(\sigma(N)\equiv8\bmod16\) would require \(N\equiv3\bmod8\), a contradiction. If \(A\ge4\), the required residue is \(N\equiv7\bmod8\). That residue conversely forces at least one negative-sign odd block, so \(A\ge4\) automatically.

## One odd height, except \(a\equiv3\bmod8\)

Freeze all the even-height blocks at any 2-adic unit inputs. Write \(U\) for their input product, \(S\) for their odd output product, \(a\) for the only odd height, and \(h=v_2(a+1)\). Set
\[
 F(x)=2U x^a-S P_a(x)+2,\qquad P_a(x)=1+x+\cdots+x^a.
\]
If \(h=1\) or \(h\ge3\), there is exactly one odd local root. It lies at \(x\equiv7\bmod8\). If \(U\ne1\), the exact depths are
\[
 \begin{array}{c|c|c}
 h&v_2(x+1)&v_2(\sigma(N))\\\hline
 1&1+v_2(U-1)&1+v_2(U-1)\\
 \ge3&v_2(U-1)&h-1+v_2(U-1).
 \end{array}
\]
For \(U=1\) the corresponding root is \(x=-1\), with infinite valuation. This is a local formal input, not an integer prime.

When \(h=1\), \(P_a\) has an odd difference quotient on odd units, because it reduces to \(P'_a(1)=a(a+1)/2\) modulo 2. The input term has an extra 2. Thus the residual is an isometry on the odd unit class, whose image is the even 2-adic integers, giving a unique root. Positive-sign inputs give output valuation one and cannot satisfy the equation modulo 4. Negative-sign inputs \(3\bmod8\) give output valuation two, but \(2(N+1)\equiv0\bmod8\); the remaining residue is \(7\bmod8\). Comparing the root with \(-1\), where \(F(-1)=2(1-U)\), gives the stated depth.

When \(h\ge3\), a positive-sign input is impossible since the required output valuation would be two while its actual valuation is \(h\). For two negative-sign inputs, the difference quotient of \(P_a\) equals \(P'_a(-1)=(a+1)/2\equiv0\bmod4\). The input term has difference valuation exactly \(1+v_2(x-y)\). The resulting scaled isometry maps the negative-sign class onto an entire residue class modulo eight of output values. The residue of \(F(-1)=2(1-U)\) is zero there, so there is a unique negative-sign root. Its output has valuation at least four, forcing \(N\equiv7\bmod8\) and the same residue for the odd-height base. Comparing with \(-1\) again gives the depth formula.

Taken together with R291, this decides all mod-eight base cells at 2 except the case of a single odd height \(a\equiv3\bmod8\). That exception already has partial reciprocal and critical-value obstructions in [R289](../twohundredeightyninth/singular-dyadic-excess-two.md) and [R290](../twohundredninetieth/dyadic-critical-value.md). The complete local tests do not give abundance or a tuple solving the integer equation.

Director derivation, with all regimes [independently checked by Team Nonexistence](independent-audit.md). [Literal controls](check-other-cells.py) independently replay 2,480 many-odd cells and 270 sole-odd roots, including exact depth checks.
