# An elementary successor menu at every input prime

Let \(U\) be an odd square, \(\mathcal E\) a specified finite set of allowed output primes, and \(T\) the set of prime divisors of \(\sigma(U)\) outside \(\mathcal E\). Put \(t=|T|\), \(M=\max(\mathcal E\cup\{2\})\), and
\[
L=\max\bigl(\{2\}\cup\{\operatorname{oddpart}(\ell-1):\ell\in\mathcal E\}\bigr).
\]
For a block \(p^e\parallel U\), set \(n=e+1\), odd. There is **no lower bound on** \(p\) in this note.

An odd divisor \(d>1\) of \(n\) not dividing \(\ell-1\) for any \(\ell\in\mathcal E\) must use a primitive output in \(T\) by the [stripped-layer theorem](../hundredfiftyninth/odd-output-layer-budget.md). At a fixed \(p\), distinct labels require distinct output primes because their multiplicative orders differ. Thus there are at most \(t\) such labels. In particular:
\[
\#\{d\mid n : d>L\}\le t.
\]
If \(\Lambda=\operatorname{lcm}(\{\operatorname{oddpart}(\ell-1):\ell\in\mathcal E\}\cup\{1\})\), another immediate necessary test is
\[
\tau(n)-\tau(\gcd(n,\Lambda))\le t.
\]
The exact test against the union of actual divisor menus can be stricter than the lcm test. Neither is a sufficiency assertion. Across input bases the same primitive output can recur, but every use consumes an actual copy in the valuation of \(\sigma(U)\).

## Consequences when the successor itself is large

Write \(n=ab\) with \(a\) supported on primes at most \(L\), \(b\) on primes greater than \(L\). Every divisor with nontrivial \(b\)-part is greater than \(L\), so
\[
\tau(a)(\tau(b)-1)\le t.
\]
Also \(a\le L^{t+1}\): if \(a>L^{t+1}\), it has more than \(t+1\) prime factors counted with multiplicity, and deleting up to \(t\) of them one at a time gives \(t+1\) distinct divisors greater than \(L\).

If \(n>L^{t+1}\), then \(\Omega(n)\le t\), where \(\Omega\) counts prime factors with multiplicity. Otherwise, putting \(s=\Omega(n)\ge t+1\), the product of the largest \(s-t\) of these factors is at least \(n^{(s-t)/s}\ge n^{1/(t+1)}>L\). Appending each of the remaining \(t\) factors gives \(t+1\) distinct divisors greater than \(L\), a contradiction. In this large case \(a\le L^t\).

Thus with one outside output, every \(n>L^2\) is prime. With two outside outputs and \(n>L^3\), the only shapes are a prime \(q>L\), a square \(q^2\) with \(q>L\), or \(b_0 q\) with \(q>L\) and \(b_0\le L\) both prime. In the last case the label \(b_0\) must actually divide \(\ell-1\) for at least one fixed output, since \(q,b_0q\) already consume both outside slots. A ceiling on the allowed size of the input prime is not needed for these conclusions, unlike the [previous effective input cutoff](../hundredsixtieth/fixed-output-flexible-input.md).

The strict threshold is real: for \(U=3^8\) and \(\mathcal E=\{13\}\), the exact output is \(13\cdot757\), with both factors prime. There is one outside prime, \(L=3\), and the composite successor \(9\) equals \(L^2\).

Director derivation and finite-lattice refinement, independently checked by Team Nonexistence. [Independent proof and edge cases](elementary-output-count-audit.md) · [Exact controls](check-successor-menu.py)
