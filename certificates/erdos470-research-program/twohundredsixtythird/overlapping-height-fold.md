# Interval lifting through exponents already present in a core

The [optional fresh-prime fold](../twohundredthirtyfifth/thinned-progression-crossings.md) does not by itself allow copying a divisor set along an already used prime. The same divisor could occur in two copies. Two explicit constructions below avoid that collision and preserve the lower endpoint of a known subset-sum interval. They handle prescribed **overlapping** heights at arbitrary rank. Each begins with actual interval certificates and proves no unconditional supply of such a seed.

Use intervals of integers throughout. The basic step is as follows. The current distinct proper divisor set attains \([g,U]\), with \(g\ge1\). A **disjoint** new row, scaled by \(w\), attains \(w[h,V]\), where \(h\ge1\), and can be omitted. If
\[
U-g\ge wh-1,
\]
then we get \([g,U+wV]\). For each integer \(v\in[h,V]\) the old interval is translated by \(wv\). Consecutive translates touch on the integers since the gap of starting points is \(w\), and the first one touches the old interval by the same inequality using \(h\). Disjointness ensures that representations add without reusing any divisor.

## Right-aligned digit strips

Suppose the seed coins are proper divisors of \(M\mid N\) that attain \([g,U]\). At a prime \(p\) already occurring to exponent \(b\) in the current core, we may use copies at shifts \(p^{s_j}\) provided the nondecreasing exponent positions have gaps at least \(b+1\). The support of the \(j\)-th copy is in the valuation strip \([s_j,s_j+b]\), and those strips are disjoint.

Let the desired final exponent be \(A>b\), put \(D=A-b\) and \(h_0=b+1\), and assume \(D\ge h_0\). Let \(k=\lfloor D/h_0\rfloor\). Place \(k+1\) shifts from \(s_0=0\) to \(s_k=D\), balancing the successive gaps between \(\lfloor D/k\rfloor\) and \(\lceil D/k\rceil=:L\). Every gap is at least \(h_0\). This is the smallest possible maximum gap for equal-width, disjoint strips anchored at both end points: any such placement has at most \(k\) gaps, and the gaps sum to \(D\).

If \(U-g\ge gp^L-1\), all the copies can be added, producing
\[
[g,U\textstyle\sum_{j=0}^k p^{s_j}] \supseteq [g,Up^{A-b}] .
\]
Indeed before step \(j\) the current upper end is at least \(Up^{s_{j-1}}\), and the hypothesized \(U\ge gp^L+g-1\) implies this end is at least \(gp^{s_j}+g-1\). The basic step applies with \(w=p^{s_j}\) and \(h=g\). Every coin remains proper in the larger number: an original valuation was below some core cap, and the permitted shifts cannot attain the final cap for that coin in the same coordinate.

This can be iterated over any number of altered primes. Shifts at earlier primes do not affect the strips at later primes. Test each threshold against the **current** upper end, not necessarily the initial one. Since each threshold \(gp^L-1\) is fixed and each successful step only increases the upper end, greedily taking an available prime succeeds whenever any ordering of the certified steps would succeed. If all desired increases are processed, an upper end \(U\ge cM\) is carried to at least \(cN\). For increasing exponents this avoids a lost terminal strip from an equally spaced packing. **When \(0<D<h_0\)** there is no room for two equal-width strips. The following distinct construction can handle this case.

## Companion rows with a larger lower endpoint

Let \(M=Cp^b\), where \(p\nmid C\). Suppose the fine seed on proper divisors of \(M\) attains \([g,U]\), and a companion on proper divisors of \(C\) independently attains \([h,V]\), possibly with \(h>g\). To increase the exponent from \(b\) to \(A\), assume
\[
U-g\ge p^{b+1}h-1,\qquad V\ge(p-1)h .
\]
Then one obtains, on proper divisors of \(Cp^A\),
\[
\left[g,U+V\sum_{s=b+1}^{A}p^s\right].
\]
Only the new, single-valuation rows \(p^s\operatorname{Div}(C)\) enter. They do not meet the fine seed (whose valuations are at most \(b\)) or each other. The first row may be added by the basic step. If the old width is at least \(p^s h-1\), adding the row increases it by \(p^s V\), reaching at least \(p^{s+1}h-1\). This proves induction, including a single new height. Properness follows from choosing companion coins proper in \(C\). The companion need not be wide enough to start its own fresh-prime fold, which would require even at its first copy \(V-h\ge ph-1\).

There is a multibase version. Let the companion be supported on \(C\) disjoint from all raised primes, and let the fine core be \(C B\) where \(B=\prod_{p}p^{b_p}\) grows to \(P=\prod_p p^{A_p}\). Assume \(V-h\ge ph-1\) and \(U-g\ge p^{b_p+1}h-1\) for every raised prime. At the stage for \(p\), apply the fresh optional fold to the companion alone across the other primes at their **current** full or old caps, in a product \(S_p\). This attains \([h,V\sigma(S_p)]\). Place this companion only in new \(p\)-valuation rows, so there is no collision with anything previously used. The change in upper end is
\[
V\sigma(S_p)\,[\sigma(p^{A_p})-\sigma(p^{b_p})].
\]
It is exactly the corresponding increase in \(V\sigma\) of the cap product. Telescoping proves the achievable interval
\[
[g,\ U+V(\sigma(P)-\sigma(B))].
\]
The uniform fine starting thresholds can be weakened to their holding when each prime is processed. More generally, with the companion conditions fixed, greedily take any prime whose first layer fits the current width. Its increase is positive and telescopes to the same accumulated value for any chosen set of raised primes, so an available step cannot block a previously feasible order. This statement is different from simply uniting the fine and companion intervals: it adds the missing companion rows to the fine interval, and so keeps the fine interval's excess upper capacity.

## A near-abundant fine core has at most one initially blocked overlapping prime

Suppose the fine core \(M\) is odd and deficient, with deficiency \(d>0\). Put \(W=U-g+1\) and \(C_0=Mh/W\). If \(d\le M/(4C_0)\) and \(M>256C_0^3\), at most one already-present prime can fail the initial first-row width test for the companion fold. This assertion is only about the fine width threshold, not the separate coarse spanning conditions.

If two primes \(p,q\) with old heights \(a,b\ge1\) were blocked, then \(p^{a+1},q^{b+1}>W/h=M/C_0\). With \(A=M/(p^a q^b)\), the product gives \(A^2p^{a-1}q^{b-1}<C_0^2\), hence \(A\le C_0\) and \(\min(p,q)\ge A\sqrt M/C_0^{3/2}\). As in the [nonunitary trimming bound](../twohundredsixtysecond/nonunitary-core-trimming.md), \(A\) is deficient with \(2-I(A)\ge1/A\), and \(I(M)-I(A)\le8/\min(p,q)\). Consequently
\[
1\le A d/M+8A/\min(p,q)\le C_0 d/M+8C_0^{3/2}/\sqrt M<\tfrac14+\tfrac12.
\]
This contradiction leaves a single possible blocked prime. Processing the others may then unlock it, but no conclusion for that last row is forced by this lemma.

## Exact controls and relevance

The [integer replay](check-overlapping-height-fold.py) checks four literal proper-divisor constructions, with interval endpoints and explicit subset certificates in the three single-prime examples:

- For \(M=315\), grow the 3-height from 2 to 6. Shifts 0 and 4 cover to 25,092. A single uniform stride of 3 would leave the top 3-adic layer unused and its certified upper end would only be 8,568. The right-aligned certificate reaches the target 20,000.
- For \(C=855,p=11\), the fine core has height one, and height two has only one added row. The coarse interval is \([57,648]\), and the fine interval \([8,9307]\). Two equal-width fine strips do not fit. The companion works despite failing the condition to start its own fresh-prime fold, reaching 87,715 and explicitly attaining 50,000.
- For \(C=12155,p=3\), the fine core \(36465\) is deficient. At height three the resulting number has excess 69,390, above the old fine interval. The companion gives an actual proper-divisor representation of that excess. Its use is conditional on the literal interval data, not evidence that every first crossing has these intervals.
- With \(C=315\) and both 11 and 13 starting at height one, the chosen fine interval \([3,450]\) is wide enough for the first 11-row but not the first 13-row. Processing 11 unlocks 13 and attains the telescoped interval at both heights two. The replay tests the whole interval on the union of disjoint coin sets.

If an abundant \(N\) has excess in an attained interval of proper-divisor subset sums, complementing that subset gives a representation of \(N\) by distinct proper divisors. These constructions enlarge the divisible interval without changing its lower endpoint \(g\). Thus they address the overlap and upper span of an additive strategy, but not the exact target below \(g\). This distinction is especially important for the very small-excess families.

Director's constructions and exact controls. The [First-Abundance specialist's independent audit](overlapping-height-fold-audit.md) verifies the individual lifts, dynamic conditions and the multi-prime valuation separation.
