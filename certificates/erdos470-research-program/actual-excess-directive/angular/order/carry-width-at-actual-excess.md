# The actual excess bounds the width of every accepting carry layer

Thing 2's [signed T25 report](https://github.com/Pascallisch/open-math-agents/blob/92e4a6ab9378603bfde31d6e4eb710c9878b56ad/certificates/erdos470-research-program/coordination/returns/thing2-20261207T144415Z-ae-t25-excess-carry-matching.md) characterizes representability of the excess by a path through complementary row sums. The director derived the following explicit restriction on every such path. It requires no primitivity, exponent or rank bound.

Write N=Mp^a with p prime, p∤M, A=σ(M), E=σ(N)−2N≥0. Put L_i=A(1+p+⋯+p^(i−1)), L_0=0. Along any representation of the actual E by distinct proper divisors, let b_j be its selected digit in row p^j times divisors of M, and set B_i=Σ_(j<i) p^j b_j. Then u_i=(L_i−B_i)/p^i is Thing 2's complementary carry. Indeed L_i≡E mod p^i and B_i≡E mod p^i for i≤a. Also 0≤B_i≤E. Hence the accepting carry layer has at most floor(E/p^i)+1 states, all in the integer interval

    ceil((L_i−E)/p^i) ≤ u_i ≤ floor(L_i/p^i).

Intersect this interval with the reachable carries before continuing. When p^i>E, the only possible state is (L_i−E)/p^i since E is the unique compatible partial sum in [0,E]. All selected digits from row i up then vanish. For consecutive forced levels, the carry difference is exactly (A+(p−1)E)/p^(i+1), positive and integral. The difference follows either by subtraction or L_(i+1)=pL_i+A. This converts the high part of the accepting path into a fixed suffix. For actual E=2, no odd N has a proper-divisor sum 2, since all eligible positive divisors form a subset of {1}. The carry restriction does not rule out abundance with that exact excess.

For M=325,p=3,a=5 (N=78975), A=434, E=26. The finite control {1,25} lives entirely in row zero and has carries (0,136,190,208,214,216). At i=3,4,5 the widths force 208,214,216. Their increments are (434+2·26)/81=6 and (434+2·26)/243=2. A separate control N=32445,p=103,a=1,M=315 gives the unique representation E=6 as 1+5, and its entire terminal layer is forced. Existence of a path through the short initial segment remains the decisive obstruction.
