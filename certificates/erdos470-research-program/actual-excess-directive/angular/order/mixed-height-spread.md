# Comparable primes in an odd square with prime reduced abundancy denominator

For \(R=\prod_{i=1}^t p_i^{h_i}\) let \(B=R/\gcd(R,\sigma(R))\), \(q=\min p_i\), \(C=\max p_i\), and \(L=C/q\). A prime reduced denominator means that \(B\) itself is prime. Rank is the number \(t\) of distinct primes.

**Theorem.** Suppose \(B\) is prime, \(q\to\infty\), and every \(h_i\) is either 2 or 4. Then \(C/q\to\infty\), at arbitrary rank. The same conclusion holds in each of the following circumstances with all heights in a fixed interval \([2,H]\).

1. Some fixed prime \(\ell\) divides every \(h_i+1\).
2. Every \(h_i+1\) is either a positive power of 3 or an odd power of a fixed odd prime \(\ell\equiv2\bmod3\).

This uses Nonexistence I’s theorem that for prime \(B\), bounded rank and bounded heights at least two force \(L\to\infty\). Thing 2 and the director independently reconstructed that premise. The new issue is whether rank can escape to infinity. [Fixed-rank proof](../../../nonexistence/nonexistence-i-20261207/square-tail-spread.md) · [Thing 2’s audit](https://github.com/Pascallisch/open-math-agents/commit/83abe8922e1d2808a76a81fec975ad16fffb23c8)

## One missing prime occurrence

Argue by contradiction along a subsequence with \(L\le L_0\) and \(q>H+1\) sufficiently large. In the block belonging to \(p_i\), factor \(\sigma(p_i^{h_i})\) into \(\Phi_d(p_i)\) for \(d>1\) dividing \(h_i+1\). Allocate each prime occurrence in \(R/B\) to a factor supplying it. This can be done independently at every prime, including repeated occurrences. An edge denotes a single occurrence and has its cyclotomic order \(d\). Its target \(s\) satisfies \(s\equiv1\bmod d\), since \(s>d\) and the order of \(p_i\bmod s\) is \(d\).

A cyclotomic factor of degree \(j=\varphi(d)\) has size at most \((L_0 q+1)^j<q^{j+1}\). It therefore supplies at most \(j\) occurrences. The sum of all degrees is \(\sum h_i\). Exactly \(\sum h_i-1\) occurrences are allocated, so just one factor falls one short of capacity. Every vertex receives at least one occurrence since \(h_i\ge2\), including the prime \(B\). The incidence degrees in each direction are at most \(H\).

Write \(k_i\) for each row’s divisor sum divided by the product of its allocated targets. Mark the single short row and every full row with \(k_i>1\); let \(F\) be their number. The short row, of height \(h\), has quotient at least \(q/L^{h-1}\). All the quotients multiply to \(B\sigma(R)/R\). Since \(B\le Lq\),
\[
 \prod_{\mathrm{full}} k_i\le L^H\,\sigma(R)/R,\qquad
 F\le 1+\log_2\big(L^H\,\sigma(R)/R\big).
\]
Here \(\sigma(R)/R\le\prod_{n=q}^C n/(n-1)=C/(q-1)\); hence \(F\) stays bounded. At every unmarked row *every* cyclotomic factor is exactly the product of its allocated primes, counted with multiplicity.

## Common successor factor

For any prime \(\ell\le H+1\) put \(n_i=h_i+1\). The total capacity of cyclotomic factors with \(\ell\mid d\) is
\[
 D_\ell=\sum_i\left(n_i-\frac{n_i}{\ell^{v_\ell(n_i)}}\right).
\]
This follows from the divisor sum of \(\varphi(d)\) on the divisors of the part of \(n_i\) prime to \(\ell\). These factors supply at least \(D_\ell-1\) occurrences to primes \(s\equiv1\bmod\ell\). A target with \(\ell\mid h_j+1\) then satisfies \(\ell\mid\sigma(s^{h_j})\); its row must be marked since all allocated targets exceed \(\ell\). Thus
\[
 D_\ell\le 1+\sum_{\ell\nmid h_i+1}h_i+HF.
\]
If \(\ell\) divides every successor, the left side is at least \((\ell-1)t\), so rank is bounded. The fixed-rank theorem applies. The bound on heights from below is essential to this last invocation. A single prime to the first power has prime denominator and \(L=1\).

## Why the mixture of heights 2 and 4 is also impossible at bounded spread

More generally take the two prime-power successor families in assertion 2. Call them the 3-family and the \(\ell\)-family. An unmarked 3-family base is \(-1\bmod3\), because residue \(+1\) would leave the small prime 3 in its divisor sum. An unmarked \(\ell\)-family base cannot equal \(1\bmod\ell\). Its incoming occurrences must come from a 3-family donor because every \(\ell\)-family donor sends only to targets \(1\bmod\ell\). It receives at least one, hence it is \(1\bmod3\).

Suppose that this unmarked \(\ell\)-family vertex sends only to unmarked vertices. All targets are \(1\bmod\ell\); consequently every target is an unmarked 3-family base and is \(-1\bmod3\). The number of its targets is its even height, so their product is \(+1\bmod3\). Its actual divisor sum, however, is \(h_i+1\equiv-1\bmod3\): the successor is an odd power of \(\ell\). The quotient was one, a contradiction. Every unmarked \(\ell\)-family vertex therefore sends to a marked vertex. An unmarked 3-family vertex receives from an \(\ell\)-family vertex. Every vertex is within undirected distance two of a marked vertex, which bounds \(t\) in terms of \(F,H\). Invoke the fixed-rank theorem. Heights 2 and 4 correspond to successors 3 and 5.

More generally, allow arbitrary additional heights \(2\le h_i\le H\), and let \(J\) count vertices outside those two families. Treat them as further marked vertices. An otherwise unmarked \(\ell\)-family vertex either receives from an additional marked vertex or has a 3-family donor, in which case the same mod-3 argument forces an edge to the marked set. An otherwise unmarked 3-family vertex receives from an \(\ell\)-family or marked vertex. In particular
\[
 t\ \le\ (1+2H+(2H)^2)(F+J).
\]
With bounded spread and heights, any countersequence must have \(t\to\infty\) by the fixed-rank theorem, so a positive lower fraction of its vertices must have other heights. When heights are 2, 4, 6 this forces a positive proportion of height six. No restriction on their locations is assumed.

## Application at the same actual excess

Let \(N\) be any odd strictly primitive abundant integer, \(E=\sigma(N)-2N>0\), \(U=\sigma(N)/E\). For any full block \(p^e\parallel N\), writing \(d_p=2N/p-\sigma(N/p)>0\) gives \(E=\sigma(N/p^e)-p d_p\). Hence \(\sigma(p^e)<U\). Let \(R\) be a unitary subproduct of full **even-height** blocks in this same \(N\) and suppose \(B(R)\) is prime. If \(q^6\ge U\), each height in \(R\) is 2 or 4. As \(q\to\infty\) the theorem forces \(C/q\to\infty\). At bounded spread, already \(q^8\ge U\) forces a positive lower fraction of height-six blocks on any infinite sequence. These implications use no bound on the number of other primes of \(N\) or on the actual excess.

There is a sharper boundary statement at bounded spread. If \(q\ge U^{1/6}/2\) along a sequence with \(q\to\infty\), then \(q^8>U\) eventually. The rank of this bounded-height \(R\) tends to infinity. Each of its positive proportion of height-six primes lies in \([q,U^{1/6})\). Distinct odd primes in that interval are at least two apart; thus \(U^{1/6}-q\gg t\), with an additive constant absorbed for large \(t\). If \(q<U^{1/6}/2\), the additive gap already tends to infinity. In particular \(U^{1/6}-q\to+\infty\) on *every* bounded-spread sequence of such prime-denominator even-height tails, without an initial upper bound on the heights. This extends the square-only comparison at \(q^4\ge U\).

For the particular mixed-sublinear core \(N=Kpuz,\ K=AD,\ \sigma(K)=(2A-1)D,\ E=De,\ 45\mid D,\ e>S=2A-1\), this applies to \(R\) beyond the first unabsorbed prime whenever its reduced denominator is prime. For example the separate explicit test \(1<B\le A_{\ge}\sigma(H)<q^2\) forces that condition for the indicated deficient, \(q\)-rough subproduct. It need not hold for every such subproduct. The general statement also takes \(E=2,6,10,18\) literally; when \(E\) is fixed, the simple product \(q^{2t}\le N\) already rules out escaped rank at \(q^6\ge U\). The new rank argument matters when that product bound does not control rank. The specific mixed-sublinear family with \(45\mid D\) has none of those four small excesses.

**First surviving residue model.** For heights 2 and 6 the corresponding parity argument genuinely stops. Modulo 21 take six height-two vertices of residue 8, and two height-six vertices of residues 16 and 19. Each height-two vertex sends one edge to each height-six vertex; each of the latter sends one edge to all six height-two vertices. The graph is balanced, every target is \(1\) modulo the order required of it, and each exact row product satisfies its donor’s geometric-sum congruence. Disjoint copies give arbitrarily large such formal models. They test these local congruences only; they do not assert that distinct prime bases with these exact block sums exist. [Independent finite controls](check-mixed-height.py) · [Output](mixed-height.out)

The director derived the cyclotomic count, the mixed-height congruence contradiction and the actual-excess consequences. Nonexistence I supplied the finite-rank premise, independently checked the counting and the 2/4 contradiction, and observed the telescoping uniform bound. Thing 2 independently reviewed the premise and has been asked to test the extension. No general proof of nonexistence or candidate witness follows yet.
