# Low-rank cores are impossible at the largest rank-three D=4 failure

Use the [pinned three-prime terminal](../fiftyfifth/rank-three.md): \(h\) is an odd deficient divisibility-minimal failure of the divisor-gap inequality, \(k\) is a violating divisor with exactly three exterior primes, its least prime is at least 864, and \(h=Ck\) with \(d(C)=4\), \(d(h)=2\), and all exterior primes above \(C\). **Assume that this particular \(k\) is the largest violating divisor of \(h\).** A largest denominator selected from an arbitrary failure need not itself have this rank.

**Results.** The core has at least five distinct primes, so \(h\) has at least eight. More precisely \(225\mid C\), \(7\nmid C\), \(11\mid C\) forces \(v_3(C)=2\) and \(13\nmid C\); if \(13\mid C\), then \(C=26325 U\) with \(U\) coprime to \(3\cdot5\cdot13\), all its exponents even, and at least two primes in \(U\), each at least 389. After establishing \(225\mid C\), these core restrictions are deductions about any odd integer of deficiency four, independent of the exterior denominator and any narrow-width reconstruction. If the quadratic reconstruction is also exact, the remaining exterior exponent masks are only \((1,3,4),(1,3,6),(1,3,3)\), with the residue and shape restrictions below. This is a refinement of a pinned auxiliary inequality, not a statement that an odd weird number necessarily has this form.

## Initial core primes

For a proper divisor \(b\mid C\), the denominator \(h/b\) exceeds \(k\). Complementing divisors as in [the largest-denominator argument](../fiftyseventh/terminal.md), maximality gives \(b-\sum_{d\mid C,d<b}d\le2\); the divisors of \(h\) below such \(b\) all divide \(C\). The first proper nontrivial core divisor is therefore three, and the next is five since its predecessors total four. These divisors are proper because \(C>576\) in the pinned reduction. The valuation \(v_2(\sigma(C))=1\) gives exactly one odd exponent in \(C\), at a prime \(1\pmod4\) and exponent \(1\pmod4\). Hence the exponent at three is even. Since \(3\mid C\) and \(\sigma(C)=2C-4\), the divisor sum is a unit modulo three. The exponent at five must be even too. Thus \(225\mid C\). In fact \(\gcd(C,\sigma(C))=1\), so the unique odd-exponent prime is also \(1\pmod3\), and is not \(-1\pmod5\), by the factor \(p+1\) in its block.

An exponent at seven would be even, yet \(I(3^25^27^2)>2\). If eleven divides \(C\), it also has even exponent, and \(I(3^45^2 11^2)>2\) forces \(v_3(C)=2\); then \(\sigma(9)=13\) excludes thirteen from \(C\).

If thirteen divides \(C\), \(\sigma(9)=13\) instead implies \(v_3(C)\ge4\). The blocks \((3^6,5^2,13)\), \((3^4,5^4,13)\), and \((3^4,5^2,13^2)\) each have product index strictly above two by exact geometric sums. It follows that \(C=26325U\) as stated. The inherited core \(A=26325\) has \(\sigma(A)=52514\) and \(d(A)=136\). Any new prime \(p\) obeys \(I(A)(1+1/p)<2\), hence \(p>52514/136\) and \(p\ge389\). If there is only one such prime, its even exponent \(e\ge2\) must satisfy
\[
(52650-136p)(1+p+\cdots+p^{e-1})=132,
\]
obtained by expanding \(d(Ap^e)=4\). This is impossible already at \(p\ge389\) by sign. Taking \(U=1\) gives deficiency 136 instead of four. Thus two more bases are necessary and \(C\ge26325\cdot389^2\cdot397^2\) in this subfamily.

## Ruling out a rank-four core

A core only on three and five has no permitted odd-exponent block. With exactly one fresh base \(q\), it would be the odd-exponent base. At \(q=13\) the no-completion case above applies; at \(q\ge17\), saturation gives \(I(C)<(3/2)(5/4)(17/16)=255/128\) and \(d(C)>C/128>4\). Thus core rank at most three is impossible.

For rank four with thirteen present, the impossibility of a single new block on 26325 applies. For rank four with eleven present, fix \(A=9\cdot25\cdot121=27225\), with divisor sum 53599 and deficiency 851. The unique odd base \(r\) must exceed \(53599/851\) by the same index comparison. Keeping the three exponent at two and saturating all other factors gives \(I(C)<(143/72)r/(r-1)\), so if \(r\ge145\), then \(d(C)>C/(72(r-1))>4\). The only primes in this interval with \(r\equiv1\pmod{12}\) and \(r\not\equiv4\pmod5\) are 73 and 97. The exact indices of \(9\cdot5^4\cdot121\cdot r\) exceed two for both, forcing \(v_5(C)=2\). Now
\[
I(C)< (13/9)(31/25)(11/10)(73/72)<2,
\]
and the exact gap times the minimum core \(27225\cdot73\) exceeds four. This rules out eleven in rank four.

In the remaining rank-four case, let \(q\ge17\) be the fresh even-exponent base and \(r\ge37\) the odd-exponent base, excluding 7,11,13. If \(q\ge29\), saturation at 29 and 37 gives \(2-I(C)>2-(15/8)(29/28)(37/36)\), and already the minimum product \(225\cdot29^2\cdot37\) makes the deficiency greater than four. Hence \(q\) is one of 17,19,23. In each case the saturated deficit is
\[
2-(15/8)\frac{q}{q-1}\frac{r}{r-1}
=\frac{(q-16)r-16(q-1)}{8(q-1)(r-1)}.
\]
If the integer numerator is positive, multiplying by \(C\ge225q^2r\) again gives more than four, so \(r\le16(q-1)/(q-16)\). With the odd-base residues this leaves exactly the twelve prime supports in the [exact replay](rank-four-core-replay.py).

The replay checks **all exponents** on each support. At a node, hold fixed the already assigned prime powers \(H\), and let each remaining exponent range over its residue class above a known floor. The ceiling \(I(H)\prod p/(p-1)\) is not two, since the largest remaining prime divides the numerator but not the denominator of the displayed ratio or the integer two. If the ceiling exceeds two, raising all remaining floors far enough makes the minimum index at least two and excludes that common tail. If the ceiling is below two, raising all remaining floors far enough makes even the minimum integer times the ceiling deficit exceed four, again excluding the common tail. The complement is partitioned into disjoint slabs by the first exponent below its raised floor. Fixing that coordinate leaves lower dimension, and at a leaf the divisor-sum equation is exact. This is an effective finite proof with no assumed bound on the original exponents. The 12 supports take 101 exact states and leave no solutions. An [independent recursion](rank-four-core-independent.py), written by Team Nonexistence, solves the last prime-power equation algebraically and returns no solutions in 100 states. Together with the algebraic exclusions this proves core rank at least five.

## Menu when the exterior reconstruction is exact

Since \(3\cdot5\mid C\), the exact terminal equation gives \(\sigma(k)\equiv2\pmod3\) and \(\sigma(k)\equiv3\pmod5\). Every odd exterior block must have prime \(1\pmod3\). Use the [sharper sorted exponent bounds](../twohundredsixteenth/d4-source.md#sharper-upper-exponents-at-deficiency-four) and R220's mod-eight screen, which requires one or two exterior singletons. In the two-singleton case the third exponent is two or three. The singleton blocks contribute \(2^2\equiv1\pmod3\), while a square block contributes zero or one and a cube block at its admissible prime contributes one. This cannot give \(\sigma(k)\equiv2\).

For one singleton, it cannot be the sole odd exponent. If the exterior primes have mixed residues modulo three, the single \(-1\) prime is at an even exponent, and the other two primes are \(+1\). The sum is \(1\pmod3\), so the [unit-sum mod-nine screen](../twohundrednineteenth/rank-three-mod-nine.md) forces both non-singletons to have exponent at least three. The smaller repeated exponent is then three and the larger even exponent is four or six. If all three primes are \(+1\pmod3\), a square gives zero and is impossible; the smaller repeated exponent is three, and \(\sigma(k)\equiv2\) requires the other exponent to be three or six. In this all-one residue class the mod-nine screen additionally requires exactly one repeated primitive gap residue, with the unique gap residue occurring at a non-singleton exponent. The mod-eight shape gate still applies in every case.

Modulo five, every cube block must have base one and contributes four. The remaining factors yield the following necessary menu, with exponents listed in increasing order rather than prime order.

| Exterior exponents | Base residues modulo three | Base residues modulo five |
| --- | --- | --- |
| \((1,3,4)\) | \((1,1,2)\) | \((1,1,r)\), \(r\in\{2,3,4\}\) |
| \((1,3,6)\) | \((1,1,2)\) or \((1,1,1)\) | \((3,1,3)\) or \((1,1,4)\) |
| \((1,3,3)\) | \((1,1,1)\) | \((2,1,1)\) |

Thus all other maximal three-base \(D=4\) masks force the wider spread already quantified in R220. The table does not close any of these three masks at wide spread or under arbitrary primitive shape. The director derived the core restrictions, support reductions and all-exponent replay; Team Nonexistence independently checked the core arguments and the exact-recovery residue menu.
