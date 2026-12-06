# Prime-factor arithmetic rules out entire classes of reciprocal zero indices

Take the [fixed-deficiency reverse mixed setting](../twohundredfiftysixth/reciprocal-zero-boundary.md). Thus \(N=Hp^2q\) has exact positive excess \(E\), both \(H\) and \(Hp^2\) are deficient, and \(p<q\) are fresh odd primes. Write \(\delta=2H-\sigma(H)\), assume \(\delta,E\equiv2\pmod4\), and let \(d=\delta/2\), \(e=E/\delta\). Reduction of \(e\) modulo 8 is unambiguous because its denominator is odd. Write \(m\ge3\) for the first zero of the reciprocal sequence.

No zero occurs at \(m\equiv2\pmod4\), at any core rank. In addition, the following classes are ruled out.

| \(d\bmod8\) | \(e\bmod8\) | Additional impossible \(m\bmod16\) |
| --- | --- | --- |
| 1 | 1 | 3 |
| 5 | 1 | 13 |
| 5 | 3 | 5 |
| 5 | 5 | 3, 13 |
| 5 | 7 | 5 |

In particular at \((\delta,E)=(10,6)\) this removes the entire \(m=5\) boundary, whose prime spread would be \(q\sim p^{11/9}\), and its congruence class of later boundaries. The first surviving boundary \(m=4\) remains open. For that boundary the only allowed \((t,H)\bmod8\), after these tests, are \((0,1),(2,3),(4,5)\), where \(t=x_3\). No improvement of the \(9/7\) bound is claimed in this setting.

## Local arithmetic of the core

For any odd \(H\equiv7\pmod8\), one has \(8\mid\sigma(H)\). Only primes at odd exponent affect \(H\bmod8\), and each such \(r^a\) contributes the factor \(r+1\) to \(\sigma(H)\). If one such prime is 7 modulo 8 this contributes all three factors of two. Otherwise the residue product can be 7 only if both 3 and 5 occur among those primes. They contribute a multiple of 4 and a multiple of 2 respectively. But for \(d\equiv1\pmod4\), the prescribed \(\sigma(H)=2(H-d)\) at \(H\equiv7\pmod8\) is 4 modulo 8. Thus whenever \(d\equiv1\pmod4\), the backward orbits yielding \(H\equiv7\pmod8\) cannot be realized by any core factorization.

## Index arithmetic and a complete finite state check

Modulo two, the forward states have \(x_0=0,x_1=0,x_2=1\). By the product identity all consecutive products vanish modulo two. The two update rules, obtained directly from the polynomial update of R256, are \(x_{i+1}=x_{i-1}\) for even \(i\), and \(x_{i+1}=x_{i-1}+x_i+1\) for odd \(i\), all modulo two. For the even rule the residual quotient \(Q_i\) is \((1+XY)^3+Y^3\) modulo two. For the odd rule it is \((1+XY)^3+Y(1+XY+(XY)^2)\). The states repeat \(0,0,1,0\). This proves the unrestricted parity exclusion.

For the finer check at eight, use the backwards polynomial update. If \(F_{i+1}(Z)=\sum_{k=0}^4 a_k Z^k\), the backwards step on \((A,B,C)=(x_{i+2},x_{i+1},x_i)\) is
\[
x_{i-1}=C^3(1+AB)+\sum_{k=1}^4\sum_{j=0}^{k-1}{}' a_k(-1)^{k+j}B^jC^{3-k+j}.
\]
The prime removes only \((k,j)=(4,0)\), which is the constant 1 in \(Q\) before subtracting it and dividing by \(C\). Explicitly, the expansion uses \([(-1)^k-(BC)^k]/(1+BC)=\sum_{j=0}^{k-1}(-1)^{k+j}(BC)^j\). This also verifies the formula at \(C=0\) without taking an inverse.

For each \(e\bmod8\), seed the 16 possibilities for \((m\bmod2,t\bmod8)\) with \(x_m=0\), \(x_{m-1}=t\), \(x_{m-2}=(F_{m-1}(t)-1)/t\) evaluated as a polynomial. Store the descending triple and index parity. The [exact finite check](check-boundary-mod8.py) shows that each seed is on a cycle from its first state, with common period 48 for each residue of \(e\). Thus \(m-2\) backward updates land at \((x_2,x_1,x_0)\) with no unbounded assumption about cycle length. Keep only odd \(p,q,H\) and odd \(x_2\) using the R256 polynomial reconstructions, then remove 7 modulo 8 for \(H\) when \(d\equiv1\pmod4\). The resulting excluded index residues are exactly those in the table and the parity class within these tests. In particular the \(m\equiv5\pmod{16}\) rows for \((d,e)=(5,7)\bmod8\) all produce \(H\equiv7\pmod8\) before the last filter.

As a direct check at \(m=5\) for \((\delta,E)=(10,6)\), \(t=x_4\) is even. The exact backward polynomial gives \(H\equiv6t^2+4t+7\pmod8\) for even \(t\). Both nonconstant terms vanish modulo eight for every even \(t\), so this first extra obstruction does not require the cycle check.

Scope is confined to the conditions of the reciprocal recurrence and the first-zero families it reconstructs. These local exclusions do not resolve the near-comparable primes, exact cofactor divisor sums in surviving classes, or completions with more terminal primes.

Director's derivation and finite check. Team Nonexistence independently checked the general parity law and the deficiency-ten excess-six class with [an exact polynomial-division evaluator](reciprocal-boundary-modular-audit.md). The director adapted that separate evaluator to [replay the full table](check-boundary-mod8-independent.py). Neither evaluator counts candidate primes or relies on floating point.
