# Three very large primes at excess two, with one repeated prime

Let N be odd with σ(N)=2N+2. Suppose it has precisely three distinct prime divisors exceeding 31, all greater than 1,205,257, written r<p<q. Earlier independent partitions force the remaining part to be H=146952546135759=3⁷·7³·13⁴·19³ with S=σ(H)=293904846080000. The singleton exponents (1,1,1) were already excluded. If at most one exterior prime repeats, the only remaining exterior exponent triples are **(1,2,1), (1,3,1), (1,4,1) and (1,1,2)**.

Throughout r≥r₀=1205287 and r<R=3600000. For the upper bound compare S·R³ with 2H(R−1)³ and use the decreasing saturated abundancy bounds for each prime. Put D=2H−S. The pole Sr/(Dr−2H) is positive and decreasing here, and 2Sr₀/(Dr₀−2H)+2<250669917.

## The smallest prime repeats

Write h=Hrᵃ and s=σ(h). Positive excess two after appending p<q gives (2h−s)p−s>0 and p<2s/(2h−s)+1, by the quadratic diagonal bound in the [two-singleton proof](../three-prime-and-quartic/three-exterior.md). Since s/(2h−s)<Sr/(Dr−2H), we may use p≤P=250669916. Let L=(Dr−2H)p−Sr. This is nonzero: reducing modulo r would otherwise give r|2Hp. The positive denominator in q=(s(p+1)−2)/[(2h−s)p−s] equals [rᵃL+S(p+1)]/(r−1). If L<0 then rᵃ<S(p+1). If L>0 then q<Sr(p+1)/L≤SR(P+1). The exact equation yields

    rᵃ[Sr(p+1)(q+1)−2H(r−1)pq]=S(p+1)(q+1)+2(r−1).

The bracket is a positive integer. Even with the loose caps R and P, the right side is less than r₀⁹. Thus only a=2,…,8 require work. The product-residue and sum-residue searches exhausted these exponents independently. Both found zero completions. The second search found zero terminal integer pairs before checking their primality. [First computation](repeat-primary.txt) · [Separate replay](repeat-sum.txt)

## The middle prime repeats

Now h=Hr, s=S(r+1), d=2h−s, and p is the repeating prime with exponent b. Put K=dp−2h. Equality K=0 would force p|2h. If K<0, positivity of the terminal denominator gives pᵇ<s. If K>0, direct elimination of q gives

    q = [sp^(b+1)−s−2(p−1)]/[K pᵇ+s] < sp/K.

The input Euler factor σ(pᵇ) divides 2(hq+p) because p·pᵇ≡1 modulo that factor and σ(N)=2N+2. Hence (p^(b−1)−2)K<2hs. In particular b≤7 since r₀⁷>2+2HR·S(R+1). For b=5,6,7, the first computation uses this inequality with a lower bound on p to cut the interval. The second locates its endpoint by binary search using monotonicity of (p^(b−1)−2)(dp−2h), then checks integrality from the original equation. Both found zero. [First computation](middle-high.txt) · [Separate replay](middle-audit.txt)

## The largest prime repeats

Take h=Hrp, s=S(r+1)(p+1), d=2h−s. For exponent b≥2 the equation yields

    (2h−dq) qᵇ = s+2(q−1).

The first factor is a positive even integer 2z. Thus q^(b−2)<S+2 and b≤4. Also p≤P by bounding the abundancy of p and q together by (p+1)/(p−1) after the prefix Hr, as in the first section. For b=3 this gives q<6500000000 from qᵇ≤S(R+1)(P+1), and for b=4 one has q<18000000. Eliminating r,p gives simultaneous congruences

    z qᵇ ≡ q−1 (mod 2S),        z(1+q+⋯+qᵇ) ≡ q (mod H).

Indeed (r+1)(p+1)=2(zqᵇ−q+1)/S is divisible by 4, and rp=[zσ(qᵇ)−q]/H. The computations each split the range into small q and small z. For q>C, the inequality p+1≤q gives z≤[S(R+1)/2+1]/C^(b−1). One program solves for z modulo 2S at small primes and inverts the second congruence by CRT on 3⁷,7³,13⁴ at large q. The independent program swaps the congruences, the cutoffs and the prime generator, combining output moduli 625,4096,30941 at large q. Both reconstruct the integer sum and product of the two smaller primes and test any survivors. [First computation](largest-high.txt) · [Separate replay](largest-audit.txt)

The director supplied the finite reductions and both implementations. Here H is specific and multiple repeated exterior primes remain open. Reproduce in the same directory as the six scripts; their pair-search dependencies are in the prior checkpoint.
