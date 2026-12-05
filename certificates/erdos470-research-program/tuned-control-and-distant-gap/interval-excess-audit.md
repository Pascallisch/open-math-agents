# Independent audit: old divisor and gap target

The interval and counting claims in `../hundredeighth/exact-control.md` and `../hundredeighth/gap-target.md` check out, taking the independent primality/CRT audit as separate. Reproduce the following arithmetic with `python -BI interval-excess-audit.py`; it parses the old 61-base list but builds its own divisor set, bitset and integers.

The seed H₀=3·7·11·67·41²=26,016,837 has 47 proper divisors with total s₀=18,974,139. Their bitset contains all 18,973,944 integers in [98,s₀−98]. For every subsequent base p≤2113, the first overlap inequality pg≤s(H)−2g+1 follows since s(H) never decreases, with initial slack 18,766,870. The stronger bound 2s(H)≥H+2g−1 holds uniformly: at the seed its slack is 11,931,246, while s(H)/H=I(H)−1 increases after multiplying by any fresh prime power. It implies the stated (p+1)s(H)≥H+2g−1.

For the induction, the old proper-divisor subset sums contain zero and s(H), as well as [g,s(H)−g], so their maximal consecutive gap is ≤g. The p and p² rows are disjoint from each other and from the original row, and successive translated central intervals overlap under pg≤s(H)−2g+1. All rows consist of proper divisors of Hp². Their total weight is s(H)(1+p+p²). Adding H and pH one at a time bridges the interval: H≤2s(H)−2g+1 and pH≤2p s(H)−p(2g−1), both safely within the existing interval width at their respective steps. The resulting total equals s(Hp²), and the same [g,s(Hp²)−g] coverage follows. The 61-base integer N₀ has actual positive excess of 344 decimal digits and the direct integer calculation verifies g≤E(N₀)≤s(N₀)−g, giving semiperfection by complementation. A multiple of a semiperfect number is semiperfect by scaling the representing divisors.

For X=40005, σ(X)=79872, D=2X−σ(X)=138, gcd(2X,σ(X))=6. If all k fresh bases are at least q, abundance forces

    2X/σ(X) < ∏ p/(p−1) ≤ (1−∑1/p)⁻¹ when ∑1/p<1,

and hence ∑1/p>D/(2X); if the sum is ≥1 the same conclusion is automatic. Thus k>qD/(2X). At q≥79873 this implies k>11022474/80010 and k≥138. This is necessary for any abundant completion and does not require a gap target.

For a positive actual excess E, the old-divisor criterion and its gap [79873,q−1] apply only when E<q. For the cited prescribed-count family, choose any fixed interior parameter θ>0; its proof gives E≥2θN/T→∞. Eventually E>79872, and since the constructed number is semiperfect, E must itself be represented by proper divisors. It therefore cannot lie in the gap, so E≥q. This conclusion does not apply just by substituting an independently desired E into the subset-gap argument.
