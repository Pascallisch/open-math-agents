# Terminal-prime center bridge and repeated-prime reduction

Let N be abundant, p|N, K=N/p deficient, s=σ(K)−K and δ=K−s>0. Suppose the proper-divisor subset sums of K contain every integer in [g,s−g], where g≥1 and s≥2g. All interval statements below are integer intervals. These results are sufficient criteria, not a proof that their hypotheses hold for every first-abundance N.

## Fresh terminal prime

Assume p∤K, and define

    T = {1} ∪ [g,s−g],
    qmin = ceil((δ+2g−1)/p),
    qmax = floor((s−2g+1)/p).

If T meets [qmin,qmax] and g≤E≤σ(K)−g, then N=Kp is semiperfect.

Proof. Since p∤K, the proper divisors of K in the unscaled row, the divisor K itself, and the divisors p d with d a proper divisor of K are pairwise disjoint divisors of N. The assumed center gives proper-divisor sums of N covering

    [g,s−g] and [K+g,K+s−g].

Choose t in the stated intersection. Since t∈S*(K), add a disjoint p-scaled representation of t to the unscaled center, obtaining the interval [pt+g,pt+s−g]. The two bounds on t say exactly that this shifted interval meets or is adjacent to both original intervals. Thus all of [g,K+s−g]=[g,σ(K)−g] is covered. Thus E is represented, and complementing among the proper divisors of N gives a representation of N. The first-crossing identity E=σ(K)−pδ also shows that E≤σ(K)−g is automatic whenever pδ≥g, in particular when p≥g.

A particularly simple version takes t=1: if

    δ+2g−1 ≤ p ≤ s−2g+1 and E≥g,

then N is semiperfect. Here p≥g follows from δ≥1, so the upper fringe is automatically avoided. Unlike a full fold, this uses only one p-scaled divisor, p itself, and one translated copy of the center.

For the actual excess, the interval bridging condition can be weakened substantially. If E lies in the missing middle interval (s−g,K+g), then any

    t ∈ T ∩ [ceil((E−(s−g))/p), floor((E−g)/p)]

produces E as (E−pt)+pt, with E−pt in the unscaled center. This needs no coverage of the rest of the middle gap. Values of E in the original two center intervals are already represented without a shifted row; values in either fringe require separate work. More generally T may be replaced by any explicitly certified subset of S*(K).

## Repeated terminal prime

Suppose p|K and let h=N/p^v_p(N). Since N is abundant, h>1: a prime power alone is deficient. The disjoint proper divisors of K include every divisor of h and also p, so

    s≥σ(h)+p.

Write d=2K−σ(K)=δ. The exact prime-height identity gives

    E=σ(h)−pδ≤σ(h)−p,
    hence s−E≥2p.

Therefore, if g≤2p and E≥g, then E lies in [g,s−g]⊂S*(K), and N is semiperfect. This uses only the old predecessor center; it does not pretend that K's entire p-scaled row is disjoint from its unscaled row. It applies at arbitrary p-height.

For odd N and a center with g=3, p≥3 makes g≤2p automatic. The only unresolved positive excesses below the center are E=1 and E=2. The first is represented by 1; the second is not representable by distinct odd divisors and would itself give an odd weird number. No actual N with E=2 is asserted.

## Exact scope and obstruction

The central-interval hypothesis is strong and need not hold for every deficient predecessor. The fresh-prime translated bridge can fail when the shift is too short, too long, or the target lies in an uncovered fringe; its failure says nothing by itself about semiperfection. The repeated-prime theorem reduces that case to establishing a center and controlling its lower fringe, rather than to a full-fold inequality. Neither theorem proves the universal first-abundance overlap.

## Strict improvement over the shift by p

Take K=1365=3·5·7·13, s=1323, δ=42, g=3 and fresh p=11. Its proper subset sums contain [3,1320], as can be checked by the exact shift-bitset replay below. The one-divisor shift by p fails the bridge inequality since 11<47. However t=5∈S*(K), and pt=55 lies between 47 and 1318. The single scaled divisor 55 therefore joins [3,1320] to [1368,2685] via [58,1375]. This is a strict gain over requiring the shift p itself, though the actual E=2226 is already in the upper original interval. The first-crossing N=15015 has all four other prime-direction predecessor deficiencies 1946, 630, 258 and 6, and δ=42 in the p=11 direction. Thus this is an actual strictly primitive abundant odd example, not a weird candidate.

Replay (standard library only):

    python3 first-abundance/verify-center-example.py
