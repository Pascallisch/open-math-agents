# Actual-excess interval from two separated optional rows

## Conditional first-abundance lemma

Let H>1 be odd and deficient, with s=σ(H)−H and δ=H−s>0. Suppose its proper-divisor sums contain [g,s−g], g≥1, and put W=s−2g+1. Let p<q be fresh odd primes such that N=Hpq is strictly primitive abundant, and assume

    p≥11,       q≥2p,
    gp≤W,       gq≤W+ps,       E(N)≥g.                      (1)

Then N is semiperfect. This gives actual overlap for every prime p'|N; it does not require p and q to be close or a circular-coverage hypothesis.

Proof. The maximum gap in S*(H) is at most g: 0 and s are present, the center is full, and complementation reflects the lower fringe. Start with [g,s−g]. Append the disjoint p-scaled S*(H) row; its consecutive shifts are at most gp apart and the first condition in (1) joins them. The attained interval becomes [g,(p+1)s−g]. Append the q-scaled row similarly, obtaining

    [g,(1+p+q)s−g].                                          (2)

The E lower bound is assumed. Strict first abundance supplies its upper bound, rather than a separate target-position assumption. Since Hp=N/q is deficient, δp>σ(H)=H+s. The exact excess is

    E=σ(H)(1+p+q)−δpq.

Hence

    (1+p+q)s−E = δpq−H(1+p+q) > qs−H(p+1).               (3)

Also E>0 gives

    δ/H < 2(p+q+1)/[(p+1)(q+1)] < 4/(p+1)≤1/3.

Using q≥2p≥22 and g≤s/2<H/2,

    qs−H(p+1)=H(q−p−1)−qδ
      > H(q/2−1−q/3)=H(q/6−1)>g.

Thus (3) places E below the upper endpoint of (2). All three rows use proper H divisors, so they are pairwise disjoint proper N-divisor sets. This proves the lemma.

The E≥g hypothesis is real: the first-abundance control 8925=75·7·17 has E=6 and a valid proper H=75 center [23,26]. It lies below that center, although this particular control does not meet p≥11. No claim is made that E≥g follows from (1)'s other conditions.

## An infinite separated-prime subfamily

The following existence argument uses the fixed-progression prime number theorem, the order-one finite-difference selection from `literature/rough-primitive-squares.md`, and the dense-shell proper-center theorem in `nonexistence/dense-dyadic-divisors.md`. It is included to show that the conditional lemma has an infinite family of actual first-abundance inputs, not merely formal parameters. It is not claimed that the family is disjoint from all previously known semiperfect families.

Take R→∞ through even integers. Choose distinct forced primes p∈[R/4,R/3] and q∈[2R/3,3R/4], both 2 modulo 3. In a disjoint interval [R/2,3R/5], the order-one prime-pair construction gives Ω(R/log R) disjoint pairs, from each of which one prime will always be selected. Their binary log-index increments have maximum o(1/R) and total ≫log²R/R. The order-one proof uses only the derivative of w(t)=log(1+1/t), so it applies at singleton height even though the cited square construction states its main theorem for even heights.

Adjoin optional primes 2 modulo 3 in [R/6,R/5], then in (R^γ,R^β), with β=1/2, γ=1/16. These ranges are disjoint from the forced and paired ranges for large R. The middle pool's individual weights are O(1/R), smaller than the paired variation, and its total weight is ≫1/log R. Each far-pool weight is O(R^{−γ}), smaller than that total; its total tends to (1/2)log(β/γ)>log 2. The standard subset-sum gap argument therefore tunes the product of the forced p,q and selected singleton primes so that

    1/(4R)<log(I(N)/2)<1/(2R).                                (4)

Every selected prime r≤R has deletion loss log(1+1/r)≥log(1+1/R)>1/(2R). Hence all prime-direction predecessors are deficient and N is strictly primitive abundant. The always-selected paired shell makes log N=Ω(R), so (4) gives E>N/(2R)≫R³. Also p≥11 and q≥2p eventually.

Let H=N/(pq), and let P₀ be the product of the Ω(R/log R) selected pair representatives in [R/2,3R/5]. The dense-shell theorem gives S*(P₀) the center [g,s(P₀)−g] with g=5(R/2)³, and s(P₀)/P₀≫1/log R. To add a fresh remaining prime r of H, first fold a proper-P₀-type row at multiplier r, then add the old whole-core coin. For each intermediate core W the two sufficient inequalities are

    rg≤s(W)−2g+1,      W≤(1+r)s(W)−2g+1.

They hold for all large R: W is already exponential in R, every r≤R, every r≥R^γ, and s(W)/W does not decrease. Induction restores the full proper-divisor center [g,s(H)−g]. Consequently gp≤s(H)−2g+1 and gq≤s(H)−2g+1+ps(H), because gR is polynomial while s(H) is exponential. The lemma now applies to the actual E. This yields infinitely many strictly primitive abundant squarefree odd N, with distinguished p,q satisfying q≥2p, and an explicit add/delete interval certificate of semiperfection.

## Finite exact control

N=254475=675·13·29 has E=11850 and prime-direction predecessor deficiencies 390,990,1950,190 at 3,5,13,29. Its deficient H=675 has s=565 and proper-sum center [23,542]. The row hypotheses hold, and the actual target has the explicit representation

    11850=13·542+29·160+164,
    542=565−(3+5+15),  160=135+25,  164=135+25+3+1.

The p=13 overlap is t=542, E−13t=4804. Run `python3 first-abundance/separated-two-row-control.py` for the exact center and deficiency replay. This is a positive semiperfect control, not a weird candidate.
