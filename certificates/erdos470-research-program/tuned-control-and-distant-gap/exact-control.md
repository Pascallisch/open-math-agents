# An abundant, semiperfect control for the excess-six equation

In the singleton-kernel search one wants the exact identity
\[
   t=67x^2,\qquad 64\sigma(t)-77t=1,\qquad (t,1155)=1.
\]
The director first found an abundant control using 61 square bases at most 2113, with every odd prime factor of \(\sigma(t)\) split for \(-5159=-77\cdot67\), and with coprime index. Team Existence added two bases to satisfy the target modulo \(512\cdot7\cdot11\cdot17\). Its modulo 5 and 9 tests still failed. The director then independently found a 63-base control that extends the original 61 by \(2129\) and
\[
       q=8127131534490562204311272632123913 .
\]
The full list of 61 primes is in the checker. The exact tests show:

- \(q\) and \(\Phi_3(q)=q^2+q+1\) are prime by recursive Pocklington certificates.
- The index is coprime, \((t,\sigma(t))=1\), and \((t,1155)=1\). Every odd prime factor of \(\sigma(t)\) again splits at \(-5159\).
- \(68\mid77x^2-1\) and \(v_3(\sigma(t))=v_3(77t+1)=31\).
- The equation with right side 1 holds modulo \(3^{32}\cdot512\cdot5\cdot7\cdot11\cdot13\cdot19\cdot31\cdot67\cdot83\cdot97\). The exact residual \(64\sigma(t)-77t-1\) is a positive integer with 418 digits.

The prime was found by first lifting the residue \(-1\) mod 3 through \(3^{32}\). For the already chosen 62 bases, write \(T\) and \(S\) for their cofactor and divisor sum. The next-base residual is
\[
   f(q)=(64S-77T)q^2+64S q+64S-1 .
\]
The root derivative is a unit mod 3. The desired additional congruences on \(f(q)\) and \(68\mid77x^2-1\) give a finite list of CRT classes. Testing prime \(q\) and prime \(\Phi_3(q)\) in these classes provides the displayed control. The checker needs no probabilistic primality test and no external libraries. The residue and abundance successes do not yield the exact equality.

## Semiperfection by a divisor of the control

Let \(N_0=231\cdot67\prod_{i=1}^{61}p_i^2\) use only the original 61 bases. It divides each extended control. Start from the deficient \(H_0=231\cdot67\cdot41^2=26016837\), with proper divisor total \(s_0=18974139\). The exact bitset verifies that its proper-divisor sums cover \([98,s_0-98]\).

At every step append a fresh square \(p^2\), for the remaining old bases \(p\le2113\). If the current prefix \(H\) has proper sums covering \([g,s(H)-g]\), with \(g=98\), its subset sums have maximum spacing at most \(g\). Its three disjoint rows of proper divisors with coefficients \(1,p,p^2\) give an interval with the same cutoff, as \(pg\le s(H)-2g+1\) makes each row's shifts fit the preceding interval. The total weight is \(s(H)(1+p+p^2)\). The two unused proper divisors \(H,pH\) can then be appended: \((p+1)s(H)\ge H+2g-1\) ensures sufficient width both times. The eventual interval is \([g,s(Hp^2)-g]\). The inequalities follow uniformly from \(p\le2113\), \(s(H)\ge s_0\), and the monotonicity of \(s(H)/H\) under multiplication by fresh blocks. Thus the cutoff persists up through \(N_0\).

The actual excess of \(N_0\) is inside that interval by the integer checker, so the complementary set of proper divisors sums to \(N_0\). Every multiple of \(N_0\) is semiperfect, including both extended controls. Thus the demonstrated compatibility includes semiperfection, and the remaining problem really is the exact excess.

Team Existence independently checked the long control's congruences, positive residual and both exact valuations. The director supplied the initial 61-base control, the longer CRT lift, its Pocklington certificates and the semiperfect divisor interval. [Abundance certificate](abundance-control.py) · [Long control and proof checks](check-tuned.py) · [Team Existence's separate tuning](split67_abundant_tuned.py)

## Exact single-block inverse from all 61 deletions

Remove any one original square block \(p^2\), and write \(T\) and \(S=\sigma(T)\) for the resulting cofactor and divisor sum. Each of the 61 resulting prefixes satisfies \(A=77T-64S>0\). A fresh prime-power block \(v^a\) would solve the exact equation only if
\[
          (77T-vA)v^a=64S+v-1 .
\]
This follows by multiplying the defining equation by \(v-1\). The coefficient on the left must be positive, so \(v<77T/A\). For each permitted prime it suffices to divide the right side by this coefficient and test whether the quotient is an integral positive power of \(v\). An exact complete check considered 15,120 prime-base cases across the 61 prefixes, reaching a maximum allowed base of 8921, and found no completions. Exponents were unrestricted. This is a finite replay for these specific prefixes; other prefix choices and multiple new blocks remain possible. [Replay](check-last-block.py)

The semiperfect interval and its 60 transition inequalities were reproduced separately by both specialists. [Team Existence interval replay](split67_semiperfect_audit.py) · [Scout's independent audit](interval-excess-audit.md)
