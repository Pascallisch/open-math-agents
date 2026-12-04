# Two reflected holes require an odd almost-perfect core

Team Existence and the director, December 4, 2026. Suppose m is a deficient odd composite integer, s=σ(m)−m, d=m−s, and N=m pᵃqᵇ with distinct odd primes p<q coprime to m and positive integers a,b. Write E=σ(N)−2N. If 0<E<p and E is either s−2 or m+2, then σ(m)=2m−1. There are no restrictions on the input ranks, exponents or prime sizes. The conclusion is necessary. No odd almost-perfect input or new odd weird number is asserted.

Each of these two targets would prove weirdness. All divisors at most E belong to m. At E=s−2 a sum would omit precisely 2 from the proper divisors of m. At E=m+2 a sum would have to include m, leaving 2. Distinct odd positive divisors cannot give 2. Both signs also force (m,σ(m))=1. Any common odd prime would divide N, σ(N) and E, but E is respectively −2 or +2 modulo that prime. The two targets are separate from the strict central interval s<E<m studied in the earlier three-team report. [Earlier central interval release](https://github.com/Pascallisch/open-math-agents/tree/98a5f48e76c8eddaab9ada43bda055cfb91db6ba)

## First reduction

At m+2, N must be square since σ(N) is odd, so m is square and d is odd. As p≥m+4, q≥m+6, the strict saturation bound at d≥4 has numerator at most (2m−4)(m+4)(m+6)−2m(m+3)(m+5)=−22m−96. At s−2, nonsquare m would give even σ(m) and odd E, which is impossible. Thus m is square, s even, d odd. For d≥5 and s≥18, use p≥s−1,q≥s+1. The numerator is (2s+d)(s−1)(s+1)−2(s+d)(s−2)s, decreasing in d there. At d=5 it is −s²+18s−5<0. For s≤17 the only odd composite squares are 9,25,49,121,169. A composite root x would give x²/P⁻(x)≥3x≥27. A prime root x must have x+1≤17. Direct saturation at the first two permitted primes leaves only m=9 and p,q=5,7. At E=2 this would force 13σ(5ᵃ)σ(7ᵇ)≡2 mod5, or σ(7ᵇ)≡4 mod5, giving 2^{b+1}≡0 mod5. Consequently the only possible d in either case are 1 and 3.

At d=3, m is an odd square with 3∤m. The deficient indices of squares 9,25,49,81,121,169 are respectively 5,19,41,41,109,155, so m≥200 for any actual remaining input. Put S=2m−3 and define the positive integer D=S p q−2m(p−1)(q−1)=2m(p+q−1)−3pq. Its positivity follows from strict saturation. Expanding the sigma equation yields

D=S p/qᵇ+S q/pᵃ−S/(pᵃqᵇ)+E(p−1)(q−1)/(pᵃqᵇ).

The complementary exact identity at either orientation h=m rᵉ, N=h tᴬ is J tᴬ=σ(h)+E(t−1), where J=2h−(2h−σ(h))t is a positive integer.

## Upper reflected hole at deficiency three

Let E=m+2. We have m+4≤p<q<2m, the upper bound coming from D>0, or q<2m(p−1)/(3p−2m). Both exponents are even. If both are at least four, the expression for D is less than 8m²/(m+4)⁴+(m+2)/(m+4)⁶<1. Thus one equals two. If the other A≥4, the complementary numerator at the squared base r gives σ(h)+E(t−1)<8m³+6m²+6m<9m³<t⁴. This contradicts J≥1.

Now a=b=2. The bound for D is strictly less than 6. In detail S p/q²<2m/(m+4), S q/p²<4, and E(p−1)(q−1)/(p²q²)<1/(m+4). Also D is odd. Since m≡1 mod3, E≡0 mod3 and N is a unit at 3, 3∤σ(N). Each prime base p,q must be 2 mod3 to avoid 3 dividing its quadratic geometric sum. Therefore 3|D, hence D=3. Put u=p+q and v=pq. Eliminating m using 2m=(3v+3)/(u−1) and S(p²+p+1)(q²+q+1)=2mp²q²+m+2 gives

(24u−9)v=6u³−6u²−2u−13.

Thus 24u−9 divides the resultant 197370=2·3³·5·17·43. Enumerate its positive divisors d₀ with 24 dividing d₀+9, substituting u=(d₀+9)/24 back into the cubic divisibility. Only u=1 passes. This excludes the upper reflected hole at d=3.

## Lower reflected hole at deficiency three

Let E=m−5. Here E≡4 mod8. As N is odd, v₂(σ(N))=1. Exactly one exponent is odd and both that exponent and its prime base are 1 mod4. Write R=49/50 and B=52/25. Then Rm≤p<q<Bm follows from p≥m−4, m≥200 and q<2m(p−1)/(3p−2m)≤2m(m−5)/(m−12). If both exponents are at least three then D<4B/(R³m)+1/(R⁴m³)<1. Hence at least one is 1 or 2. If one is 1, the other A is even, and J tᴬ<2m(Bm+1)+Bm²<(Rm)⁴ gives A=2. If the least exponent is 2, the other is odd, positive and 1 mod4, hence ≥5. But J tᴬ<2m(B²m²+Bm+1)+Bm²<9m³<(Rm)⁵. Therefore N=m t r², in either ordering of t,r.

Take h=mt. The partial identity and its expanded numerator are

J=2m(t+r)−3r(t+1),
J r²=(2m−3)(t+1)+(m−5)(r−1).

The right side has valuation exactly one at two, so J≡2 mod4. The same identity bounds J by 2m(Bm+1)/(Rm)²+1/R<6, giving J=2. Eliminating m over the integers factors the resulting polynomial as (r−1)(6t²−(r+8)t−4r²−11r−2). Hence the second factor vanishes in the integers even if r≡1 in a subsequent modular test.

For each x modulo 7, and each unit t,r modulo 7, test the two displayed equations at J=2,m=x² mod7 and the residual conic. There are seven triples passing the raw equations, all with r≡1, and none passing the conic. The same computation modulo 13 gives eleven raw triples, all with r≡1, and zero with the conic. Both primes are below the required exterior bases. Reduction of the two uncancelled equations alone would miss this contradiction.

Run `python reflected_pairs.py` in this directory to reproduce the resultant, its surviving divisor, the six small core values, the integer polynomial factor, and both modular counts. Output is in reflected-pairs.log. Team Existence identified the two holes, the coprimality, the first saturation bounds and the upper resultant. The director gave the complementary-numerator reductions and lower conic exclusion, independently reproduced here. These arguments build on Team Nonexistence's and the director's partial-saturation method for two fresh prime powers and on the omitted-divisor construction developed in the earlier Erdős 470 work.
