# A simultaneous exact-order sieve for composite exponent successors

Fix a nonzero odd integer \(E\), and consider odd solutions of \(\sigma(N)=2N+E\), without restriction on rank or heights. If \(p^a\parallel N\), call \(a+1\) its exponent successor. The [previous growing-order mass result](../hundredfortieth/fixed-excess-growing-mass.md) tests one prime divisor of the successor at a time. [Dot's fixed-menu argument](../twohundredsixtysecond/incoming/dot/INTAKE.md) for polynomial cores makes simultaneous contributions from different **exact** orders. Here the fixed odd-excess field allows those contributions uniformly for growing orders.

1. Given any fixed \(0<\epsilon<1/2\), the prime bases \(p\in[X,2X)\) that can occur with a composite successor \(a+1\le A\), uniformly for \(2\le A\le (\log X)^{3/2}\), number at most
   \[
   O_{E,\epsilon}\left(X\left[\frac A{(\log X)^{5/2-\epsilon}}+\frac{\sqrt A}{(\log X)^{2-\epsilon}}\right]\right).
   \]
2. For fixed \(0<\eta<1\), the union of primes that occur with a composite successor at most \((\log p)^{3/2-\eta}\) has reciprocal tail \(O_{E,\eta}((\log Q)^{-c})\) beyond \(Q\), for some \(c=c(\eta)>0\). Thus on a rough continuation of a fixed deficient unitary core these composite small successors provide negligible log abundancy.
3. Fix a deficient unitary core \(Z\) and \(E>0\) odd. If **every** block of the cofactor \(B=N/Z\) has composite successor and its least prime \(q\) tends to infinity, then for every \(0<\eta<1\),
   \[
   \log B\gg_{E,Z,\eta} q^{2/I(Z)}(\log q)^{3/2-\eta}.
   \]
   This improves the previous logarithmic factor for the composite-successor tail only. It does not exclude prime successors, larger composite successors, or the original problem.

## The forbidden output classes

Odd \(E\) forces \(\sigma(N)\) odd, so odd \(N\) is square. For an odd prime \(\ell\nmid 2E\) dividing \(\sigma(N)\), the identity implies \(4N\equiv-2E\pmod\ell\); this is a nonzero square on the left. Therefore \(\ell\) cannot be inert in the fixed quadratic field with character \(\chi=(-2E/\cdot)\). The square class of \(-2E\) has odd 2-adic valuation. Its primitive quadratic conductor \(f\) has a nontrivial even part. For every odd \(m\), among reduced residue classes over 1 modulo \(m\) in modulus \(\operatorname{lcm}(f,m)\), exactly half have negative character. One can change just the even unit class by a multiplier with negative even character, without changing any odd congruence.

If \(m>1\) divides \(a+1\), then \(\Phi_m(p)\) divides \(\sigma(p^a)\). For an allowed auxiliary prime \(\ell\equiv1\pmod m\) with \(\chi(\ell)=-1\), all \(\varphi(m)\) classes of exact order \(m\) are forbidden to \(p\). For distinct orders these classes are disjoint at every common auxiliary prime. This allows their full contributions to be added.

## Uniform finite menus of growing exact orders

Let \(W\) consist of \(J\) distinct odd orders \(m>1\), each at most \((\log X)^B\), with \(J,B\) fixed. Restrict to prime bases on which all these orders divide the same successor. Fix \(0<\lambda<1\), put \(t_0=\exp((\log X)^\lambda)\), and sieve at primes up to \(y=X^{\xi}\) for a sufficiently small fixed \(\xi>0\). Forbid the zero class throughout, and additionally for \(\ell>t_0\) forbid the allowed exact-order classes just described. For large \(X\), each local omitted proportion \(g(\ell)\) is strictly less than one, since the extra number of classes is at most \(J(\log X)^B\ll t_0\).

For every menu order \(m\), Siegel–Walfisz is uniform over \(t\ge t_0\) because \(\operatorname{lcm}(f,m)\ll_f(\log t)^{B/\lambda}\). The number of relevant progressions in that modulus is bounded in terms of \(f\) alone. Partial summation gives
\[
\varphi(m)\sum_{t_0<\ell\le y\atop \ell\equiv1\bmod m,\ \chi(\ell)=-1}
\frac1\ell
=\frac12(\log\log y-\log\log t_0)+O_{E,B,\lambda}(1).
\]
For clarity, a per-progression error \(O(t/(\log t)^A)\) after multiplication by \(\varphi(m)\le(\log X)^B\), including the integral in partial summation, is bounded by choosing \(A>1+(B+1)/\lambda\). The fixed exempt primes do not affect this estimate. Together with Mertens and disjoint exact orders,
\[
\sum_{\ell\le y}g(\ell)=\left(1+\frac{J(1-\lambda)}2\right)\log\log X+O_{E,B,J,\lambda}(1).
\]
The corresponding weighted logarithmic sum is \(\sum_{\ell\le y}g(\ell)\log\ell\ll_J\log y\). The ordinary prime contribution is standard. For each extra order, \(t_0>m^2\) and Brun–Titchmarsh gives \(\pi(t;m,1)\ll t/(\varphi(m)\log t)\) for \(t\ge t_0\); partial summation after multiplying by \(\varphi(m)\) gives \(O(\log y)\).

For the upper sieve use the [R259 Selberg diagonalization](../twohundredfiftyninth/polynomial-core-output-sieve.md) with level \(D=X^{1/12}\). Here forbidden sets actually use classes mod \(\ell\), so counting CRT intersections of squarefree modulus \(d\) gives error at most \(d\) (even the older \(d^2\) error suffices). Weights have absolute value at most one. Retain half the finite Euler mass below \(D\) by the same Markov bound on the logarithm of the squarefree index, choosing \(\xi\) small in terms of fixed \(J\). Thus the sifted number in \([X,2X)\) is
\[
O_{E,B,J,\lambda}\left(\frac{X}{(\log X)^{1+J(1-\lambda)/2}}\right).
\]
All constants are uniform over choices of the actual menu orders, not over a growing number of orders or a varying \(E\). The [finite CRT and order controls](check-composite-orders.py) check the two local assertions only.

## Forming menus from small composite successors

For a composite successor with two distinct prime factors \(u,v\), choose the three orders \(u,v,uv\). Their product label \(uv\) is at most \(A\), and there are at most \(A\) unordered choices. For a sole prime divisor with power at least two, take \(u,u^2\) and union over at most \(\sqrt A\) bases \(u\). No assumption about the other factors or heights is needed in either case. Choose \(\lambda\) small enough in the uniform lemma so that the respective denominator powers are at least \(5/2-\epsilon\) and \(2-\epsilon\). This proves (1). On dyadic shells choose \(A\) comparable to \((\log X)^{3/2-\eta}\). Taking \(\epsilon<\min(\eta/2,1/8)\) gives an exponent strictly greater than one in both terms. Summing the reciprocal mass over shells gives (2). The same conclusion applies when any selected pair of different prime divisors has product in that range, or when a prime square divisor gives the indicated menu.

More generally, fix positive integers \(e_i\) and fixed positive bounds \(\eta_i\). For a divisor \(L=\prod_i u_i^{e_i}\mid a+1\) with distinct odd primes \(u_i\le(\log p)^{\eta_i}\), take every nontrivial divisor of \(L\) as an exact order. The reciprocal tail converges whenever
\[
\sum_i\eta_i < \frac{\prod_i(e_i+1)-1}{2}.
\]
The fixed number on the right is the menu size divided by two. The union bound only counts choices of the distinct bases \(u_i\), not all the possible numerical values of \(L\). For instance a square prime divisor permits its base up to \((\log p)^{1-\eta}\), while three distinct prime divisors can each run up to \((\log p)^{7/6-\eta}\). These conclusions also apply to appropriate fixed-character output constraints with an even conductor, without asserting that every even excess imposes such a constraint.

## Transfer to the height beyond a fixed core

Let \(\gamma=2/I(Z)>1\) and put \(X_0=e^{-4}q^\gamma\). Since \(I(B)>\gamma\) and \(\log I(p^a)\le1/(p-1)\), the actual reciprocal mass from \(B\) is at least \((1-1/q)\log\gamma\). Quantitative prime Mertens gives at most
\[
\log\gamma-\frac{4}{\gamma\log q}+O_Z((\log q)^{-2})
\]
from all primes in \([q,X_0)\) for sufficiently large \(q\). Thus at least \(1/\log q\) remains at \(p\ge X_0\).

On \([X_0 2^j,X_0 2^{j+1})\) set \(A_j=(\log q)^{3/2-\eta}2^{-j/2}\). If \(A_j>2\), every low block \(a<A_j\) in the composite-successor lane has successor at most \(2A_j\). Applying (1), and summing the two geometric series, their combined reciprocal mass is
\[
\ll_{E,\eta} \frac{(\log q)^{3/2-\eta}}{(\log q)^{5/2-\epsilon}}
+\frac{(\log q)^{3/4-\eta/2}}{(\log q)^{2-\epsilon}}
=o(1/\log q).
\]
When \(A_j\le2\) there is no low block since all exponents of the odd square are even and positive. Each remaining prime in a shell has
\[
a p\log p\ge A_j X_0 2^j\log X_0\ge
(\log q)^{3/2-\eta}X_0\log X_0.
\]
Multiply by \(1/p\) and sum over the surviving reciprocal mass to obtain the height bound (3). This is the earlier fixed-core transfer with the new simultaneous-order mass estimate, not a general exclusion of fixed odd excess.

Director's uniform simultaneous-order argument and height transfer, using the prior growing-order estimates and Dot's fixed-menu exact-order insight. [Team Nonexistence independently audited](composite-successor-order-audit.md) the uniformity, CRT independence, menu counts and sharper restart-window estimates.
