# Two complementary exact inversions at excess 14

The director and Team Existence verified the small-divisor witness criterion: for N=3H odd, 3∤H, 5·7|H, neither 11 nor 13 dividing H, an equality 2σ(H)=3H+7 is already a true weird witness. Its proper divisors at most 14 are 1,3,5,7 and no subset sums to 14. There is no chain requirement here.

Team Existence's [terminal inversion](e14-supplier-inverse.md) handles a fixed remaining prefix A after setting H=Aq^a. Write d=3A−2σ(A)>0. At a=1 the only base is (2σ(A)−7)/d; at a≥2 the only possible base is floor(2σ(A)/d)+1. In the latter case J=3A−dq>0 and Jσ(q^(a−1))=d+7. Thus the geometric sum must be an exact divisor of d+7 before prime/local supplier tests. On an actual raised-prefix control, the repeated base is forced composite and the singleton base is nonintegral. This does not exclude other prefixes. The replay and exact identities, not a rank tally, are the result.

The director checked the two base intervals directly. The equation is 2σ(A)σ(q^(a−1))=dq^a+7, and d≤0 is impossible here since 2σ(A)>7. For a≥2 write R=σ(q^(a−1)). Then 2σ(A)/d=q−1+(1+7/d)/R, strictly between q−1 and q because q≥17. This gives the floor and also J R=d+7. The q≥17 bound uses the actual witness lane and the prescribed core, not primality of every odd integer above 7.

Looking instead at H=7^c W with 7∤W, the same exact equation gives
\[
(7\sigma(W)-9W)7^c=\sigma(W)+21.
\]
For a prescribed W this is an exact all-height inverse for c; the ratio must be a positive integral power of 7. If c≥2 write σ(W)=7Z. Then 
\[
(49Z-9W)7^{c-1}=Z+3,qquad Z\equiv-3\pmod{7^{c-1}} .
\]
The coefficient on the left is a 7-unit, so the valuation of Z+3 is **exactly** c−1. This complementary identity is a specialized instance of the known prime-power saturation identity. At fixed W it gives the local congruence and a positive index gap above 9/7; it does not exclude arbitrary W. The primary new arithmetic constraints on the square lane are the [cyclotomic menus and bad labels](e14-factorwise.md).
