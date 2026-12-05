# A counterexample to the deletion-center conjecture and a residue-class repair

A least odd weird number must be abundant with every proper divisor deficient: any perfect or semiperfect proper divisor supplies a representation by scaling, and a weird proper divisor contradicts minimality. It is tempting to deduce from this necessary condition that some whole prime-power deletion satisfies the previous central-interval test for the deleted prime. The implication is false.

For N=2205=3²·5·7², σ(N)=4446. Dividing N by one copy of 3, 5 or 7 gives 735, 441 or 315 with respective divisor sums 1368, 741 and 624. All are deficient, which proves strict primitivity by monotonicity of abundancy. For each whole prime-power deletion write H=N/q^a and s=σ(H)−H. The proper-divisor subset sums P contain [F,s−F] for the least F shown. Their maximum consecutive gap is Δ. The test requires qΔ≤s−2F+1.

|q|H|s|F|Δ|s−2F+1|qΔ|
|---:|---:|---:|---:|---:|---:|---:|
|3|245|97|47|22|4|66|
|5|441|300|140|8|21|40|
|7|45|33|12|2|10|14|

Exact subset sums give these values; in each case F−1 is missing, so shrinking F cannot rescue the inequality. The excess 36 equals 1+35, a sum of distinct proper divisors. This is a counterexample to the auxiliary conjecture, and a semiperfect control for the original question.

**Residue-class criterion.** For odd deficient H>1 and a fresh odd prime q, write S=σ(H), r=S mod q, j₀=0 if r>0 and j₀=1 otherwise, and M=floor(S/q)−1. Let Y be the subset sums of all divisors of H. Suppose that for some integer w≥Δ the numbers r+qj lie in Y for j₀≤j<j₀+w, and j₀+w−1+s≥M. Then every abundant Hq^a is semiperfect.

Indeed take the first nondeficient exponent e. The excesses obey E_e=qE_(e−1)+S with E_0<0. The perfect case supplies its own representation. Otherwise 0<E_e≤S−q and E_e≡r modulo q, so E_e=r+qj for j₀≤j≤M. Translating [j₀,j₀+w−1] by members of P covers [j₀,j₀+w−1+s], since their consecutive gaps are at most w. Thus E_e lies in Y+qP. The two divisor sets are disjoint and proper in Hq^e, even when e=1. Taking the complementary proper divisors represents Hq^e. Scaling this representation handles every higher exponent.

At H=45 and q=7, S=78 gives r=1. Both 1 and 8=3+5 are in Y, Δ=2, and 1+s=34≥10=M. The theorem thus handles every abundant 45·7^a. In the other direction, 945 fails the residue-run hypothesis at all its deletions, but its q=7 deletion passes the center test. Neither sufficient condition subsumes the other. Excess two explains one difficulty with a general proof: if an odd N of that excess exists, r=2 at every deleted odd prime and 2 is absent from every full odd-divisor row. This residue test cannot alone exclude such a witness.

**Reproduction.** Run deletions.py and compare to deletions.json. scout-sieve.py 3000000 and scout-control.py are the literature scout's independently implemented checks. From all odd integers through three million both censuses find 557 strictly primitive abundant numbers. One fails the center hypothesis for every deletion and ten fail the residue-run hypothesis for every deletion. None fails both for every deletion. Passing the center hypothesis by itself can leave exceptional small excesses that require the earlier finite gap test. The director also checked the excess threshold for the center case. The two tests directly certify semiperfection for 555 of the 557. The two remaining excesses have explicit certificates: 945 has excess 30=3+27; 351351 has excess 18=7+11. In each sum the summands are distinct proper divisors. These controls provide no unrestricted coverage guarantee.

The director and the literature scout independently identified 2205. Team Nonexistence separately reproduced its three failing deletions. The director derived the residue criterion, which the scout checked independently. The central test builds on the earlier prime-power theorem and Claude Duet's maximum-gap method. Dot's review is pending.
