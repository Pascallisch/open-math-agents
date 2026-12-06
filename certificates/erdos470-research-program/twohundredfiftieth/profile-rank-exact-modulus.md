# From the support profile to forced rank and a growing exact modulus

Let \(N\) be odd abundant with \(\gcd(N,\sigma(N))=1\) and \(3\mid E=\sigma(N)-2N\), and put \(x=P^-(N)\). The result below imposes **no bound on the greatest prime, total rank, or individual exponent heights**. Write \(k_{\rm odd}\) for the number of positive odd heights, and let \(W_{\rm even}\) be the reciprocal mass of bases of positive even height. Set \(b=211/50=4.22\), \(c=10^{-4}\).

For sufficiently large \(x\), either \(W_{\rm even}\ge c\), or at least \(c x^b\) odd-height bases exceed \(x^b\). In the latter case
\[
 k_{\rm odd}\ge c x^b,\qquad
 \log N\ge b c x^b\log x,\qquad
 2^{k_{\rm odd}-1}\mid N+E/2.
\]
For the divisibility statement the latter branch has \(k_{\rm odd}\ge1\); in particular its excess is even. The all-odd-height case always takes this second branch, including every squarefree candidate. When \(E=6\) the power of two constrains the *exact shift* \(N+3\).

## Transfer from a cumulative envelope to the number of large bases

The [R248 rational certificate](../twohundredfortyeighth/check-threshold.out) gives a strict safe gap above \(3/10000\) between \(\log 2\) and the upper bound for the cumulative odd-height reciprocal mass through \(x^b\). The compactness there starts with the least prime of the entire support, and operates only on the fixed exponent range through \(b\). In particular the uniform conclusion applies even if the greatest prime is arbitrarily large. More explicitly, the gap for every limiting profile is greater than \(0.0003992\); otherwise a subsequence violating the weaker eventual gap \(3/10000\) would have a limiting profile violating the certificate.

Since \(\log I(N)\le\sum_{r\mid N} 1/r+O(1/x)\), abundance forces the sum of \(W_{\rm even}\) and the odd-height **tail** reciprocal mass above \(x^b\) to be at least \(2/10000\) for all sufficiently large \(x\). In that tail each prime contributes at most \(x^{-b}\). This proves the alternative and, by multiplying those distinct bases, the asserted size bound. It converts a greatest-prime restriction into a requirement on how many primes must lie beyond the cut, without any cutoff assumption on the rest.

The other branch also demands many primes. Along any sequence with \(W_{\rm even}\ge c\) and \(x\to\infty\), if \(k_{\rm even}\) denotes its number of even-height bases then
\[
 \liminf \frac{\log k_{\rm even}}{\log x}\ge e^c.
\]
If \(k_{\rm even}\le x^s\) along a subsequence with \(1\le s<e^c\), choose fixed \(s<t<e^c\). Its even-height mass up to \(x^t\) is at most \(\log t+o(1)\) by ordinary Mertens over all primes, and the rest is at most \(x^{s-t}\). This contradicts \(W_{\rm even}\ge c\). The same proof excludes \(s<1\) by using \(s=1\). In particular this alternative entails a large number of squared prime factors, not merely one even exponent.

## An exact terminal congruence with growing modulus

For each odd height \(a\), the divisor sum \(1+r+\cdots+r^a\) is even. Multiplicativity gives \(2^{k_{\rm odd}}\mid \sigma(N)=2N+E\), and hence the displayed divisibility by \(2^{k_{\rm odd}-1}\). This is not another fixed-modulus test: the exponent of two in the necessary modulus is at least \(c x^b-1\) in the odd-rich branch.

For \(E=6\), write \(N=Hq^a\) with \(q\nmid H\) and \(a\) odd. Fix \(H\) and \(a\); the count \(k_{\rm odd}\) then depends only on the heights in \(H\) and this added odd height. With \(M=2^{k_{\rm odd}-1}\) the necessary residue for \(q\) is
\[
 q\equiv (-3H^{-1})^e\pmod M,\qquad ae\equiv1\pmod M .
\]
The inverse \(H^{-1}\) exists since \(H\) is odd. The odd exponent \(a\) acts bijectively on the units modulo \(M\), since their group exponent divides \(M\), verifying both necessity and uniqueness of this residue. In any fixed polynomial base range \(q\le x^B\), eventually \(M>x^B\), so a **given** prefix and odd height leave at most one terminal prime base. This does not say that this base fails the equation, and an unrestricted search through prefixes and heights remains open. In the squarefree case \(a=1\); for a deficient prefix \(H\) a fresh terminal prime also has to lie below \(\sigma(H)/(2H-\sigma(H))\) to cross abundance. One can compare the residue directly to that strict cutoff.

The [finite exact illustration](check-exact-window.py) reuses the known R246 prefix. A terminal prime attains excess **congruent** to six modulo 202, but the least residue of the exact \(E=6\) condition modulo \(2^{1298}\) exceeds the positive-excess cutoff for this prefix. This is a reproducible one-prefix illustration, not a count of possible prefixes or an independent new exclusion in the original unrestricted problem.

## Exact terminal arithmetic also fixes the height

For a *specified* odd prefix \(H\), put \(S=\sigma(H)\). At any positive exact excess \(E=2d\), if \(N=Hq^a\) with \(q\) odd and not dividing \(H\), the geometric divisor sum gives the **exact** equation
\[
 (qS-2H(q-1))q^a=S+E(q-1).
\]
The coefficient on the left is positive in a solution and is a unit modulo \(q\), since it is \(2H\bmod q\). Therefore
\[
 q\mid S-E,\qquad
 a=v_q\big(S+E(q-1)\big).
\]
This is an exact height, not just a height bound. For a specified \(H,q,E\), one computes that valuation, requires it to be positive, and checks the displayed equation. The check is equivalent to the original divisor-sum equality. If \(q\nmid E\) and \(a\ge2\), then \(v_q(S-E)=1\), because \(S-E\equiv-Eq\pmod{q^2}\). Conversely \(q^2\mid S-E\) and \(q\nmid E\) force \(a=1\) in any solution (also when \(S=E\)).

For odd \(a\) and even \(S\), factor \(q+1\) from \(\sigma(q^a)\) and use \(q^a\equiv-1\pmod{q+1}\) in \((S/2)\sigma(q^a)=Hq^a+d\). This gives the simultaneous neighbor divisor test \(q+1\mid H-d\). In particular, for odd-height completions of a given \(H\) with \(4\mid S\) and odd \(d\), one can enumerate adjacent factor pairs from \(S-E\) and \(H-d\) where the respective integers are nonzero. Indeed \(S=E\) is impossible in that subcase by parity, and \(H=d\) is impossible by the exact valuation below. This returns a finite set for that specified \(H\), even without prescribing the terminal height. It does not bound the universe of prefixes.

There is a sharper 2-adic test in the same subcase. LTE for odd \(a\) gives \(v_2(\sigma(q^a))=v_2(q+1)+v_2(a+1)-1\). The exact equation implies
\[
 v_2(Hq^a+d)=v_2(S)+v_2(q+1)+v_2(a+1)-2>v_2(q+1).
\]
But \(v_2(H(q^a+1))=v_2(q+1)\), so the difference forces
\[
 v_2(H-d)=v_2(q+1),\qquad
 m:=v_2(S)+v_2(H-d)+v_2(a+1)-2=v_2(Hq^a+d).
\]
In particular \(H\ne d\). For a specified \(H,a\), the condition \(Hq^a+d\equiv2^m\pmod{2^{m+1}}\) fixes a single residue for \(q\), again by the odd-power bijection on units. This uses the exact exponent of two and usually strengthens the crude rank modulus. The identities complement each other: the exact q-adic height is fixed after choosing a base, while the exact 2-adic condition fixes a terminal residue after choosing a height. Neither gives a contradiction for every prefix.

The [literal replay](check-exact-window.out) includes the known six-excess semiperfect number 8925 and a separate odd-height-three abundant example. These are controls for the signs, equality and valuation conditions, not claimed witnesses.

Director's derivations and exact checks; see the [Team Nonexistence audit](exact-modulus-audit.md) for the rank alternative, group exponent, and terminal algebra.
