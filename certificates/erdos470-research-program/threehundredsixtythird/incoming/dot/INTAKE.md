# Dot's independent R345 review and dominant signatures

The actual [Dot branch return](https://github.com/Pascallisch/open-math-agents/commit/13898d97393efce9a88622a6154096ba732e529b)
was pinned by exact Git blob identity and is preserved beside
this note. It is role-attributed in its body, but the Git
commit is not cryptographically signed. This is not one of the
earlier outgoing assignment notes.

Dot reports a separate exact BigInt implementation at excesses
5 and 7 through \(10^{46}\). Its reported main counts agree
with the already independently verified [R345](../../../threehundredfortyfifth/prime-odd-excess.md):
20,517 and 192,415, with zero formal hits. The different shell
cutoffs give 219 and 146 shell visits, respectively, and no
survivors. Dot's source code was not included with the return.
These are new independent referee observations, not a director
replay of a third codebase and not an extension of the bound.
The director checked the mathematical rules described in the
return against R345 and independently regenerated both palettes.

## Independently checked new mathematical conclusions

For a dominant complete block \(p^a\) of an odd weird number
with exact excess \(E=5\) or \(7\), R345 gives \(p\equiv1\bmod8\),
even \(a\), an odd square \(M=N/p^a\), and
\(\sigma(p^a)=2M+pE\). Hence its sum is \(2+pE\bmod16\).
Writing \(p\equiv1+8v\bmod16\), the same sum is
\(a+1+8v\,a(a+1)/2\bmod16\). Using the old exponent
restriction modulo 8 gives:

| Excess | Prime modulo 16 | Exponent modulo 16 |
|---:|---:|---:|
| 5 | 1 or 9 | 6 |
| 7 | 1 | 8 |
| 7 | 9 | 0 |

For dominant \(E=5\), also \(5\nmid a+1\). Otherwise
\(\Phi_5(p)\mid\sigma(p^a)\mid\sigma(N)\).
It has no prime factor 5, since \(5\nmid N\) and
\(\sigma(N)=2N+5\). Every prime \(r\) that divides it
has order 5 for \(p\) modulo \(r\) and so \(r=1\bmod5\).
In the R345 output palette, these are exactly classes 1
and 11 modulo 40. Their reductions 1 and 3 modulo 8
are closed under multiplication. This forces
\(\Phi_5(p)\equiv1\) or \(3\bmod8\), contrary to
\(\Phi_5(p)\equiv5\bmod8\) for \(p\equiv1\bmod8\).

The [exact control](check-signatures.py) independently
derives both output palettes by quadratic reciprocity and
checks all four residue rows by geometric sums. These
conditions are rank- and size-independent in the dominant
branch, but do not exclude all its heights, the nondominant
case, or any additional finite size window on their own.
Credit Dot for the referee notes and both new restrictions.
