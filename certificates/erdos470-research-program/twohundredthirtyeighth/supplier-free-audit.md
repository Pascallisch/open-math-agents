# Audit: supplier-free primitive crossings

Fix an integer B≥2 and let x be large. On primes in [x,x^B], join r<q when r divides q+1. A vertex q has at most B−1 earlier neighbors: B such odd primes have product at least x^B, yet that product divides (q+1)/2<x^B. Greedy coloring in increasing order therefore uses at most B colors, and each color is independent.

The prime number theorem in harmonic form gives total reciprocal mass log B+o(1), so one color class has mass at least log B/B+o(1). For a fixed odd deficient H>1 with λ=log(2/I(H))<log B/B, its squarefree primes in increasing order attain a first abundance crossing for x large; the difference between ∑1/p and ∑log(1+1/p) tends to zero. The concrete example H=9, B=3 satisfies log(18/13)<log 3/3.

Choose x large enough that I(H)(1+1/x)<2 and 1+1/x<c, where c=min_{r|H} I(H)/I(H/r)>1. The first crossing N has at least two fresh singleton primes and is strictly abundant, since 4|σ(N) whereas v₂(2N)=1. Deleting its largest fresh prime returns a deficient prefix; deleting any smaller fresh prime lowers the index at least as much. Deleting an old core prime lowers the index by at least c, while I(N)<2(1+1/x)<2c. Thus N is strictly primitive abundant.

Take x>σ(H). Independence means no fresh prime divides another fresh q+1; it also divides neither its own q+1 nor σ(H). Therefore no exterior prime divides σ(N), and gcd(N,σ(N)) divides H. With p the least and q* the greatest exterior prime, q*≤x^B≤p^B, and N/q* is deficient. Hence the polynomial-fringe interval theorem of R238 applies for sufficiently large x. This demonstrates that its hypotheses and strict primitive abundance do not force a positive number of internal supplier edges. It does not assert that N is weird or that its excess lies above the fringe.
