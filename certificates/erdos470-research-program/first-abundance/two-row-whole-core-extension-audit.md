# Audit: adding H and pH to two proper rows

Let H>1 be odd, with proper-divisor sums containing [g,s−g], s=σ(H)−H and g≥1. Let p<q be fresh odd primes, assume Hp is deficient and N=Hpq is abundant, and put W=s−2g+1. If

    gp≤W,      gq≤W+ps,      E(N)≥g,                           (1)

then N is semiperfect. Strict primitivity is not required, and no separation ratio q/p is required.

The maximum gap of S*(H) is at most g by the center, the endpoints 0,s and complement symmetry. Starting from [g,s−g], the disjoint p and q proper-H rows join under (1) to give

    [g,(1+p+q)s−g].

Its integer length is (1+p+q)s−2g+1≥(p+q)s+1. Abundance gives

    s/H > (pq−p−q−1)/[(p+1)(q+1)].

For all odd 3≤p<q, this implies (p+q)s>(p−1)H. One direct check sets a=p−3≥0 and b=q−p−2≥0: after clearing the positive denominators, the difference between the two ratios is

    a(a+4)²+b(2a²+12a+14)+b²(a+2)≥0.

Thus H fits the current interval as an optional coin, and pH fits after H is added. Both are proper divisors of Hpq, and they lie outside the three selected proper-H rows. The attained interval is

    [g,(1+p+q)s+(p+1)H−g].

Writing δ=2H−σ(H), deficiency of Hp gives δp>σ(H)=H+s. With E=σ(H)(1+p+q)−δpq,

    (1+p+q)s−E=δpq−H(1+p+q)>qs−H(p+1).

After the two whole-core coins the upper endpoint therefore exceeds E by more than qs−g>0. The lower endpoint is covered by (1), completing the actual-excess certificate.

## Exact close-prime control using pH

Take H=9675, p=11, q=13. Then N=1383525 is abundant with E=211926; H is deficient, Hp has deficiency 66, and proper H-divisor sums contain [37,8020], where s=8057. The row hypotheses hold. The three proper-H rows alone certify only through 201388, and adding H alone reaches 211063, still below E. Adding pH makes the certificate reach E; explicitly

    211926=11·9675+11·4828+13·4000+393,

with 4828,4000,393 all proper-H subset sums. Here q=13<2p. This is a control for the theorem's stated Hp-deficient hypothesis, not a strictly primitive example: N/5 is abundant. It does not claim that every representation of E must use pH, only that this interval certificate needs the extension beyond the H-only endpoint.

The replay `python3 first-abundance/two-row-whole-core-control.py` checks the center, exact arithmetic and scope. Separately, N=182325=825·13·17 is a strictly primitive abundant q<2p control for the theorem, though its E already lies in the interval before adding the whole-core coins.
