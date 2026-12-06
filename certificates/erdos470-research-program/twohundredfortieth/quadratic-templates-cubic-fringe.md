# A cubic excess fringe from disjoint reuse of quadratic templates

The [distribution-free shell theorem](../twohundredthirtyeighth/distribution-free-dense-shell.md) used several successive amplifications. Each one raised the degree of the ground coins. Here we reuse a single template at many **disjoint** prime scales. This holds all ground coins to degree at most two, while extending their ordinary interval past the value of any degree-two coin needed for grade completion.

## Improved bounded-spread restriction

Fix an odd deficient \(H\) (including \(H=1\)) and a constant \(B\ge1\). Suppose that \(N=HP\) is odd abundant, \((H,P)=1\), its exterior prime bases have minimum \(p\) and maximum \(q_*\le p^B\), and \(N/q_*\) is deficient. All exterior exponents are arbitrary positive integers. For sufficiently large \(p\), a weird \(N\) in this class must satisfy
\[
 0<E=\sigma(N)-2N=O_{H,B}\bigl(q_*^3\log p\log\log p\bigr).
\]
An entirely combinatorial anchor estimate, without a prime-count upper bound in short intervals, gives \(O_{H,B}(q_*^3(\log p)^2\log\log p)\). Both replace the previous quartic exponent by a cubic exponent up to logarithms. In particular, for a least odd weird number in this spread range one can take \(H=1\), since every proper divisor of a least weird number must be deficient.

## A rich shell follows from bounded spread

Writing \(I(A)=\sigma(A)/A\), abundance implies
\[
 0<\log(2/I(H))<\log I(P)\le2\sum_{r\mid P}1/r.
\]
The prime range is covered by \(O_B(\log p)\) dyadic shells. Thus one shell \([x,2x)\) with \(p\le x\le q_*\) contains \(n\gg_{H,B} x/\log p\) distinct bases of \(P\). Let \(S\) be those bases and take \(P_0\) to be the product of their **actual full powers** in \(P\). No progression assumption is made anywhere on \(S\).

## Weighted repeated gaps and a reusable template

Pair adjacent members of \(S\) disjointly. Their total numerical gap is \(O(x)\), so \(\gg n\) pairs have gap \(\le O(x/n)\). Set \(D=2+x/n\). If \(m_d\) is the retained multiplicity of an integer gap \(d\), then \(\sum m_d\gg n\), and \(\sum_{d\le O(D)}1/d\ll\log D\). Some gap therefore has \(d m_d\gg n/\log D\). From this gap reserve two disjoint groups, each with \(L\asymp m_d\) pairs and a sufficiently small fixed proportionality constant. They consume at most a quarter of the support. In particular
\[
 d=O(D),\qquad dL\gg n/\log D,\qquad L\gg n^2/(x\log D).
\]
Taking exactly one prime of each pair gives a step-\(d\) interval of normalized span \(L\). Use the first group for the bare ground set. The second is a **template** \(G\) of \(2L\) prime coins, with lattice interval \(A+d[0,L]\). The template primes are not offered as bare coins.

In each amplification, find two still unused anchor primes \(u<v\) in a bin of length \(L\) within the shell, with \(\delta=v-u\le L\). If at least half of \(S\) is still available, a densest bin has \(\gg nL/x\) primes, and its endpoints have separation \(\delta\gg nL/x\) by integer spacing. For the improved estimate, the interval from the first to the last prime of that bin contains these same primes. The Brun–Titchmarsh upper bound at modulus one gives \(O(\delta/\log\delta)\) for this count when \(\delta\) grows. Since \(nL/x\gg_{H,B}x/((\log p)^3\log\log p)\), \(\log\delta\asymp\log x\); hence \(\delta\gg (nL/x)\log x\gg_{H,B} L\). Although this is an upper bound on how many primes can occupy a short interval, it gives the needed **lower** bound on the separation of the actual chosen endpoints. It does not assume equidistribution or a lower bound in any predetermined short interval. [Montgomery–Vaughan, *The large sieve*, Theorem 2](https://doi.org/10.1112/S0025579300004708)

For each \(c\in G\), choose exactly one of \(uc\) and \(vc\). Choosing the \(v\)-positions to represent a value in \(A+d[0,L]\) produces the lattice interval
\[
 u\sum G+\delta A+d\delta[0,L].
\]
Attaching this to the running step-\(d\) interval joins consecutive translates, because the latter always has normalized span at least \(L\ge\delta-1\). It increases the normalized span by \(\delta L\). Every coin is a product of two distinct primes. No earlier scaled row, later scaled row, or bare reserve can collide with it: each of its coins contains exactly one anchor prime from this pair, and all anchor primes are distinct and lie outside both original groups. **The same template is reused as a subset pattern, never as the same divisor coin.**

Repeat until the actual span is at least \(Kx^2\) for any fixed sufficiently large constant \(K\) (for example \(K=10\)). If \(\delta_{\min}\) denotes the certified lower bound for each new anchor gap, this takes at most \(O(x^2/(dL\delta_{\min})+1)\) steps, which is at most a fixed power of \(\log p\). Thus all choices can be made while at least half the original primes remain available; there is no assumption that a chosen bin remains populated after the anchors in it have been used.

Finish the ordinary interval by reserving \(d-1\) further primes of one common class modulo \(d\), a unit since each prime is at least \(x>d\). Pigeonholing among the reserve gives enough such primes, since \(n/d\gg d\). Their prefixes supply all residues with shifts \(O(dx)=o(x^2)\). Removing that much span from the lattice yields an ordinary interval whose width still exceeds \((2x)^2\). The ground set has at most
\[
 O\left(L+d+\frac{x^2}{d\delta_{\min}}\right)
\]
coins. This is \(o(n^2)\), since \(n\gg_{H,B}x/\log p\) and the displayed terms are at most \(x\) times powers of \(\log p\). Its total value is at most \(O(x^3+x^4/(d\delta_{\min}))\). Without the prime-count input, \(d\delta_{\min}\gg(n/x)dL\gg n^2/(x\log D)\). With it, \(d\delta_{\min}\gg_{H,B}dL\gg n/\log D\). The respective mass bounds are therefore \(O_{H,B}(x^3(\log p)^2\log\log p)\) and \(O_{H,B}(x^3\log p\log\log p)\).

## The exact excess and a restriction on any remaining supplier factors

The new ordinary interval already absorbs all unused coins of grades 0–2 in \(P_0\). Then the unused squarefree grade-2 mass is \(\gg n^2x^2\), as only \(o(n^2)\) coins were reserved, so all grade-three coins fit. From that point the two predecessor moves in the [arbitrary-power grade completion](../twohundredthirtyeighth/distribution-free-dense-shell.md) apply unchanged: exchange two included primes for an unsaturated base at high support, or a fixed degree-three divisor for two absent primes at low support. No seed coin has grade above two. Completing all proper divisors gives a proper center \([g,s_0-g]\) with \(g\) at most the seed mass plus one and \(s_0=\sigma(P_0)-P_0\gg P_0n/x\).

The width is far larger than \(q_*g\) by \(P_0\ge x^n\) and \(q_*\le x^B\), so the [optional prime-power fold](../twohundredthirtyfifth/thinned-progression-crossings.md) attaches all other exterior factors. Every resulting coin retains a proper \(P_0\) part. The attained upper endpoint is \(\gg Pn/x\), greater than \(E\) because \(E/P<2H/q_*\) and \(q_*\ge x\). Thus \(E\ge g\) gives exact semiperfection and any weird crossing has \(E<g\). Since \(x\le q_*\), this proves the improved restriction.

In particular the sum of exterior valuations in \(\gcd(N,\sigma(N))=\gcd(N,E)\) is at most \(\lfloor3B\rfloor\) for a weird candidate in the promised large-\(p\) range, counted **with multiplicity**, since each exterior factor is at least \(p\) and \(E\ll p^{3B}\log p\log\log p\). This is a necessary upper bound on such supplier factors, not a claim that any are forced. The earlier supplier-free control remains relevant: a new proof must close the cubic fringe without assuming a positive internal supply merely from primitive abundance. Nothing here settles arbitrary prime spread or the low fringe.

Director's construction; the first-abundance specialist independently checked template disjointness, weighted bounds and both variants of the fringe. See the [written audit](degree-two-audit.md) and [literal finite reconstruction](check-quadratic-template.out), which does not claim an effective asymptotic onset.
