# Exact odd-prime valuation spectra at a fixed terminal product residue

Fix an odd prime \(\ell\), put \(G=\mathbb F_\ell^\times\) and \(L=\ell-1\). Let \(R=\prod_i p_i^{e_i}\), with fixed positive exponents and variable distinct odd primes \(p_i\ne\ell\). For any prescribed unit residue \(R\equiv r\pmod\ell\), the rules below give **exactly** the possible values of \(v_\ell(\sigma(R))\). They hold for arbitrary length and exponent heights. They describe the residue/valuation data only, not the solutions of the full divisor-sum equation.

## Single block and exact assembly

For one exponent \(e\), put \(m=e+1\), \(k=v_\ell(m)\), \(g=(e,L)\). An output \(y=p^e\bmod\ell\) is possible only in the subgroup \(G^g\). For any output in that subgroup the exact admissible valuation sets are:

| Output \(y\) | If \(g=1\) | If \(g>1\) |
|---|---|---|
| \(1\) | \(\{k\}\) | \(\{0,k\}\) |
| \(y\ne1\) and \(y^m=1\) | \(\{k+1,k+2,\ldots\}\) | \(\{0\}\cup\{k+1,k+2,\ldots\}\) |
| \(y^m\ne1\) | \(\{0\}\) | \(\{0\}\) |

To prove the table, write \(x=p\bmod\ell\). For \(x=1\), LTE gives \(v_\ell(\sigma(p^e))=k\). For \(x\ne1\) and \(x^m\ne1\), the geometric sum is a unit. Otherwise put \(d=\operatorname{ord}(x)>1\), a divisor of \(m\) coprime to \(\ell\). The valuation is \(k+v_\ell(p^d-1)\), since \(p-1\) is a unit. The root of \(z^d-1\) at \(x\) is simple, hence by lifting it one can prescribe any positive value of \(v_\ell(p^d-1)\), with the next base-\(\ell\) digit chosen off the unique root lift. Dirichlet's theorem on primes in arithmetic progressions then gives infinitely many actual primes for each such choice. For given \(y=x^e\), the condition \(x^m=1\) forces \(x=y^{-1}\), and that preimage exists precisely when \(y^m=1\). All other preimages, if any, have valuation zero. There are exactly \(g\) preimages for feasible \(y\).

Multiply the output residues and add the valuations from the table, taking the union over residue tuples with product \(r\). This is the exact spectrum. It can be computed by a finite product convolution in \(G\). A set of valuations is represented by finitely many isolated points and at most one terminal ray; adding sets and taking finite unions preserves that form. To see that this local classification is sharp for any finite collection of odd moduli, take a residue lift with the specified valuation at each prime and each input position. Combine each position's conditions by the Chinese remainder theorem and choose the actual input primes in those arithmetic progressions. They may be taken increasing and outside any finite forbidden set. Exact size, abundancy and the original divisor-sum equation are **not** enforced by that realization.

## The minimum without a full convolution

For the blocks with \(g>1\), every feasible output has minimum zero. Let \(B\) be the subgroup product of their image subgroups \(G^g\) (the trivial group when none). The remaining blocks have \(g=1\). For each let \(H_i=\{y:y^{m_i}=1\}\). Call those with \(H_i=G\) full and all others proper. Full blocks contribute a baseline \(K_0=\sum_{H_i=G} k_i\); all can be set to identity, and when there is at least one, a single additional unit realizes any nonidentity full-block product.

Subtract \(K_0\) from the target minimum. For a proper block its zero-cost outputs are \(G\setminus H_i\), together with \(1\) if \(k_i=0\). Each has size at least \(L/2\).

* With no proper blocks the remaining cost is zero on \(B\) and one off \(B\) if a full block exists. Off \(B\) is infeasible if no full block exists.
* With one proper block, minimize its single-block cost over \(y\in rB\), and cap the minimum at one if there is a full block. The cap works by choosing a zero-cost proper residue and letting a full block supply the required correction.
* With at least two proper blocks, if any zero-cost set has size greater than \(L/2\), its product with another such set of size at least \(L/2\) is all of \(G\): for each target residue the two relevant translates intersect. The remaining cost is zero for every target.
* Otherwise all proper \(H_i\) are the unique index-two subgroup and all these \(k_i\ge1\). With \(u\ge2\) such blocks, the zero-cost proper product is the index-two coset of sign \((-1)^u\). Multiplying by \(B\) gives the whole group if \(B\) contains an element outside the index-two subgroup. When it does not, the other coset costs \(\min_i k_i\) over the proper blocks, capped at one if a full block exists. Indeed one proper block may use identity to flip the coset, with at least one other proper block free to supply the exact remaining element. A full block can flip it at cost one. Any flip has to pay at least one of the displayed costs.

Thus a forced product residue often provides **no extra floor** at odd primes. In particular if every exponent is even then every block has \(g>1\). Any feasible product residue then occurs with zero odd-prime valuation, simultaneously for any finite collection of such moduli. This does not assert the product residue is feasible, or that these choices realize a fixed excess.

## A sparse spectrum and an application to the exact equation

If every exponent satisfies \(e_i\equiv-1\pmod L\), the blocks are all full. Put \(K=\sum k_i\). At \(r\ne1\) the spectrum is \(\{K+1,K+2,\ldots\}\), realized through one nonidentity output. At \(r=1\) with one block it is \(\{K\}\). With at least two blocks it is \(\{K\}\cup\{K+2,K+3,\ldots\}\): if not all outputs are identity, at least two must be nonidentity, and an inverse pair realizes the full ray. Thus the missing valuation \(K+1\) is exact even though valuations beyond it are unbounded.

In a normalized equation \(tR-a=s\sigma(R)\) with \(\ell\mid s\), \(\ell\nmid ta\), the residue \(r=a/t\pmod\ell\) is forced. One can prune products by requiring \(v_\ell(tR-a)-v_\ell(s)\) to be in the spectrum. For example the missing value above is a stronger restriction than the minimum floor alone.

One can sometimes force an extra prime even without \(\ell\mid s\). In the all-full case assume \(\ell\nmid ta s\prod_i (e_i+1)\) and \(t\equiv a\pmod\ell\). The all-identity branch would give \(R\equiv1\) and \(\sigma(R)\) a unit, contradicting the exact equation. A nonidentity branch gives \(\ell\mid\sigma(R)\), so the equation then forces \(R\equiv1\). It consequently needs at least two nonidentity blocks, and \(\ell^2\mid\sigma(R)\). For a single block there is no completion at all. More generally the all-identity branch is possible modulo \(\ell\) only if \(t-a\equiv s\prod_i(e_i+1)\). The exact equation may, of course, impose stricter conditions at higher precision.

## When the output prime already divides the deficient core

There is a direct bridge from this local result to the abundance budget. Let \(N=AR\) be odd abundant with \((A,R)=1\), deficient \(A\), \(\delta=2A-\sigma(A)>0\) and exact excess \(E=\sigma(N)-2N\). Let \(M\) be the squarefree product of those primes \(\ell\mid A\) with \(\ell\nmid E\) and \(\ell-1\mid e_i+1\) for **every** tail exponent. For each such \(\ell\), \(\sigma(N)\equiv E\) is a unit, so no tail block may contribute any factor \(\ell\). The full-group table forces each tail prime to be \(1\bmod\ell\) and requires \(\ell\nmid e_i+1\) for all \(i\). Consequently
\[
p_i\equiv1\pmod M,\qquad
E\equiv\sigma(A)\prod_i(e_i+1)\pmod M.
\]
This includes the case \(M=1\). If any \(\ell-1\) and \(\ell\) both divide one block's successor and \(\ell\mid A,\ \ell\nmid E\), that block alone rules out its extension.

As \(M\) and \(p_i\) are odd, the \(i\)-th tail prime in increasing order is at least \(2Mi+1\). Saturating the individual abundance factors and using \(\prod(1-x_i)\ge1-\sum x_i\) gives
\[
\frac{\delta}{2A}<\sum_{i=1}^r\frac1{p_i}<
\frac1{2M}\sum_{i=1}^r \frac1i
\le\frac{1+\log r}{2M}.
\]
In particular \(r>\exp(M\delta/A-1)\). If the exponents are not in one shared successor class, partition them into any collections with shared moduli \(M_j\) formed in the same way, and the upper bound for reciprocal mass is \(\sum_j H_{r_j}/(2M_j)\). This is a conditional abundance obstruction, rather than an assertion that many such output primes necessarily divide the core.

Director residue-cost classification, closed minimum, and equation corollary, independently checked by [Team Nonexistence](odd-prime-valuation-spectrum-audit.md). It complements the earlier [two-adic gate](../twohundredseventysecond/parity-terminal-gate.md) and fixed-order sieve. This is a sharp local theorem, not a general solution. [Exact finite controls](check-odd-valuation-spectrum.py).
