# E2 index separation and an actual all-small control

7 December 2026. The director independently verified the preceding √2 partition theorem and supplied its fixed-excess norm identity. The deductions below use this identity and a classical quartic theorem, with attribution as stated. Their scope is the same actual E=2, arbitrary rank and block heights. Independent review of the transfer remains pending. No rank or size sweep was run.

Let N be odd with σ(N)=2N+2, and N=AB be a nontrivial unitary split. Put a=σ(A), c=σ(B), and t=aB−Ac. Then

    |t|≥2, and |t|≥3 if precisely one of A,B is square.       (1)

Equivalently, the physical indices obey |I(A)−I(B)|≥2/N, improved to 3/N in the indicated one-square case. Equality of the indices would force A|a from gcd(A,B)=1, contradicting gcd(A,a)=1 (which follows from gcd(N,σN)=1) and A>1. If both sides are nonsquare, a,c are even, so t is even and nonzero.

For the remaining case orient B square and A nonsquare. Put u=a/2 and v=c. Here uv−AB=1, and

    (2u²−A²)(v²−2B²)=2−t².

If |t|=1, both integer factors are 1 or both −1. As B,v are odd, v²−2B²≡7 mod8, so both factors are −1. Writing B=x² and v=y gives y²+1=2x⁴. Ljunggren's theorem gives only (x,y)=(1,1),(13,239). The first has B=1; in the second B=169 but σ(169)=183≠239. Thus |t|≠1. It is odd in this case, giving the stronger bound. The theorem is stated in the introduction of K. A. Draziotis, [*The Ljunggren equation revisited*](https://www.impan.pl/shop/publication/transaction/download/product/87140?download.pdf), Colloq. Math. 109 (2007), p. 9, with attribution there to Ljunggren; this source gives a separate proof. The same paper is DOI [10.4064/cm109-1-2](https://doi.org/10.4064/cm109-1-2).

The bound is a separation of physical indices, not a proof that their groupings meet the much narrower forbidden √2 overlap. In particular neither (1) nor the √2 theorem requires a complete normalized core or any assumed subset-sum coverage.

## Actual primitive countercontrol to forcing a balanced overlap

The earlier project control N=8925=3·5²·7·17 has σ(N)=17856, actual E=6, and is strictly primitive: its four maximal prime deletions are deficient. All four complete blocks are <√N. Its actual E=1+5 is physically represented, so it is semiperfect. Every nontrivial unitary split has exactly one side with index above √2: each singleton block lies below √2; for the three pair-versus-pair splits,

    I(75)=124/75 > √2,    I(119)=144/119 < √2,
    I(21)=32/21 > √2,     I(425)=558/425 < √2,
    I(51)=24/17 < √2,     I(175)=248/175 > √2.

Each inequality is an exact integer comparison after squaring. This proves that strict primitive abundance and all-blocks-small geometry cannot alone force a forbidden balanced split. It does not satisfy actual E2 and gcd(N,E)=3, so it does not defeat an argument using the exact excess or global coprimality. Existing `coprime-sparse-countercontrol.md` gives globally coprime primitive abundant examples of unbounded rank with arbitrarily small relative surplus and specified fixed congruences, but does not certify this all-partitions condition.

## Prior scope

The project index records the earlier balanced-block connection to Chen–Elsholtz–Jiang, *Egyptian Fractions with Restrictions*, Theorem 2.1 ([arXiv:1108.6118](https://arxiv.org/abs/1108.6118)); that semigroup statement allows powers and does not force subset products of the actual finite prime-power blocks into the E2 overlap. The fixed-index separated-cluster literature and source trail are in `literature/balanced-clusters.md` and `literature/SOURCES.md`. I found no source in the local literature index specifically asserting the √2 unitary index partition statement; that limited search does not establish novelty. The director's recent external-partner verification of the mixed-width theorem retains its complete-unit-digit hypothesis and is not used here.

## The minimum even determinant

If both sides are nonsquare and |t|=2, write a=2u,c=2w. Then 2uw−AB=1 and uB−Aw=±1. The preceding norm identity becomes

    (2u²−A²)(2w²−B²)=−1.

Therefore one side solves A²−2u²=−1 and the other B²−2w²=1, up to swapping. These are necessary conditions on actual divisor sums, not a rank bound. The formal integers (A,B,u,w)=(7,17,5,12) satisfy both determinant equations and the two Pell equations, so those displayed equations are arithmetically compatible. This tuple is not an actual σ control: 2u≠σ(7) and 2w≠σ(17).
