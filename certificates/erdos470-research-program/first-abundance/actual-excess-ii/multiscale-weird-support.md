# Excess-eligible dyadic support of a least odd weird number

Terra, 2026-12-07. This is a consequence of Team Nonexistence's dense-shell and arbitrary-cofactor fold in `nonexistence/dense-dyadic-divisors.md`, not a proof that an odd weird number exists or does not exist. It extends the use of the existing roughness corollary by locating a forced amount of support above the actual excess scale, conditional on a bound on the largest input prime. All excesses below are the same physical E=σ(N)−2N.

Let N be a least odd weird number, P=P⁺(N), and let r(Y) be the number of distinct prime divisors in [Y,2Y), with Y≥2. Because N is least odd weird, every proper divisor is deficient: a proper odd abundant divisor is either weird, contradicting minimality, or semiperfect, which would make N semiperfect.

If r(Y)≥100Y^(3/4) and E≥5Y³, set H equal to the complete prime-power blocks of N in this shell and C=N/H. The dense-shell theorem gives all proper-H subset sums in [g,s(H)−g], with g=5Y³ and s(H)=σ(H)−H. The arbitrary-cofactor fold would represent E if g(P⁺(C)+2)≤s(H)+1; C is deficient and H≥g. Since P⁺(C)≤P, weirdness forces

    P+2 > (s(H)+1)/(5Y³) ≥ H/(10Y⁴) ≥ Y^(r(Y)−4)/10.        (1)

Here s(H)≥H/(2Y), since H/p is a proper divisor for any prime p in the shell. Thus every excess-eligible shell satisfies the rank-independent alternative

    r(Y) ≤ max{100Y^(3/4), 4+log(10(P+2))/log Y}.             (2)

When r is below the shell threshold this is immediate; otherwise (1) yields the logarithmic term. In particular a dense shell within the E scale requires an exponentially remote largest prime. Relation (2) applies to arbitrary exponents and is not a claim that all shells are sparse.

A consequence combines (2) with the abundance budget. Fix an integer Z≥2 with E≥5Z³, and write Y_j=2^j Z. Let J be the largest nonnegative j with 5Y_j³≤E, and U=Y_(J+1); hence U>(E/5)^(1/3). Suppose

    log(10(P+2)) ≤ (100Z^(3/4)−4)log Z.                       (3)

The right side is increasing for Y≥Z, so (2) gives r(Y_j)≤100Y_j^(3/4) for every j≤J. Let C_Z be the product of the complete N prime-power blocks with bases p<Z. If R=log(2/I(C_Z))>0, abundance and log I(p^a)<1/(p−1) give

    Σ_{p|N, p≥U} 1/(p−1)
       > R − [100/(1−2^(−1/4))] Z^(−1/4)·Z/(Z−1).            (4)

Indeed bound the eligible medium-shell contribution by Σ 100Y_j^(3/4)/(Y_j−1), and extend the resulting geometric series to infinity. This is informative whenever the right side is positive. It says that a subcritical small part cannot obtain its missing index entirely from sparse shells at or below the actual excess scale: sufficient reciprocal prime mass must sit above that scale. It does not claim a contradiction if the right side is negative or (3) fails.

For an explicit conditional regime, take Z=2^40 and assume N has no prime base below Z, E≥5Z³, and (3). Then C_Z=1 and the right side of (4) is greater than 0.0793. Thus the support above (E/5)^(1/3) has reciprocal mass exceeding 0.0793. The conservative rational estimates 2^(−1/4)<17/20 and log 2>0.693 already give the weaker positive bound >0.04. This does not assert that any of these hypotheses holds for a least odd weird number. If (3) fails, the alternative is a very large P; the conclusion does not bound that branch.

As a small actual falsification of the tempting stronger statement “no dense shell implies deficiency,” the strictly primitive semiperfect N=945=3³·5·7 has E=30 and only three prime bases. It has no shell meeting r≥100Y^(3/4), yet is abundant; 30=(1+5)+3(1+7) is an actual excess witness. This control is not weird, so it defeats only the unrestricted shortcut, not (1)–(4).
