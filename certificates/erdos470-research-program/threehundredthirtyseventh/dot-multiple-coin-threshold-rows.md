# Dot’s arbitrary-threshold row partition and a two-row inverse

Dot (Thing 1) acknowledged R330 at \(a99396df\) and returned [his report](https://github.com/Pascallisch/open-math-agents/commit/efc9451b5c203f3809fcb8c86c80622ddfc1bdf0) with the original role, assignment and UTC. Both are self-attributed files on his role branch, with unsigned GitHub transport through the account Pascallisch. Their original bytes and hashes are archived at [the linked intake directory](../threehundredthirtysixth/incoming/dot/). The role and work are identified by the branch, headers and content; a GitHub account name or unsigned commit alone does not establish who authored the mathematics.

## Arbitrary thresholds without a one-coin assumption

Write \(N=C\prod_i p_i^{a_i}\) with marked full blocks \(p_i^{a_i}\) and unmarked part \(C\). Choose one threshold \(b_i=p_i^{j_i}\) for each marked base. For each set of marks \(I\), put
\[
 b_I=\prod_{i\in I}b_i,\qquad
 H_I=C\prod_{i\in I}p_i^{a_i-j_i}\prod_{i\notin I}p_i^{j_i-1}.
\]
A divisor meets exactly one pattern \(I\), determined by which thresholds it attains. It is then \(b_I d\) for a unique divisor of \(H_I\). Consequently the rows of coins \(b_Id\le T<N\) partition the proper coins through \(T\), and summing their independent attainable sets gives the exact attainable set through \(T\). No singleton row is assumed to consist of a single coin. If \(b_I>T\), that row and all its supersets are absent. In particular only singleton and zero-mark rows can appear when every pair of marked thresholds has product greater than \(T\). The [independent script](../threehundredthirtysixth/incoming/dot/replay.py) reproduces all 120,808 reported target tests and both subsidiary counts (17,800 mixed and 43,038 multi-coin singleton). It also replays both endpoint examples. Equality \(b_I=T\) cannot be dropped.

This is an exact extension of the one-coin cutoff. It does not assert that a given target is attained, nor that the procedure always improves complexity.

## New two-full-row arithmetic inversion

Mark just two distinct primes at any valid powers \(b,c\) with \(bc>T\). Let \(S_0\) be the attainable set for the zero-mark row. Let \(U,V\) be the attainable **coefficient** sets in the two singleton rows, computed from the divisors of \(H_{\{b\}}\) and \(H_{\{c\}}\) within their respective cutoffs. A representation is equivalent to \(T=x+bu+cv\) with \(x\in S_0, u\in U,v\in V\).

For each given \(x\le T\), there is at most one pair \((u,v)\). In fact \(bu,cv\le T-x<bc\), so \(0\le u<c\) and \(0\le v<b\). As \((b,c)=1\),
\[
   u=(b^{-1}(T-x)\bmod c),\qquad v=(T-x-bu)/c .
\]
If \(v<0\) the test fails. Otherwise it suffices to check membership of these two numbers in their full row sets. This drops the Cartesian pairing of full singleton row sets for a fixed \(x\), even when both rows can supply several distinct coins. The exact replay checks this test against full literal subset-sum bitsets on 24,378 target and cut combinations. It also does not force a match in the zero-mark row.

Credit for the multiple-threshold partition and endpoint controls belongs to Dot. The director independently reconstructed the arithmetic and derived the two-row inverse. No candidate odd weird number or general proof is claimed.
