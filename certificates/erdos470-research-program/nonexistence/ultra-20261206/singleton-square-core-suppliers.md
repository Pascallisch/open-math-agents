# Physical and cyclotomic obstructions at the remaining deficiency-three singleton gap

Use the surviving two-escape lane with \(d=3\), \(A=ah\) odd, \(S=\sigma(A)/h=2a-3\), \(s=a-3\), \(a+2\le p<q<S\), and \(e=a-1\) the normalized excess of \(N=A p q\). Then \(A\) is square since \(\sigma(A)\) is odd. Write \(R\) for the squarefree kernel of \(a\). Thus \(R\mid h\), and every \(k\mid R\) divides \(h\). The actual affine equation for the exterior is
\[
                 (2a-3)(p+1)(q+1)-2apq=a-1 .
\]

## A guaranteed physical repair

If \(p-2k\) or \(q-2k\) is a sum of distinct proper divisors of \(ak\) for any \(k\mid R\), then \(N\) is semiperfect. For the first alternative put \(c=h/k\). Multiplying that certificate by \(c\) gives a subset of proper divisors of \(A\) with sum \(pc-2h\). Its complement in the proper \(A\)-row has sum
\[
                        A-3h-(pc-2h)=A-h-pc .
\]
Together with the distinct coin \(pc\) this represents the actual excess \(A-h\). The same works at \(q\). No upper height or size of \(h\) is used. In particular \((a,p,q)=(35,43,47)\) satisfies the affine equality; \(k=5\) supplies \(43-10=25+7+1\) from the proper divisors of 175. This rules out weirdness for every actual core realizing that formal tuple without assuming such a core exists.

The prime tuple \(a=3823,p=4987,q=5209\) also satisfies the affine equation. Its only \(k\mid R\) are 1 and \(a\). At 1 the only proper divisor of \(a\) is 1 and both targets exceed it. At \(a\) the two targets are negative. This shows why other information is needed.

## Bounded prime powers in a least counterexample

Suppose \(N\) is strictly primitive abundant. By the established [one-occurrence deletion inequality](../exact-excess-overlap.md), for each \(r^j\Vert A\),
\[
 \sigma(r^j)<\frac{\sigma(N)}{\sigma(N)-2N}
                  =\frac{2apq+a-1}{a-1}.
\]
Let \(U=\lfloor(2apq+a-2)/(a-1)\rfloor\), the largest integer strictly below the right side. Every such \(\sigma(r^j)\) is at most \(U<8a^2\), where the latter follows from \(p,q<2a-3\) and \(a\ge11\). Since \(j\) is even, every core prime is at most \(\lfloor\sqrt{U}\rfloor\); above \(U^{1/4}\) its exponent is exactly 2. Every output prime of any \(\sigma(r^j)\) must divide \(hS\), so it either divides \(S\) or is itself one of those bounded core primes. The size restriction is on each block's actual divisor sum. It requires primitivity, as is available for a least odd weird integer.

In particular, when \(a\) is prime, \(a^2\Vert A\) and \(\Phi_3(a)=a^2+a+1\) is a mandatory output. One has \(\gcd(\Phi_3(a),2a-3)\mid19\) by \(4\Phi_3(a)=(2a-3)(2a+5)+19\). More generally, for a forced square-exact prime \(r\mid a\) and \(m=a/r\), the same gcd divides \(4m^2+6m+9\), by multiplying \(\Phi_3(r)\) by \(4m^2\) and subtracting \((2mr-3)(2mr+2m+3)\). At \((3823,4987,5209)\), \(\lfloor\sqrt U\rfloor=7208\), \(S=7643\), and \(\Phi_3(3823)=3\cdot4873051\). The latter factor is prime, exceeds 7208, and does not divide \(S\). Thus this formal tuple cannot occur in a least odd weird counterexample.

A second direction uses an output that must supply the core itself. For every \(\ell\mid R\), \(\ell\mid h\), so \(\ell\mid\sigma(A)\). Some block \(r^j\) supplies it, with \(r\ne\ell\). If \(r=1\bmod\ell\), then \(\ell\mid j+1\). Otherwise \(\operatorname{ord}_{\ell}(r)>1\) divides the odd integer \(j+1\) and \(\ell-1\). All successors satisfy \(j+1\le 1+\log_3 U\). In particular a large \(\ell\mid R\) cannot have its least odd prime divisor of \(\ell-1\) larger than this bound, with the same conclusion when \(\ell-1\) is a power of two. The large-prime qualification is \(\ell>1+\log_3 U\), which excludes the ramified alternative.

For the exact formal tuple \((575,757,773)\), \(R=23,\ S=1147,\ U=1172361,\ \lfloor\sqrt U\rfloor=1082\). Since \(\ell=23\), \(j\) is even, \(3^{14}>U\) and \(5^{10}>U\), an output 23 is possible only from \(r=3,\ j=10\). Indeed \(23\mid j+1\) is impossible and the unique nontrivial odd divisor of \(22\) is 11. That forced block has
\[
                          \sigma(3^{10})=23\cdot3851.
\]
The factor 3851 is prime, exceeds the core-prime cap and does not divide \(1147\). Thus there is no strictly primitive instance of this tuple. Both output obstructions apply simultaneously across the unknown input support. They do not rule out every admissible varying \(a\).

For a fixed formal tuple, a finite exact valuation system captures the whole arithmetic core. Permit exponent zero or positive even \(j\) with \(\sigma(r^j)\le U\) at each prime \(r\le\sqrt U\), excluding \(p,q\) and 2, and require \(j\ge v_r(a)\). For every prime \(\ell\) in any possible block output, \(a\), \(S\), or the input-prime set, impose
\[
 \sum_r v_\ell(\sigma(r^{j_r})) = j_\ell-v_\ell(a)+v_\ell(S),
\]
where \(j_\ell=0\) at a prime outside the input set. If any factor of \(a\) is outside the input set, reject at once. Conversely, equality of these valuations gives \(\sigma(A)=AS/a\) for \(A=\prod r^{j_r}\). Genuine lattice and primitivity requirements are additional. This is a coupled finite system for each specified \((a,p,q)\); the reduction supplies no uniform bound on \(a\). [Exact controls](singleton_square_core_controls.py) · [Receipt](singleton_square_core_controls.out)
