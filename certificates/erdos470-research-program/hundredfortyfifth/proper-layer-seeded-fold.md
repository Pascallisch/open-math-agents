# A seeded proper-layer fold across widely separated prime scales

Director proof with independent Team Nonexistence review. The previous same-shell construction supplies a local additive seed; the new fold does not require all exterior primes to be in one shell, does not require adjacent prime ratios at most two, and makes no cap on their exponents. A supporting lemma and an alternate full-row criterion are due to Team Nonexistence.

Let \(C\) be an odd composite deficient integer, \(s=\sigma(C)-C\), \(p=P^-(C)\), and \(\Delta\) the largest gap between consecutive subset sums of the proper divisors of \(C\), including the endpoints. Let \(B=\prod q^{a_q}\) with nonempty fresh odd prime support, all \(q\ge p\), and all \(a_q\ge1\). Take any seed subset \(V\) of the fresh bases. Assume that the proper old divisors and the bare coins in \(V\) give the full integer interval \([A,s+\sum_{q\in V}q-A]\), of cardinality \(L_0\). It suffices that

\[
 L_0\ge(\Delta+1)\min q,\qquad
 \max_{q_i<q_{i+1}\text{ adjacent}}q_{i+1}/q_i\le 1+(s-1)/(\Delta+1),\qquad
 (s-1)\sum_{q\mid B}1/q\ge\Delta.
\]

The adjacent-ratio test is vacuous for one base. Under these assumptions the divisors \(dv\) with \(d\mid C,d<C\) and \(v\mid B\) represent every integer of \([A,s\sigma(B)-A]\). In particular, if \(CB\) is abundant, \(pB\) is deficient, and actual excess \(E=\sigma(CB)-2CB\) is at least \(A\), then \(CB\) is semiperfect. The deficiency assumption on \(pB\) is automatic for a least odd weird number, since \(pB\) would be a proper divisor and any proper nondeficient divisor of a least odd weird number would be semiperfect and lift.

## Exact proof

For sorted positive coins, the maximum consecutive gap of their subset sums is the largest greedy deficit \(c_i-\sum_{k<i}c_k\). For the upper bound, union the previous set and its translate by \(c_i\). Consecutive gaps in overlap cannot increase, and a gap between the two hulls is \(c_i-\sum_{k<i}c_k\). For the reverse bound the gap from the sum of the smaller coins to \(c_i\), whenever positive, persists after larger coins are added. Removing the unit proper old coin therefore leaves maximum gap at most \(\Delta+1\). More generally, an existing *integer* interval of cardinality \(L\) joins a distinct coin block of total mass \(m\) if the block's subset-sum gap is at most \(L\). Shift the interval by each attainable block sum in turn. Adjacent shifts then overlap or abut, and their union is the same anchored interval with cardinality \(L+m\).

Process exterior scales in increasing degree, where the degree of \(v\mid B\) counts prime occurrences, multiplicity included. At degree one a scale \(q\in V\) receives the proper-old block times \(q\) without its unit coin (already used); if \(q\notin V\) it receives the entire proper-old block. Each degree-one block has gap at most \((\Delta+1)q\) and mass at least \((s-1)q\). The initial width fits the first block. If we maintain the sufficient width \((\Delta+1)q\) for the current block, afterward the width is at least \((\Delta+s)q\); the adjacent-ratio assumption then fits the next block by the same sufficient test.

For degree \(j\ge2\), use the full proper-old block at every scale, with gap \(\Delta v\) and mass \(sv\). Sorted distinct scales at the same degree have successive ratios at most the greatest adjacent base ratio. Indeed bounded exponent vectors of a fixed degree are connected by adjacent unit transfers: move occurrences left until there is no move, when the result must be the unique left-greedy allocation. Every edge has ratio bounded by the adjacent base ratio. A larger gap in the sorted list would disconnect the graph. Once a full proper-old block fits, the next therefore fits using \(1+s/\Delta\), which is larger than the stated allowable ratio.

For a change of degree, list all occurrences with their capacities as \(x_1\le\cdots\le x_T\), and put \(u_j=x_1\cdots x_j\), with \(u_0=1\). If \(q\mid u_j\), assign the distinct degree-\((j-1)\) scale \(u_j/q\). If \(q\nmid u_j\), assign \(u_{j-2}q\), which is feasible and at least \(u_j/q\) because \(q\ge x_j\ge x_{j-1}\). The first class of scales uses only old bases of \(u_j\); each scale of the second class uses exactly its own additional base. Thus all assigned scales differ and
\[
 M_{j-1}=\sum_{\Omega(v)=j-1,\ v\mid B}v\ \ge\ u_j\sum_{q\mid B}1/q.
\]
This director injection was independently checked by Team Nonexistence. The previous degree contributed at least \((s-1)M_{j-1}\) new mass, so the reciprocal hypothesis fits even the first scale \(u_j\), including the top \(B\). The distinctness of coins follows from disjoint supports and from excluding the already-reserved units in degree one. The total coin mass, including the initial coins, is exactly \(s\sigma(B)\). No \(Cv\) coin was needed.

For the upper endpoint at actual excess use the exact identity \(s\sigma(B)-E=C(2B-\sigma(B))\). The hypothesis on \(pB\) gives this margin strictly greater than \(2CB/(p+1)\). Symmetry at the seed gives \(A\le (s+\sum_{q\in V}q)/2 < (C+B)/2\): the sum of distinct fresh bases is at most their product, and hence at most \(B\). Finally \(C\ge p^2\) and \(B\ge p\) give \((p+1)(1/C+1/B)\le(p+1)^2/p^2<4\), so \((C+B)/2<2CB/(p+1)\). This proves coverage of \(E\), and its representation by proper divisors proves semiperfection by complementing. The same interval conclusion applies without deficiency of \(pB\), if its upper endpoint is checked directly instead.

## A separated actual family

Take \(C=585\), the first 37 primes in \([437,873]\), and 1327 and 1361. Use only the first 37 as the seed. Their old proper interval is \([36,471]\), \(\Delta=2\) and \(s=507\). The cardinality-one seed join gives \(A=475\). The gap 661 to 1327 is larger than a factor of two, neither exterior prime fits the original old interval, and even at saturation the first 37 alone cannot make \(C\) abundant. At all exponents one can check the fold bounds, deficiency of \(3B\), and that the all-singleton excess is already above 475. Thus the whole fixed-support family is semiperfect at arbitrary positive exponents. The [exact replay](proper-layer-control.py) includes the actual singleton deficiency when either of the two separated primes is omitted. This control validates the wider gap, not an unrestricted lower bound or a universal startup theorem.

The remaining general obstacles are forcing an actual seed and reciprocal mass across prime supports with even larger jumps, and handling the actual excess below the anchor.
