# A primitive abundant extension for every minimal deficient gap failure

For a positive integer \(h\), set \(D(h)=2h-\sigma(h)\), \(I(h)=\sigma(h)/h\), and let \(G(h)\) be the maximum difference between consecutive subset sums of the positive divisors of \(h\), including \(h\) itself. For \(k\mid h\) write \(f_k(h)=1/k+\sum_{t\mid h,\ t\le k}1/t\). A primitive abundant integer has \(\sigma(n)>2n\) and every proper divisor is strictly deficient.

The following assertions are equivalent.

1. Every odd deficient \(h\) satisfies \(G(h)=D(h)\), equivalently \(f_k(h)\le2\) for every divisor \(k\).
2. Every odd primitive abundant \(N\) satisfies \(f_k(N)\le2\) at every divisor \(k<P^+(N)\).
3. Assertion 2 holds for every such \(N\) whose largest prime factor occurs to the first power.

For each minimal deficient counterexample \(h\) under divisibility, every prime \(q\) with \(h/D(h)\le q<2h/D(h)-1\) produces a primitive abundant counterexample \(N=qh\) in assertion 3. The interval contains a prime. The equivalence leaves the universal assertion open. The strict endpoint is sharp. The smallest odd primitive abundant integer that violates \(f_{P^+(N)}(N)\le 2\) is \(3\,673\,845\).

## Divisor gaps and the strict cutoff

For sorted positive coins \(c_1<\cdots<c_s\) with earlier sum \(S_i=\sum_{j<i}c_j\), the maximum gap among consecutive subset sums equals \(\max_i(c_i-S_i)\). Indeed for a positive difference the interval \((S_i,c_i)\) is empty. If the maximum is \(G\), translating the integer interval \([0,G-1]\) by all partial subset sums fills \([0,G-1+\sum_{j\le i}c_j]\) inductively. The calculation is the finite padded form of J. L. Brown, Jr., *Note on Complete Sequences of Integers*, Theorem 1, American Mathematical Monthly **68** (1961), 557–560. [Original article](https://doi.org/10.2307/2311150) · [Brown's restatement and primary reference](https://www.fq.math.ca/Scanned/16-1/brown1.pdf#page=1)

Take \(c=h/k\). Pairing complementary divisors gives
\[
 h(f_k(h)-I(h))=c-\sum_{d\mid h,\ d<c}d .
\]
At \(k=1\), \(f_1(h)=2\). This proves the equivalence in assertion 1. For assertion 1 implying 2, let \(P=P^+(N)\) and remove its full power \(P^a\Vert N\). For \(k<P\), every divisor through \(k\) survives in \(h=N/P^a\), including \(k\) itself. Apply assertion 1 to the deficient proper divisor \(h\). Assertion 2 implies 3 directly.

## From a deficient failure to a primitive abundant extension

Assume assertion 1 fails. Choose an odd deficient offending \(h\) whose proper divisors all obey the identity. All divisors of a deficient integer are deficient by monotonicity of abundancy under divisibility. Put \(D=D(h)>0\), \(p^a\Vert h\), \(U=h/p^a\), and \(S=\sigma(U)\). The divisor subset sums obey \(Y(h)=Y(U)+pY(h/p)\) by splitting according to divisibility by \(p\). For nonnegative finite sets containing 0, the gap of \(A+B\) is at most \(\max(G(A),G(B)-\max A)\), by walking through the intervals \([b,b+\max A]\) in increasing \(b\). Inside one interval the translate has gaps at most \(G(A)\); disjoint intervals leave at most the second bound. Thus
\[
 G(h)\le\max\{D(U), pD(h/p)-S\}=\max\{D(U),D\}.
\]
Since \(G(h)>D\), one has \(D(U)>D\). Also
\[
 D-D(U)=(p^a-1)\bigl(D(U)-S/(p-1)\bigr).
\]
It follows that \(S>(p-1)D(U)>(p-1)D\) for every \(p\mid h\). This minimality argument already appears in the opening [literature ledger entry](../literature/LEDGER.md#2026-12-04--deficient-cores-and-the-maximum-gap).

Because \(S<2h/p^a\), the number \(x=h/D\) satisfies \(x>p^a(p-1)/2\ge p\) for every \(p\mid h\). In particular \(x>3\). Apply Bertrand's postulate to \(\lceil x\rceil-1\). The prime obtained has \(x\le q<2x-1\) by integrality. Every prime in this interval is fresh and is larger than all prime factors of \(h\). [Erdős, 1932 proof of Bertrand's postulate](https://www.renyi.hu/~p_erdos/1932-01.pdf#page=1)

Now \(D(qh)=(q+1)D-2h<0\). For each \(p\mid h\) use \(\sigma(h)=p\sigma(h/p)+S\) to obtain
\[
 pD(qh/p)=(q+1)(D+S)-2h>p(q+1)D-2h>0 .
\]
Deleting \(q\) gives \(h\), also deficient. These are all maximal proper divisors of \(qh\), so \(qh\) is primitive abundant. Finally \(f_k(h)\le I(h)+1/k=2-D/h+1/k\), and any strict witness must have \(k<x\le q\). Every divisor through \(k\) survives unchanged in \(qh\), with \(f_k(qh)=f_k(h)>2\). This proves assertion 3 implies assertion 1.

A positive odd almost-perfect \(h>1\) would give \(D=1\), and at its smallest prime \(\ell\), \(f_{h/\ell}(h)=2+(\ell-2)/h>2\). Thus a universal affirmative answer would also exclude nontrivial odd almost-perfect numbers. Their bounded-rank exclusion is due to Kishore. [Primary article](https://doi.org/10.1090/S0025-5718-1978-0485658-X)

## First equality failure and a squarefree family

At \(N=3^2\cdot5\cdot7\cdot107\cdot109=3\,673\,845\) the excess is 65,430. The five maximal proper divisors have deficiencies 168,270, 234,018, 123,030, 30 and 18, respectively. The divisors through 109 are \(1,3,5,7,9,15,21,35,45,63,105,107,109\), giving \(N(f_{109}(N)-2)=20\,104\). An exhaustive sieve enumerates all 638 odd primitive abundant integers through \(N\) and finds this the unique nonnegative endpoint numerator. It tests primitive abundance by the maximal proper divisors and uses exact integer sums throughout. Run \(\mathtt{python3\ primitive\text{-}gap\text{-}control.py}\) from this directory. [Program](primitive-gap-control.py) · [Exact output](primitive-gap-control.txt)

There are also 18,493 squarefree endpoint counterexamples in one interval. Take \(h=3\cdot5\cdot7\cdot11\cdot547\cdot1291=815\,634\,435\), for which \(D(h)=6\). Let \(706\,177<q\le958\,442\) be prime and \(N=hq\). The divisors of \(h\) strictly below \(h/q\) have sum 1,696, with largest 547 and next divisor 1,155. In \(f_q(N)\), the two contributions of \(1/q\) are the explicit term and the divisor \(q\). Hence
\[
 N(f_q(N)-2)=2h-q(6+1696)>0 .
\]
Here \(D(N)=(q+1)6-2h<0\), and every old-prime deletion is deficient by the exact displayed deletion formula, since \(\sigma(h/p)>h/p\ge h/1291>630\,000\). The squarefree seed \(7\cdot11\cdot547\cdot1291\) appears explicitly in H. J. J. te Riele's Rule 3. The extra factors 3 and 5 give the deficiency-six seed also used in the weird-number literature. [Te Riele, *Rules for constructing hyperperfect numbers*, pp. 52–53](https://www.fq.math.ca/Scanned/22-1/teriele.pdf#page=3) · [Amato–Hasler–Melfi–Parton, §5](https://arxiv.org/pdf/1803.00324#page=5)

B. M. Stewart's *Sums of Distinct Divisors* treats odd almost-practical numbers, whose divisor subset sums omit only 2 and its complement. His Theorem 3 imposes \(h\le \sigma(h)-h-2\) at the last divisor whenever \(h>3\). This forces abundance, so that particular characterization leaves the general deficient case open. [Stewart, 1954](https://doi.org/10.2307/2372651) · [Statement of Theorem 3 in Jokar, Proposition 3.6](https://arxiv.org/pdf/2207.09053#page=4)
