# Carry reachability from a finite hole budget

Let M be odd deficient, D>=4, P fresh with P>=2D and 0<T=2M-DP<P. Let A be its proper-divisor subset sums, with maximum gap g<=D and B missing values in [0,s(M)]. Start the complement carry graph at 0; its nonaccepting states are 0,...,D-1 and u->v iff Pv-u belongs to the full-divisor subset sums Y. Let R_a contain the nonaccepting states reachable in at most a edges unless D has already been reached, and put r_a=|R_a|.

For each nonexceptional destination v not in R_(a+1), all r_a distinct queries Pv-u, u in R_a, are missing from the appropriate lower [0,s] or upper [M,S] band. These v-windows are disjoint because P>=D. Mapping upper-band holes down by M shows each hole of A is charged at most twice. At most one missing destination is the exceptional seam state, hence
r_a (D-r_(a+1)-1) <= 2B.

If T>D and P>=T+D-1, instead reflect upper queries about S. For each positive center wP, the lower window is [wP-D+1,wP] and the reflected upper window is [wP+T-D,wP+T-1]. They are disjoint since T>D, and the upper window ends before the next lower window since P>=T+D-1. Thus every hole is charged at most once and the right side improves to B.

A subset of D states with no g consecutive elements has at most D-floor(D/g) elements, so if r_a>D-floor(D/g), the center-free carry-block lemma reaches the accepting state within two more edges. The final band [T-D,T-1] always meets A here: it contains 0 for T<=D; otherwise it is contained in [0,s], because P<2M/D and P>=2D imply P<M/2<s, and its D consecutive integers cannot all be missing when the maximum gap is <=D. In particular 2B<floor(D/g)-1 forces a g-block after the first edge and gives acceptance within three edges. All statements are conditional on the terminal and hole-budget assumptions.

A useful caution about controls: for the audited m=5*3^a family, direct bitsets show gap 2 and 2B<floor(D/2)-1 from a=6 onward, but no fresh prime can satisfy both P>=2D and T>0 there. Those inequalities require M>D², whereas 5*3^a<(3^a+3)². Thus that family illustrates the budget but is not an actual terminal example.

## Exact window budget for gap two

Let C be the sum, over all nonexceptional destination windows, of the number of missing proper-sum values in the window after the appropriate lower-band/upper-band map; overlaps are counted with multiplicity. The same argument gives r_a(D-r_(a+1)-1)<=C. If g=2 and C<D-2, r1>=2, since otherwise the nonexceptional unreachable destinations would contribute at least D-2 holes. Then r2>=D-1-floor((D-3)/2). For even D=2k this is at least k+1, forcing adjacent reachable states; for odd D=2k+1 it is at least k+1, and if no adjacent pair has yet appeared, r3>=2k-floor((2k-2)/(k+1))>k+1. The block lemma therefore accepts by exponent 4 in the even case and exponent 5 in the odd case. This is a sufficient condition in the same terminal regime; the count C is not a universal small quantity.

Independent exact bitset checks give (M,P,D,T,B,C)=(315,97,6,48,2,0) and (41265,509,162,72,2,0), with P prime and coprime to M. Their actual first accepting exponents are 1 and 2 respectively. These are positive controls, not examples showing the five-step bound is sharp.
