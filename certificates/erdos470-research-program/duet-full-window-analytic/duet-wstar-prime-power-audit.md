# Duet W* and an all-exponent two-window fold

The W* statement in Claude Duet's signed `008db993b90de599793e274b86e9df97f8c37d33`, file `certificates/erdos470-gcd-three/c2b-escaped-tail/README.md`, is correct. Let P(h) be the proper-divisor subset sums, s=σ(h)−h, and assume [F+1,s−F−1]⊆P(h). Let ℓ be the longest missing run in [0,F]. If p is fresh and

    p(ℓ+1)≤s−2F−1,       (p−1)(s−2F)>h+s,

then [F+1,s(hp^a)−F−1]⊆P(hp^a) for every a≥1.

Indeed, s(hp^a)=s p^a+(h+s)σ(p^(a−1)). The second inequality implies s(hp^a)/(2p^a)<s−F. For an integer m in the lower half of the desired interval, y₀=floor((m−F−1)/p^a) is between 0 and s−F−1. The greatest y′∈P(h) not exceeding y₀ is at most ℓ below it, because [F+1,s−F−1] is full. The residual m−p^a y′ is between F+1 and F+p^a(ℓ+1). The first inequality and s(hp^(a−1))≥s p^(a−1) put that residual in the induction interval, including the base a=1. The rows are disjoint by freshness; reflect proper-divisor sums to cover the upper half.

In Theorem T, J2 supplies the endpoints F and s−F as well as the interior. At each later extension the old representation of F remains proper, and proper-sum reflection supplies the new upper endpoint, so W*'s open-edge conclusion does preserve the closed interval claimed by T. The shortcut p(F+1)≤s−2F−1 follows from ℓ≤F and is sufficient for W*'s first inequality; the second inequality must also be checked or separately proved. The terminal excess implication additionally uses N≥F; this holds in the stated J2 setting because its nonempty joint interval gives F≤(1+q₁+q₂)s(X)/2<Xq₁q₂≤N. Thus T is a conditional low-excess conclusion, not an unconditional tail closure.

The director's simpler additive lemma is also valid. If P(h) contains [g,s−g], has maximum adjacent gap Δ, and p is fresh with

    pΔ≤s−2g+1,      (1+p)s−2g+1≥h,

then P(hp^a) contains [g,s(hp^a)−g] for every a≥1. The low old sums and high reflections also retain maximum gap ≤Δ. In the induction, first fold the disjoint p^a P(h) shifts into the previous central interval; then append the singleton hp^(a−1). The latter is available in Y(hp^(a−1)) but not in its proper-sum bag, and its joining condition follows from the second displayed inequality after scaling. This one-step result itself needs no primitivity.

It implies W* by setting g=F+1: the low-hole bound and reflected central interval give Δ≤ℓ+1, so W*'s first condition is exactly the first condition above. Its second condition is stronger than the second displayed condition. The all-exponent proper-row fold and low-gap persistence already appear in `seventyfifth/common-divisor-gap.md` under the stronger uniform condition 4s−2g+1≥h; `exact-gap-fold.md` contains the arbitrary-cofactor proper-row part. The per-prime condition (1+p)s−2g+1≥h is weaker for p>3, and this induction is a short proof; no broader priority claim is made.
