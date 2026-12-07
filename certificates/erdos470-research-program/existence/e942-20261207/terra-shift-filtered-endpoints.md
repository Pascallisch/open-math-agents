# Independent filtered five-block enclosure

Internal existence-lead replay, 7 December 2026. The director discovered the output-coprime endpoint refinement and sixth-base inequality. This implementation independently reproduces both exact endpoints, using the same monotone-index and prime-support enclosure mathematics. Dot approval is outstanding.

Put G=317^4·631, B=104 sigma(G)=665824307482048, C=105G=669045581961855, X=C/B, and J=105·317·631. For either original E942, Q=G U and B sigma(U)=CU+157, or shifted target T=G U and B sigma(U)=CU-1, every true divisor-sum block in U is coprime to J. At each prime divisor of J, this follows by reducing the appropriate equation, since both 157 and 1 are units there.

For products H of at most five distinct prime-power blocks with bases >942 and gcd(sigma(H),J)=1, the director's exact enclosure has sharp endpoints around X:

    L = 1320593665815366731 / 1314235362633715200
      = I(1091²)·(953/952)·(971/970)·(1061/1060)·(1129/1128),
    W = I(947^4·997^4·1051^3·1087·1117).

Every such index I(H) is <=L or >=W. Exact gaps are

    X-L = 334810185323234605483 / 13672653909281431968159742886400,
    W-X = 42021768149092678436486011615771036328888393
          / 745814908735229864622542489424361708470915635023563712.

They are approximately 2.4487578457e-11 and 5.6343427380e-11. The lower is a supremum: the four indicated heights may tend to infinity through multiples of the product of ℓ(ℓ-1) over primes ℓ|J, making their geometric outputs 1 mod ℓ. I(1091²) is a unit mod J. The upper is attained; each of its five prime-power divisor sums is a unit mod J.

The independent wide-band traversal encloses X±10^-10 with exact cross-products. It has 101 primes in [947,1666], 5,429 viable outer supports, and 221,532 inner nodes. Exact finite heights 1..4 failing the output-unit test are rejected, while all heights >=5 remain conservatively enclosed by the height-five index and saturation. Eighteen boxes meet the wide band, none straddles X, and their extremal rational endpoints match L and W. It uses no residue screens on bases. If a base is >=1667, saturation of the other four at 947 gives I(H)<=(947/946)^4·1667/1666<X-2·10^-7. At most four blocks are even farther below X. Thus the endpoint statement is global, not confined to the 101-prime table. `terra-shift-filtered-wide.py` and its output are the replay; `terra-shift-filtered-band.py` separately proves the narrower ±10^-11 band empty.

For either equation, if U has k>=6 distinct fresh bases ordered p1<...<pk, set ε=157/(B·947^6). The first five-block index cannot be >=W because W-X>ε; thus it is <=L. If x=p6-1 and m=k-5, saturation of the remaining factors bounds their product by (1+1/x)^m. For x>m this is at most 1/(1-m/x); x<=m already satisfies the following bound. Since the target index is at least X-ε,

    p6-1 < 41034601544·(k-5).

When k=6, using the single remaining saturated factor directly sharpens this to p6-1<41034601543. These are necessary bounds for either sign and all exponents; they are not an exclusion of rank six or higher and do not establish an exact solution.
