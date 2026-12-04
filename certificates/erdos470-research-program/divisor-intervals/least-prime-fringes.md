# Eventual exact missing sums on the least-prime axis

Let p be prime, and h>1 have all prime factors greater than p. Write S=σ(h). Assume pS>2(p−1)h, equivalently that hp^a is abundant for some exponent a. Define the infinite integer grid

    W = {d p^j : d|h, j≥0}.

Include 1. A grid sum is a finite sum of distinct grid terms; the empty sum is 0. Its conductor F is the least nonnegative integer such that every integer at least F is a grid sum. Write G for the finite set of its missing nonnegative integers, all below F. Then at every sufficiently large a the full divisor sums of n=hp^a have exactly the following gaps in [0,σ(n)]; its proper divisor sums have the same description in [0,s(n)]:

    G ∪ (T−G),   where T=σ(n) or s(n), respectively.

In particular both central intervals [F,T−F] are completely represented; the low and high boundary patterns stabilize, not only the semiperfect target. All thresholds below depend solely on p,h and can be determined by finite integer calculations. Passing to larger exponents is essential; the result alone does not classify the first abundant exponent.

## The integer conductor

If τ(h)≥4p−4, the Bergelson–Simmons completeness criterion applied to the p-free coefficients d|h gives finite F, as detailed in least-prime-axis.md. For p≥5 this divisor count follows from saturation. For p=3 any exception has h in {35,175,245,275,325}; their exact grid conductors are 3,3,3,23,12. At p=2 the binary powers alone give F=0. [Bergelson and Simmons, Theorem 1.11](https://people.math.osu.edu/bergelson.1/BS_CompleteSets.pdf#page=4)

Here is a finite way to compute and certify F when the grid is complete. Choose for each residue modulo p a representative that is a subset sum of the coefficients d|h, and let B be the largest chosen representative. These representatives exist: in the large-divisor-count case use any p−1 nonzero residues; all the exception cases also have enough distinct divisors. Write ρ(n) for the chosen representative of the residue of n. If [T,pT+B−1] consists of grid sums, then every integer ≥T is a grid sum. For n≥pT+B use induction with (n−ρ(n))/p≥T and below n; multiply its representation by p, then use the unscaled representatives, which are disjoint. For F=0, n=0 is the base case and the induction applies only to positive integers. Verifying any finite interval uses only the finitely many grid terms at most its upper endpoint. Increasing the endpoint eventually succeeds because the grid is complete. The least threshold is one plus the greatest lower missing value, or zero if there is no such value.

## Exact fringes of all long magnitude prefixes

This part holds for any strictly increasing complete integer sequence (w_i) whose successive differences tend to infinity. Fix its conductor F and S_i=Σ_{j≤i}w_j. Choose I with w_I>F and w_(i+1)−w_i≥F for all i≥I. The prefix through i−1 represents [F,w_i−1] by completeness, since any larger term would exceed the target. If it represents [F,U], the prefix through i represents its w_i-translate [F+w_i,U+w_i] and [F,w_(i+1)−1]. These two intervals overlap or are adjacent. Put C=max(F,S_(I−1)−(w_I−1)). Induction gives [F,S_i−C] in the prefix through i for every i≥I. Its reflection gives [C,S_i−F]. They merge as soon as S_i≥2C−1. Since the prefix includes every grid term below F, any holes below F are exactly G and the high holes are their reflections.

The present grid has gaps tending to infinity. Set J to the least nonnegative integer with p^J≥max(1,F). Any grid term greater than h p^J is divisible by p^J. Thus the first term w_I>max(hp^J,2F+1) is a permissible choice. All of the quantities above then require only a finite sorted prefix.

## From a magnitude cutoff to the actual divisor set

For d|h write t_d for the number of divisors b|h with b≥d, and S_<d for the sum of those with b<d. Define the integer

    M_d = p S_<d + (t_d−p+1)d.

All M_d are positive. At d=h this is pS−2(p−1)h. At d=1, τ(h)>p−1 by the cases above. For all other d with t_d≥p−1 the positive sum S_<d suffices. In the remaining case d<h and t_d≤p−2, put r=P⁻(h)>p. Proper divisors are at most h/r. Therefore

    M_d ≥ p(S−h) − ((p−1)t_d−1)h/r > 0,

where p(S−h)>(p−2)h and ((p−1)t_d−1)/r<p−2. Put μ=min_{d|h}M_d.

Consider any actual divisor w=d p^j with 0≤j≤a. The actual divisors smaller than w have total at least

    [p^j(p S_<d + t_d d)−S]/(p−1).

Indeed for b<d use b,bp,…,bp^j. For b≥d use the entire ray strictly below w, which terminates at exponent at most j−1, and has total at least (w−b)/(p−1); if it is empty the inequality still holds. Different b give disjoint rays. Thus the excess of smaller-divisor mass over w is at least (p^j M_d−S)/(p−1). The bound uses only divisors known to exist at the finite height a. When constructing the proper sumset, no previous divisor equals hp^a since it is larger than every proper divisor.

An explicit sufficient condition on a follows. Put X=p^(a+1) and let i be the number of grid terms <X. Require all three conditions

    i≥I,        S_i≥2C−1,        X μ ≥ h [S+(p−1)(2F−1)] .

Every grid term <X then divides hp^a. Since h>p, hp^a>X, so all these terms are proper as well. Their sumset already contains [F,S_i−F]. Adjoin the other actual divisors in increasing order. Each has w=d p^j≥X, so p^j≥X/h and the mass T of all its predecessors obeys T−w≥2F−1. If their sumset contains [F,T−F], its translate by w overlaps or is adjacent and gives [F,T+w−F]. One may stop after all proper divisors, or also adjoin hp^a. Reflection is taken with the selected total T in each case. No previously missing low grid value can appear, since all allowed terms belong to the same infinite grid. The three inequalities persist as a grows.

## Reusable condition outside the least-prime setting

The prefix and truncation arguments also apply to arbitrary coprime p,h with h>p if the grid is complete and every M_d is positive. The least-prime hypothesis above is a sufficient arithmetic guarantee for these two conclusions. In the negative control p=7,h=15 the infinite grid is incomplete: the missing values (5·7^j−1)/2 are found in the exact proper-divisor computation for 15·7^c at every c≥j, as proved in powers-of-105.md. They remain missing from the infinite grid since any putative finite representation would fit in such a proper system for all sufficiently large c. Small bounded gaps do not substitute for completeness.

## First-exponent criterion from a complete subset of the coefficient rays

Let D be any finite set of p-free divisors of h whose integer grid D·p^j is complete with conductor Θ, and let m=min D. If N=hp^a has actual excess 0<E<N and Θ≤E<m p^(a+1), then E is a proper-divisor sum, even at the very first abundant exponent. This follows since any grid term appearing in a representation of E has p-exponent at most a and is strictly smaller than N. More generally, for t|gcd(h,E) take D from divisors of h/t and apply the test to E/t, multiplying a resulting representation by t. Larger coefficient minima may improve the upper endpoint at the cost of increasing Θ.

For example, at p=3 the four coefficients d|35, d|55, d|77, d|143 or d|221 have exact conductors 3,23,27,69,47, respectively. At the same p the four coefficients {11,13,17,19} have conductor 106 and minimum 11. No fixed-excess estimate from this test establishes an actual odd weird integer.
