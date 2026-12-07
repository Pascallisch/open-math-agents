# A finite two-remainder test with partially available divisor rows

Use disjoint sets of proper divisors of one abundant odd input N. Work in units of D>0, with integer target e=(σ(N)−2N)/D. Let the main rows consist of a unit row, a row weighted by p and one weighted by z>p, and any other disjoint rows. All their actual elements, taken together, sum to DC. The coefficient a in a row of weight v means that distinct divisors of that row realize Dva. Suppose a separate row, disjoint from this collection, realizes DV. Set w=z−p. Suppose every unit coefficient from A to B is available, where A≤B are integers.

For X=e−V and Y=C−e, require X,Y≥A. For each J in {X,Y} put t=floor((J−A)/p), r=(J−A) mod p. Let I_t be the indices 0≤i≤t such that t−i is an available coefficient in the p row and i in the z row. Assume I_t contains 0,t and each consecutive index gap g satisfies gw≤B−A+1. The singleton I_0={0} satisfies the gap hypothesis. If

    2(B−A)+(t_X+t_Y)w+2 > p + ((C−V−2A) mod p),

then N is semiperfect. This statement only requires the named intervals and counts on these two particular slices of the divisor set.

For each i in I_t, the three rows cover the integers from tp+iw+A through tp+iw+B. The gap assumption joins these into a single interval from tp+A through tp+tw+B. A miss for J forces r≥B−A+tw+1. If X is covered, add DV from the independent row to represent the actual excess. If Y is covered, take the complement of its representation within the main rows, again obtaining the actual excess. A physical representation of the excess yields one of N by taking its complement among all proper divisors. If both miss, their remainders add to at least the left side above. Since each remainder is between 0 and p−1 and their sum is congruent to C−V−2A modulo p, that sum is at most the right side. This proves the claim.

Nonexistence II used complementary remainders to challenge the last positive normalized-excess case in the three-singleton family. The director extracted this finite criterion, adding arbitrary unit intervals and incomplete coefficient sets on both weighted rows. It is a sufficient test. No general abundance argument yet supplies the two required sets of indices. The full asymptotic classification is being checked separately.
