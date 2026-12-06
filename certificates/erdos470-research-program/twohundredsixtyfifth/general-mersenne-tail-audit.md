# Audit: a fixed core and a Mersenne singleton tail

Fix an odd positive H and E>0, and let the nonempty squarefree tail T be a product of distinct Mersenne primes 2^j−1, coprime to H. Write σ(H)=2^b S with S odd, L=∑j, and J=L+b−1. If σ(HT)−2HT=E, then σ(HT) is divisible by 4 because every tail j≥2. Thus E=2m with m odd, and

    HT=S2^J−m.

Assume first m≠S. For any tail p=2^j−1>m, let r be the least nonnegative residue of J mod j. Since p divides S2^r−m, while this integer is greater than −p and less than Sp, it equals kp for an integer 0≤k<S. The case k=0 would force m=S2^r, and since m,S are odd this gives m=S, excluded. Also 2^r divides m−k; the latter is nonzero because m=k would make S2^r=k2^j and hence r=j. Therefore

    2^r ≤ |m−k| < m+S,

and p divides one of a fixed finite list of nonzero integers S2^r−m. Tail primes p≤m are already a finite list. Factoring the resulting explicit integers gives an effective finite list of possible tail primes, hence finitely many tails and an effective check of the exact equation.

In the resonant case m=S, the equation becomes HT=S(2^J−1). Apart from J=1,6, Zsigmondy's theorem gives a prime r of exact order J modulo 2. If r∤H then r|T; as r is a Mersenne prime, its order is exactly its exponent, so r=2^J−1. Since J=L+b−1 and all other tail exponents are at least 2, this forces T=r and b=1. The equation then gives H=S and σ(H)=2H: H is perfect. This extension is semiperfect, since all divisors of H are proper divisors of Hr and sum to σ(H)=2H=E.

If H is not perfect, every possible J is therefore 1, 6, or an order of 2 modulo an odd prime dividing H. This is a finite effectively computable set. For each J the equation determines T exactly, after which its factorization and the tail conditions can be checked. The perfect-core resonance also has no weird extension; if desired its remaining exceptional J can be checked separately.

The conclusion concerns nonempty tails. The empty tail T=1 is a separate fixed check of σ(H)−2H=E. No hypothesis that H itself is deficient is needed, and the audit makes no novelty claim about earlier fixed-excess Mersenne results.

## Fixed actual odd divisor-sum part

Fix E>0 and the actual integer S=oddpart(σ(N)), allowing arbitrary odd N. A prime-power divisor sum is a power of 2 exactly for a Mersenne singleton: an odd successor greater than one or a successor divisible by 4 supplies an odd cyclotomic factor. Hence at most Ω(S) input blocks are nonbinary.

If E is odd or divisible by 4, σ(N)=2N+E is not divisible by 4, so no binary block occurs. If E=2m with m odd and m≠S, absorb all nonbinary blocks into H. The nonresonant residue menu above depends only on S,m, not on the moving H, and bounds all binary primes. If m=S, put J=v₂(σ(N))−1, so N=S(2^J−1). For every composite d|J other than 6, Zsigmondy supplies a distinct prime r_d|N of exact order d. Such an r_d cannot be a Mersenne prime, whose order is its prime exponent, so it belongs to a nonbinary block. Thus

    2^ω(J)−ω(J)−2 ≤ Ω(S).

Every binary prime not dividing S has prime length j|J; there are at most ω(J) of them, plus at most ω(S) binary primes dividing S. This gives an effective rank bound in the resonant branch too.

All input exponent heights are effectively bounded from S. For positive even a, σ(p^a) is an odd divisor of S and p^a<σ(p^a)≤S. For odd a≥3, LTE bounds σ(p^a)≤S(p+1)(a+1)/2, hence 3^(a−1)<S(a+1). Singleton heights are already fixed.

Given this finite rank and height bound, enumerate sorted input primes recursively. At a deficient prefix A, with deficiency d>0 and at most k prime bases left, abundance forces the next prime p to satisfy p<1+2kA/d, since log(2/I(A))≥d/(2A) and the remaining saturated log index is at most k/(p−1). An abundant prefix bounds its remaining quotient B by E/E(A). A perfect prefix makes the full number semiperfect: divisors of A scaled by proper divisors of B sum to E. Therefore these branches give an effective finite list of odd weird candidates for fixed actual S and E. This is not a fixed-support statement, and it does not bound S in terms of E.
