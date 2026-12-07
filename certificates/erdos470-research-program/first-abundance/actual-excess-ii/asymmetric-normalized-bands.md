# Asymmetric normalized-row bands at the same excess

Nonexistence II, 7 December 2026. The concrete actual input, complete-core bitset certificate and original literal witness are Nonexistence I's `no-supplier-wide-controls-terra.md` and `check-coprime-complete-control-terra.py`. I replayed that checker. The band construction and the explicit nearby normalized-row gap below are the present comparison. This concerns actual divisor rows and does not assume a full interval of arbitrary proper divisors.

Let N=KT, gcd(K,T)=1, D=2K−σ(K)>0, D|K, S=σ(K)/D, E=De>0. Assume each Dj, 0≤j≤S, is a subset sum of distinct divisors of K. Let x<y be distinct exterior prime bases and δ=y−x. The three rows consisting of the core divisors and x and y times core divisors are disjoint and proper. Their normalized choices include every

    j+xb+yc,       0≤j,b,c≤S.                               (1)

The particular core subset used for j, b or c can differ in each row. This remains true if x or y has higher exterior exponent, since the rows containing exactly x or y are still proper and distinct.

## Exact bounded bands

Suppose δ≤S+1. For a fixed total coefficient n=b+c, the available normalized targets form the entire integer interval

    [nx, ny+S],                          0≤n≤S,
    [ny−δS, nx+δS+S],                   S≤n≤2S.             (2)

Indeed b,c≤S force max(0,n−S)≤c≤min(n,S); each choice starts at nx+δc and the complete core supplies the next S integers. Successive such intervals touch because δ≤S+1. Conversely (2) is exactly the support supplied by choices in (1) for that n. The high-n bands are the complements of the low-n bands inside the total row mass H=(1+x+y)S.

Set n₀=max(0,ceil((x−S−1)/δ)). If n₀≤S, these rows represent every integer in

    [x n₀, H−x n₀].                                         (3)

For 0≤n<S, consecutive low bands touch exactly when nδ≥x−S−1; after n₀ they join through n=S. Reflection of these joined bands supplies the other half. The criterion has no restriction on the number or spread of the other factors of T. If δ>S+1, the band filling conclusion need not hold, because intervals for successive c can be separated. If n₀>S, (3) has no asserted content. Below the central interval, the individual bands in (2) remain valid and can still contain the actual E. The elementary one-row sufficient condition is the exact integer intersection

    [ceil((e−S)/y), floor(e/y)] ∩ [0,S] ≠ ∅;                (4)

using its element as c and b=0 gives the physical representation. The two-row condition (2) extends it by permitting b and c to differ. Failure of (2) rules out only the stated normalized-row choices, not other subset sums or mixed physical divisors.

## The actual complete-core control

For K=3003²=9018009, D=819, S=22021, x=44029 and y=44041, the actual N=17486651614132701 is strictly primitive abundant and E=270517338=819·330302. I's checker verifies the full 22022 normalized digits, all six maximal deletions and gcd(xy,E/D)=1. For the equal-packet theorem in `bounded-paired-packets.md`, gcd(D,x+y)=1 and m=x+y=88070>S+1, so its interval hypothesis fails. Even equal *normalized* row coefficients cannot hit e: three matched packets cover [264210,286231], and four begin at 352280.

The actual witness is asymmetric. Since 5733=7D and 3003+1911=6D, I's identity becomes

    e=330302=7·44041+(S−6).

It uses coefficient 7 on the y row, coefficient 0 on the x row, and core sum D(S−6). Literally, y·5733 plus every divisor of K except 3003 and 1911 gives E. The targeted `asymmetric-band-control.py` independently checks the 80 proper divisors and actual identities; the separately replayed I checker supplies full normalized-core completeness.

Here δ=12 and n₀=1834. Formula (2) gives the n=7 band [308203,330308], which contains the actual e six units below its upper endpoint. The n=6 band ends at 286267 and the n=8 band begins at 352232. Hence 330309, coprime to xy, is a formal target not attained by any of these normalized row choices. It is not this N's actual normalized excess, and this observation does not show that its corresponding integer misses the raw core or mixed rows. It illustrates the precise open fringe left by the central theorem: no-exterior-prime divisibility and bounded coefficient capacities alone do not fill every low band gap.

The construction also applies to the even weird 70 when its core hypotheses hold; no resulting interval contains its missed E. It does not prove a row representation for arbitrary inputs or eliminate odd weird numbers. [Targeted control](asymmetric-band-control.py) · [Output](asymmetric-band-control.out)
