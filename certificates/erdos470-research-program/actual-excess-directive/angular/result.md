# Near-arithmetic progressions at the actual excess

**Contributors and scope.** Nonexistence I derived the symmetric progression identity and its physical transfers. The director extended it to unequal successive gaps, and both independently derived the exceptional two-divisor repair. The normalized singleton rows come from the earlier additive work of the literature scout and Nonexistence II. This is an asymptotic theorem for the stated core conditions; no conclusion about the existence of an infinite sequence of these cores or of prime patterns is needed.

Let odd K be deficient, D=2K−σ(K)>0 divide K, and S=σ(K)/D=2K/D−1. Assume that each Dj for 0≤j≤S is a sum of distinct divisors of K. Let p<u<z be distinct fresh prime factors of exponent one, all asymptotic to 3S as S tends to infinity. Put a=u−p, b=p+z−2u, and w=z−p. The successive gaps are a and a+b. Write e=(σ(Kpuz)−2Kpuz)/D.

**Theorem.** Suppose b≤0, |b|=o(S^(1/3)), and w=o(S^(2/3)).
1. If the three bases are in the same nonzero residue class modulo 3, every sufficiently late abundant input is semiperfect.
2. If exactly one base is 2 modulo 3, the same conclusion holds under the extra hypothesis 0<e=o(S²).

Both statements allow unbounded deviations from an exact progression. Cases with two bases 2 modulo 3, positive skew, larger widths, or deficient cores lacking the digit coverage can require different arguments.

**Division at the middle prime.** Write u=3S+2v, H=S+v, and R=v(v−1)(b−2v+1). All variables are integral. Since the exterior bases occur just once, the exact excess is e=S[(1+p)(1+u)(1+z)−puz]−puz. Polynomial division gives
$$
e=jH+R,\qquad j=2a(a+b)-5bv+b-6v^2-3v-3(b+6v-3)S+1.
$$
In H-coordinates u=3H−v, p=3H−v−a, z=3H−v+a+b and S=H−v. Reducing the coefficient of H modulo 3 yields j≡(1+p)(1+u)(1+z)−puz modulo 3. It is 1 in both cases of the theorem, and 2 in the omitted mixed class.

**Small actual excess.** First assume 0<e=o(S²). One has 2v=o(S) and 2v=O(|b|+1+w²/S). Indeed with offsets yᵢ=pᵢ−3S, the elementary expansion is
$$
e=(9-3X)S^2+S(1+X-2Y)-Z,\quad X=\sum y_i,\quad Y=\sum_{i<j}y_iy_j,\quad Z=\prod y_i.
$$
Here X=6v+b and |yᵢ|≤2|v|+w. Dividing by S² and absorbing O(v²/S+|v|³/S²)=o(|v|) when |v| grows proves the bound. Hence |v|=o(S^(1/3)) and |R|=o(S). Positivity in the displayed division yields j>0 eventually: a nonpositive integer j≡1 modulo 3 is at most −2, incompatible with |R|=o(S). Thus j=3k+1 with 0≤k=o(S).

If w²/S tends to zero on a subsequence, the established narrow-cone construction covers that subsequence: for z≤3S−4 use the original three-prime cone; otherwise 100w²≤S eventually and the two-residue transfer applies. For clarity, in the common-residue proof the offset parameters and all transfer counts are O(w+1); all downward digit adjustments are O((w+1)²), so the bounded-offset construction's lower caps remain valid. The leading excess term forces X≤3 in this range. The mixed-residue clipping error divided by p² tends to zero, leaving the interior singleton interval. On the complementary subsequences assume w≥c√S for some c>0. Then a and a+b are asymptotic to w/2, and |v|=o(w). Also v≥1 eventually: if v≤0, b≤0 gives b+6v−3≤−3, and the exact expression for j has a positive term at least 9S, a nonnegative 2a(a+b), and other terms o(S), contradicting j=o(S).

After k copies of the u-row coefficient, the residual in normalized units is H₀=S+(k+1)v+R. This is positive since v≥1 and R=o(S). For v≥2 we have v+R≤0 because b≤0. For v=1, R=0. If k≥1 the excess above S is thus at most kv or k+1, respectively. Transfer t=ceil((H₀−S)/(a+b)) units from u to z if H₀>S; otherwise set t=0. Since |v|=o(a+b) and a+b grows, 0≤t≤k eventually. The remaining constant lies in [0,S], and both coefficients are at most S. These disjoint unit and singleton K-rows physically represent De. If k=0 and v≥2, e≤S is already covered.

The remaining k=0,v=1 case has e=S+1 and j=1. The exact formula forces b≥−2 eventually: b≤−4 makes the positive term −3(b+3)S dominate the constant terms, with 2a(a+b)>0. When b=0 it would give 2a²=9(S+1), impossible modulo four since S≡1 mod 4 and a is even. When b=−2 one gets 3(S+1)=2(a−1)². Thus a−1=3t, K/D=(S+1)/2=3t², and 3 divides D: both D,S are odd, so σ(K) is odd, K is a square, and v₃(K/D) is odd. The actual excess has the two-divisor representation
$$
 E=D(S+1)=D/3+uD/3 .
$$
These are distinct proper divisors of Kpuz. The repair uses divisors below the spacing D of the normalized rows. The formal base triples (13,17,19) and (433,449,463) pass the arithmetic; the computation asserts no existence of a suitable underlying core.

**Removing the small-excess premise for common residues.** For a hypothetical unbounded sequence of common-residue weird inputs, the established three-singleton estimate gives e=O(S²) on comparable clustered inputs. (It also follows directly from the two extremal mixed rows' interval test once w≥c√S.) Pass to a subsequence on which w²/S tends to a limit in [0,∞]. At limit zero the narrow cone applies. Above 12 (including infinity) the director's all-height width bound gives e=O(S²/w)=o(S²), which was just settled.

If w²/S→c in (0,12], one still has X=O(1): from the earlier expansion the bounds v=O(|b|+1+w²/S)=o(√S) use e=O(S²) here. Each offset is O(√S) and X is therefore bounded by the expansion. After passing to a subsequence it is fixed and divisible by three in the common-residue case. Since b=o(√S), the variance of the three offsets about their mean is w²/2+o(S). Thus e/S²→L=9−3X+c/2, strictly positive and not a multiple of nine. Subtract floor(L/9) copies of the mixed weight pu from e. The residual divided by S² tends to a number strictly between zero and nine. The singleton interval [F,S(1+p+u+z)−F], with F=p ceil((p−S−1)/w)=o(S²), contains this remainder. This gives a physical representation on disjoint rows and ends the contradiction. No case of exactly two negative residues was used in part 2.

[Earlier balanced interval and height theorem](../height-bridge/result.md) · [Bounded-offset constructive audit](../height-bridge/small-width.md) · [Nonexistence I's symmetric progression proof](../../nonexistence/nonexistence-i-20261207/progression-transition.md) · [Exact symbolic controls](replay.py)
