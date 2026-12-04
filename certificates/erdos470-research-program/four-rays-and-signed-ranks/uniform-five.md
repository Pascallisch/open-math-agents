# A growing cofactor in the four-divisor result

Let 1,5,b,c be distinct positive integers coprime to 3, and 3^(t−1)<m≤3^t. Whenever b+c≤(3/2)^t/3, every such m is a sum of distinct r·3^i for these four r and 0≤i<t. The coefficients b and c are allowed to grow with t. Here is an elementary proof.

For the pair 1,5, let a mask encode the possible carries after reading a prefix of the target's ternary digits, least significant first. Its bit k denotes carry k. A digit j sends each k to (k+d−j)/3 whenever the quotient is integral, for d in {0,1,5,6}. The initial mask is 1 and a terminal mask succeeds when its bit 0 is set. In this table the three right columns correspond to j=0,1,2.

| Mask | 0 | 1 | 2 |
|---:|---:|---:|---:|
|1|5|1|2|
|2|4|5|1|
|4|2|4|5|
|5|7|5|7|
|7|7|5|7|

Masks 5 and 7 always accept, including after any subsequent digits. Each other mask has precisely two successors among the three other masks, counting words. Exactly 2^t words of length t have stayed among those three masks. Thus at most 2^t+1 integers in [0,3^t] can be missing, with the extra one allowing the upper endpoint. This establishes the needed bound directly from five states.

Team Nonexistence counted the holes exactly. On transient singleton masks 1,2,4 the adjacency matrix has rows (1,1,0), (1,0,1), (0,1,1). Only the last two singleton masks reject. Consequently the number of missing integers from 0 through 3^t−1 equals (4·2^t−3−(−1)^t)/6. This follows from the characteristic polynomial (x−2)(x−1)(x+1) and the initial counts 0,1,2. At t≥2 the upper endpoint 3^t is also attained by digit 6 at level t−2 and digit 1 at level t−1. Hence fewer than (2/3)·2^t integers are missing including the endpoint.

Let h be the least integer with 3^h≥3(b+c)/2. The second pair has three digits representing distinct residues modulo 3. Its t−h levels give 3^(t−h) distinct y<3^(t−1). Since 3^h<9(b+c)/2 and b+c≤(3/2)^t/3, there are more than (2/3)·2^t choices. At least one m−y is representable. The two sets of coins are disjoint. The coefficient condition forces t≥2 and t>h.

**A sharper result using the actual excess.** For an odd N with 3^v exactly dividing N, suppose 5q divides N/3^v, with q>1 and q≠5. Put γ=log(3/2)/log(3). Whenever its positive excess E obeys

    10q ≤ E^γ    and    E ≤ 3^(v+1),

N is semiperfect. To prove this use the second pair (q,5q). The three digits 0,q,5q have distinct residues modulo 3 and largest digit L=5q. Choose s=floor(log₃(1+2E/L)) and t=ceil(log₃ E). All 3^s choices on these s levels have value at most E. Since E≤3^t and L≥5, s≤t. We have 2^t<2E^(1−γ), hence E≥L·2^t under the displayed condition. Therefore 3^s>(1+2E/L)/3>(2/3)·2^t. At least one of the differences E−y is attained in the first pair. All coins are proper divisors because E≤3^(v+1)<N. Complementing represents N. This allows q to vary, with no bounds on the remaining factors. The case of small excess remains open.

The general [finite-state computation](variable_coefficients.py) marks all reachable states from which failure can ever be reached. The fraction of histories staying within those states cannot increase as t increases. With the endpoint allowed, the inequality (U_t+1)·3^h<3^t therefore certifies every later band. There are six separately certified first coefficients at b+c≤1000 and at b+c≤1000000. These numerical cutoffs are sufficient. The analytic result for coefficient 5 does not depend on them. [Exact runs](variable-coefficients.txt)

    python -BI variable_coefficients.py 5 1000 1000000

The literature scout supplied the two-pair counting method. The director derived the five-mask bound and the target-dependent 10q consequence. Team Nonexistence found the exact hole formula and improved the constant in the band argument. The scout independently checked the transitions, the divisor conditions and the two-pair count.
